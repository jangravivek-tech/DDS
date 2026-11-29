# modules/yawn_detection.py
# Member 3 Responsibility: Yawning Detection using Mouth Aspect Ratio (MAR)

import cv2
import numpy as np
import sys
import os

# Ensure parent directory is accessible
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from modules.camera import start_camera, get_frame, release_camera
from modules.face_detection import create_face_detector, detect_face_landmarks
from modules.eye_detection import get_landmark_pixel

# Key MediaPipe landmark indices for the Mouth / Lips
# Corners:
#   Left Corner: 61, Right Corner: 291
# Top Lip vertical points:
#   Upper Left: 39, Upper Mid: 0, Upper Right: 269
# Bottom Lip vertical points:
#   Lower Left: 181, Lower Mid: 17, Lower Right: 405
MOUTH_CORNER_INDICES = [61, 291]
MOUTH_TOP_INDICES = [39, 0, 269]
MOUTH_BOTTOM_INDICES = [181, 17, 405]
ALL_MOUTH_INDICES = [61, 39, 0, 269, 291, 405, 17, 181]

# Default thresholds for yawning
# MAR > 0.55 indicates wide open mouth
MAR_THRESHOLD = 0.55
# Mouth must stay open for at least 15 consecutive frames to distinguish yawn from talking
YAWN_CONSECUTIVE_FRAMES = 15


def extract_mouth_landmarks(face_landmarks, frame_width, frame_height):
    """
    Extracts the (x, y) pixel coordinates of the mouth boundary points.
    Returns: mouth_points array or None
    """
    if face_landmarks is None:
        return None

    landmarks_list = face_landmarks.landmark
    mouth_points = []
    for idx in ALL_MOUTH_INDICES:
        point = get_landmark_pixel(landmarks_list[idx], frame_width, frame_height)
        mouth_points.append(point)

    return np.array(mouth_points, dtype=np.int32)


def calculate_mar(face_landmarks, frame_width, frame_height):
    """
    Calculates the Mouth Aspect Ratio (MAR).
    
    Formula:
            ||P39 - P181|| + ||P0 - P17|| + ||P269 - P405||
    MAR = ----------------------------------------------------
                     2 * ||P61 - P291||
    """
    if face_landmarks is None:
        return 0.0

    landmarks_list = face_landmarks.landmark

    # 1. Horizontal distance between mouth corners
    p_c1 = np.array(get_landmark_pixel(landmarks_list[MOUTH_CORNER_INDICES[0]], frame_width, frame_height))
    p_c2 = np.array(get_landmark_pixel(landmarks_list[MOUTH_CORNER_INDICES[1]], frame_width, frame_height))
    dist_h = np.linalg.norm(p_c1 - p_c2)

    if dist_h == 0:
        return 0.0

    # 2. Vertical distances across 3 pairs of lip landmarks
    p_t1 = np.array(get_landmark_pixel(landmarks_list[MOUTH_TOP_INDICES[0]], frame_width, frame_height))
    p_b1 = np.array(get_landmark_pixel(landmarks_list[MOUTH_BOTTOM_INDICES[0]], frame_width, frame_height))
    dist_v1 = np.linalg.norm(p_t1 - p_b1)

    p_t2 = np.array(get_landmark_pixel(landmarks_list[MOUTH_TOP_INDICES[1]], frame_width, frame_height))
    p_b2 = np.array(get_landmark_pixel(landmarks_list[MOUTH_BOTTOM_INDICES[1]], frame_width, frame_height))
    dist_v2 = np.linalg.norm(p_t2 - p_b2)

    p_t3 = np.array(get_landmark_pixel(landmarks_list[MOUTH_TOP_INDICES[2]], frame_width, frame_height))
    p_b3 = np.array(get_landmark_pixel(landmarks_list[MOUTH_BOTTOM_INDICES[2]], frame_width, frame_height))
    dist_v3 = np.linalg.norm(p_t3 - p_b3)

    mar = (dist_v1 + dist_v2 + dist_v3) / (2.0 * dist_h)
    return float(mar)


class YawnDetector:
    """
    Tracks mouth opening duration to detect and count authentic yawns,
    filtering out ordinary talking and singing.
    """
    def __init__(self, mar_threshold=MAR_THRESHOLD, yawn_frames=YAWN_CONSECUTIVE_FRAMES):
        self.mar_threshold = mar_threshold
        self.yawn_frames = yawn_frames
        self.open_frames = 0
        self.total_yawns = 0
        self.is_yawning = False
        self._yawn_counted = False

    def update(self, mar):
        """
        Updates the yawning state machine based on the current MAR.
        Returns: (is_yawning, total_yawns, open_frames)
        """
        if mar > self.mar_threshold:
            self.open_frames += 1

            if self.open_frames >= self.yawn_frames:
                self.is_yawning = True

                # Count the yawn once per yawning episode
                if not self._yawn_counted:
                    self.total_yawns += 1
                    self._yawn_counted = True
        else:
            # Mouth has closed
            self.open_frames = 0
            self.is_yawning = False
            self._yawn_counted = False

        return self.is_yawning, self.total_yawns, self.open_frames

    def reset(self):
        """Resets the yawn counter."""
        self.open_frames = 0
        self.total_yawns = 0
        self.is_yawning = False
        self._yawn_counted = False


def draw_mouth_annotations(frame, mouth_points, is_yawning=False):
    """
    Draws polygon outline around the lips.
    Turns Red/Orange during a yawn, Cyan when normal.
    """
    if mouth_points is None:
        return frame

    color = (0, 0, 255) if is_yawning else (255, 255, 0)
    thickness = 2 if is_yawning else 1

    cv2.polylines(frame, [mouth_points], isClosed=True, color=color, thickness=thickness)

    for pt in mouth_points:
        cv2.circle(frame, tuple(pt), radius=2, color=(0, 255, 255), thickness=-1)

    return frame


# Standalone testing block for Stage 9
if __name__ == "__main__":
    print("--- Stage 9: Yawning Detection (MAR) Test ---")
    print("Starting webcam... (Press 'q' to quit)")

    camera = start_camera(0)
    if camera is None:
        print("[-] Exiting: Unable to open webcam.")
        exit()

    face_detector = create_face_detector()
    yawn_detector = YawnDetector(mar_threshold=MAR_THRESHOLD, yawn_frames=YAWN_CONSECUTIVE_FRAMES)

    while True:
        success, frame = get_frame(camera)
        if not success:
            print("[-] Error: Unable to read frame.")
            break

        frame_height, frame_width = frame.shape[:2]

        # 1. Detect facial landmarks
        landmarks = detect_face_landmarks(frame, face_detector)

        if landmarks is not None:
            # 2. Calculate MAR
            mar = calculate_mar(landmarks, frame_width, frame_height)

            # 3. Update Yawn Detector
            is_yawning, total_yawns, open_frames = yawn_detector.update(mar)

            # 4. Extract mouth coordinates & draw
            mouth_pts = extract_mouth_landmarks(landmarks, frame_width, frame_height)
            frame = draw_mouth_annotations(frame, mouth_pts, is_yawning)

            # 5. Display Status Dashboard
            status_text = "YAWNING DETECTED!" if is_yawning else "Mouth: Normal"
            status_color = (0, 0, 255) if is_yawning else (0, 255, 0)

            # Information panel
            cv2.rectangle(frame, (15, 15), (320, 140), (40, 40, 40), -1)
            cv2.rectangle(frame, (15, 15), (320, 140), (0, 255, 255), 2)

            cv2.putText(frame, f"Yawns: {total_yawns}", (30, 45),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)
            cv2.putText(frame, f"Status: {status_text}", (30, 75),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, status_color, 2)
            cv2.putText(frame, f"MAR   : {mar:.3f} (Threshold: {MAR_THRESHOLD})", (30, 105),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            cv2.putText(frame, f"Open Frames: {open_frames} / {YAWN_CONSECUTIVE_FRAMES}", (30, 125),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)

            # Banner if yawning
            if is_yawning:
                cv2.putText(frame, "WARNING: YAWN DETECTED (FATIGUE RISK)", (30, frame_height - 60),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 140, 255), 2)

        else:
            cv2.putText(frame, "No Face in View", (20, 40),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

        # Instructions
        cv2.putText(frame, "Stage 9: Yawning Detection (Press 'q' to Quit)", (20, frame_height - 20),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)

        cv2.imshow("Stage 9: Yawn Detection", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            print(f"[+] Total Yawns Detected: {yawn_detector.total_yawns}")
            print("[+] 'q' pressed. Exiting...")
            break

    face_detector.close()
    release_camera(camera)
