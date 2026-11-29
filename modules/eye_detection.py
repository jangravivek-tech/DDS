# modules/eye_detection.py
# Member 2 Responsibility: Eye Landmark Extraction, Coordinate Conversion, and EAR (Eye Aspect Ratio) Calculation

import cv2
import numpy as np
import sys
import os

# Ensure parent directory is accessible
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from modules.camera import start_camera, get_frame, release_camera
from modules.face_detection import create_face_detector, detect_face_landmarks

# 6 Key landmark indices for the Right Eye in MediaPipe Face Mesh
# P1: Outer corner (33), P2: Top-left (160), P3: Top-right (158)
# P4: Inner corner (133), P5: Bottom-right (153), P6: Bottom-left (144)
RIGHT_EYE_INDICES = [33, 160, 158, 133, 153, 144]

# 6 Key landmark indices for the Left Eye in MediaPipe Face Mesh
# P1: Inner corner (362), P2: Top-left (385), P3: Top-right (387)
# P4: Outer corner (263), P5: Bottom-right (373), P6: Bottom-left (380)
LEFT_EYE_INDICES = [362, 385, 387, 263, 373, 380]

# Standard default threshold for open vs closed eyes
# When EAR drops below this value, the eye is classified as CLOSED.
EAR_THRESHOLD = 0.22


def get_landmark_pixel(landmark, frame_width, frame_height):
    """
    Converts normalized landmark coordinates (0.0 to 1.0) 
    into actual pixel coordinates (x, y) on the screen.
    """
    pixel_x = int(landmark.x * frame_width)
    pixel_y = int(landmark.y * frame_height)
    return (pixel_x, pixel_y)


def extract_eye_landmarks(face_landmarks, frame_width, frame_height):
    """
    Extracts the (x, y) pixel coordinates of the 6 key points 
    for both the left eye and the right eye.
    Returns: (left_eye_points, right_eye_points)
    """
    if face_landmarks is None:
        return None, None

    landmarks_list = face_landmarks.landmark

    # Extract 6 pixel points for the left eye
    left_eye_points = []
    for idx in LEFT_EYE_INDICES:
        point = get_landmark_pixel(landmarks_list[idx], frame_width, frame_height)
        left_eye_points.append(point)

    # Extract 6 pixel points for the right eye
    right_eye_points = []
    for idx in RIGHT_EYE_INDICES:
        point = get_landmark_pixel(landmarks_list[idx], frame_width, frame_height)
        right_eye_points.append(point)

    return np.array(left_eye_points, dtype=np.int32), np.array(right_eye_points, dtype=np.int32)


def calculate_ear(eye_points):
    """
    Calculates the Eye Aspect Ratio (EAR) using Euclidean distance formula.
    
    Formula:
            ||P2 - P6|| + ||P3 - P5||
    EAR = -----------------------------
                 2 * ||P1 - P4||

    - Numerator: Sum of two vertical eyelid distances.
    - Denominator: Twice the horizontal eye width.
    """
    if eye_points is None or len(eye_points) < 6:
        return 0.0

    # Vertical distance 1: between point 1 (P2) and point 5 (P6)
    dist_v1 = np.linalg.norm(eye_points[1] - eye_points[5])

    # Vertical distance 2: between point 2 (P3) and point 4 (P5)
    dist_v2 = np.linalg.norm(eye_points[2] - eye_points[4])

    # Horizontal distance: between point 0 (P1) and point 3 (P4)
    dist_h = np.linalg.norm(eye_points[0] - eye_points[3])

    # Avoid division by zero
    if dist_h == 0:
        return 0.0

    ear = (dist_v1 + dist_v2) / (2.0 * dist_h)
    return float(ear)


def get_eyes_ear(left_eye_points, right_eye_points):
    """
    Calculates EAR for both eyes and returns the average EAR.
    Average EAR helps avoid false alarms if a driver winks or looks sideways.
    Returns: (left_ear, right_ear, avg_ear)
    """
    left_ear = calculate_ear(left_eye_points)
    right_ear = calculate_ear(right_eye_points)
    avg_ear = (left_ear + right_ear) / 2.0
    return left_ear, right_ear, avg_ear


def draw_eye_annotations(frame, left_eye_points, right_eye_points, is_closed=False):
    """
    Draws circles and polygon outlines around both eyes.
    Color changes to Red when closed, Cyan when open.
    """
    if left_eye_points is None or right_eye_points is None:
        return frame

    # Choose color based on eye state: Red if closed, Cyan if open
    contour_color = (0, 0, 255) if is_closed else (255, 255, 0)
    dot_color = (0, 0, 255) if is_closed else (0, 255, 0)

    # Draw polygon outlines
    cv2.polylines(frame, [left_eye_points], isClosed=True, color=contour_color, thickness=2 if is_closed else 1)
    cv2.polylines(frame, [right_eye_points], isClosed=True, color=contour_color, thickness=2 if is_closed else 1)

    # Draw individual landmark dots
    for point in left_eye_points:
        cv2.circle(frame, tuple(point), radius=2, color=dot_color, thickness=-1)

    for point in right_eye_points:
        cv2.circle(frame, tuple(point), radius=2, color=dot_color, thickness=-1)

    return frame


# Standalone testing block for Stage 5
if __name__ == "__main__":
    print("--- Stage 5: EAR Algorithm & Eye State Detection Test ---")
    print("Starting webcam... (Press 'q' to quit)")
    
    camera = start_camera(0)
    if camera is None:
        print("[-] Exiting: Unable to open webcam.")
        exit()

    face_detector = create_face_detector()

    while True:
        success, frame = get_frame(camera)
        if not success:
            print("[-] Error: Unable to read frame.")
            break

        frame_height, frame_width = frame.shape[:2]

        # 1. Detect facial landmarks
        landmarks = detect_face_landmarks(frame, face_detector)

        if landmarks is not None:
            # 2. Extract eye pixel coordinates
            left_eye, right_eye = extract_eye_landmarks(landmarks, frame_width, frame_height)

            # 3. Calculate EAR for both eyes
            left_ear, right_ear, avg_ear = get_eyes_ear(left_eye, right_eye)

            # 4. Check if eyes are open or closed
            is_closed = avg_ear < EAR_THRESHOLD

            # 5. Draw eye contours with state-sensitive color
            frame = draw_eye_annotations(frame, left_eye, right_eye, is_closed)

            # Visual feedback
            if is_closed:
                eye_status = "EYES CLOSED"
                status_color = (0, 0, 255)  # Red
            else:
                eye_status = "EYES OPEN"
                status_color = (0, 255, 0)  # Green

            # Display EAR values and Eye Status
            cv2.putText(frame, f"Eye Status : {eye_status}", (20, 40), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, status_color, 2)
            cv2.putText(frame, f"Average EAR: {avg_ear:.3f} (Threshold: {EAR_THRESHOLD})", (20, 75), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
            cv2.putText(frame, f"Left EAR   : {left_ear:.3f} | Right EAR: {right_ear:.3f}", (20, 105), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
        else:
            cv2.putText(frame, "No Face in View", (20, 40), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

        # Instructions
        cv2.putText(frame, "Stage 5: EAR Algorithm (Press 'q' to Quit)", (20, frame_height - 20), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)

        cv2.imshow("Stage 5: EAR Eye State Detection", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("[+] 'q' pressed. Exiting...")
            break

    face_detector.close()
    release_camera(camera)
