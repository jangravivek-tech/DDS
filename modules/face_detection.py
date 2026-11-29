# modules/face_detection.py
# Member 1 Responsibility: Face Detection and Facial Landmark Extraction using MediaPipe

import cv2
import mediapipe as mp
import sys
import os

# Ensure parent directory is accessible for imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from modules.camera import start_camera, get_frame, release_camera


def create_face_detector():
    """
    Initializes MediaPipe Face Mesh detector.
    - max_num_faces=1: Focus only on the driver's face.
    - refine_landmarks=True: Provides 478 landmarks including detailed eye and iris points.
    - min_detection_confidence=0.5: Minimum confidence value for face detection.
    - min_tracking_confidence=0.5: Minimum confidence value for landmark tracking.
    """
    mp_face_mesh = mp.solutions.face_mesh
    face_mesh = mp_face_mesh.FaceMesh(
        max_num_faces=1,
        refine_landmarks=True,
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5
    )
    return face_mesh


def detect_face_landmarks(frame, face_mesh):
    """
    Processes an image frame and returns the 478 facial landmarks.
    - Converts OpenCV BGR format to MediaPipe RGB format.
    - Returns None if no face is detected.
    """
    # MediaPipe requires RGB images, but OpenCV reads BGR
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    # Performance optimization: mark image as not writeable during inference
    rgb_frame.flags.writeable = False
    results = face_mesh.process(rgb_frame)
    rgb_frame.flags.writeable = True

    # If at least one face is detected, return the first face's landmarks
    if results.multi_face_landmarks:
        return results.multi_face_landmarks[0]
    
    return None


def draw_landmarks_on_face(frame, face_landmarks):
    """
    Draws the facial mesh tessellation network on top of the video frame.
    """
    if face_landmarks is None:
        return frame

    mp_drawing = mp.solutions.drawing_utils
    mp_drawing_styles = mp.solutions.drawing_styles
    mp_face_mesh = mp.solutions.face_mesh

    # Draw the face mesh contours (face oval, eyebrows, eyes, lips)
    mp_drawing.draw_landmarks(
        image=frame,
        landmark_list=face_landmarks,
        connections=mp_face_mesh.FACEMESH_CONTOURS,
        landmark_drawing_spec=None,
        connection_drawing_spec=mp_drawing_styles.get_default_face_mesh_contours_style()
    )

    # Draw detailed iris landmarks for accurate eye tracking
    mp_drawing.draw_landmarks(
        image=frame,
        landmark_list=face_landmarks,
        connections=mp_face_mesh.FACEMESH_IRISES,
        landmark_drawing_spec=None,
        connection_drawing_spec=mp_drawing_styles.get_default_face_mesh_iris_connections_style()
    )

    return frame


# Standalone testing block for Stage 3
if __name__ == "__main__":
    print("--- Stage 3: Face and Landmark Detection Test ---")
    print("Starting webcam... (Press 'q' to quit)")
    
    camera = start_camera(0)
    if camera is None:
        print("[-] Exiting: Unable to open webcam.")
        exit()

    detector = create_face_detector()

    while True:
        success, frame = get_frame(camera)
        if not success:
            print("[-] Error: Unable to read frame.")
            break

        # Detect face landmarks
        landmarks = detect_face_landmarks(frame, detector)

        # Visual feedback: Check if a driver is present
        if landmarks is not None:
            # Draw facial mesh contours
            frame = draw_landmarks_on_face(frame, landmarks)
            status_text = "Driver Detected: Face Tracked"
            status_color = (0, 255, 0)  # Green
        else:
            status_text = "WARNING: No Driver Face Detected!"
            status_color = (0, 0, 255)  # Red

        # Display detection status on the frame
        cv2.putText(
            frame, 
            status_text, 
            (20, 40), 
            cv2.FONT_HERSHEY_SIMPLEX, 
            0.7, 
            status_color, 
            2
        )

        cv2.putText(
            frame, 
            "Press 'q' to Quit", 
            (20, 75), 
            cv2.FONT_HERSHEY_SIMPLEX, 
            0.6, 
            (255, 255, 255), 
            1
        )

        # Show the output window
        cv2.imshow("Stage 3: Face Detection & Landmarks", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("[+] 'q' pressed. Exiting...")
            break

    # Clean up
    detector.close()
    release_camera(camera)
