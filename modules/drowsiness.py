# modules/drowsiness.py
# Member 3 Responsibility: Drowsiness Detection Logic via Prolonged Eye Closure

import cv2
import sys
import os

# Ensure parent directory is accessible
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from modules.camera import start_camera, get_frame, release_camera
from modules.face_detection import create_face_detector, detect_face_landmarks
from modules.eye_detection import extract_eye_landmarks, get_eyes_ear, draw_eye_annotations, EAR_THRESHOLD


class DrowsinessDetector:
    """
    Monitors eye closure duration and classifies driver state into:
    1. NORMAL  : Eyes open or natural blinking.
    2. WARNING : Eyes closed longer than normal blink (e.g. > 10 frames).
    3. DROWSY  : Prolonged closure / Micro-sleep (e.g. >= 20 frames).
    """
    def __init__(self, ear_threshold=EAR_THRESHOLD, warning_frames=10, drowsy_frames=20):
        self.ear_threshold = ear_threshold
        self.warning_frames = warning_frames  # Frames before triggering mild warning (~0.4s)
        self.drowsy_frames = drowsy_frames    # Frames before triggering critical alert (~0.8s - 1.0s)

        self.closed_frames = 0
        self.total_alerts = 0
        self.is_drowsy = False
        self._alert_counted = False  # Debounce flag to count each drowsy episode only once

    def update(self, avg_ear):
        """
        Updates the drowsiness state machine based on the current EAR.
        Returns: (state, is_drowsy, closed_frames, total_alerts)
        """
        if avg_ear < self.ear_threshold:
            self.closed_frames += 1

            if self.closed_frames >= self.drowsy_frames:
                self.is_drowsy = True
                state = "CRITICAL"

                # Increment alert counter once per drowsy event (debounce)
                if not self._alert_counted:
                    self.total_alerts += 1
                    self._alert_counted = True

            elif self.closed_frames >= self.warning_frames:
                self.is_drowsy = False
                state = "WARNING"
            else:
                self.is_drowsy = False
                state = "NORMAL"

        else:
            # Eyes are open: reset counters
            self.closed_frames = 0
            self.is_drowsy = False
            self._alert_counted = False
            state = "NORMAL"

        return state, self.is_drowsy, self.closed_frames, self.total_alerts

    def reset(self):
        """Resets the detector history."""
        self.closed_frames = 0
        self.total_alerts = 0
        self.is_drowsy = False
        self._alert_counted = False


def draw_drowsiness_alerts(frame, state, closed_frames, total_alerts, frame_height, frame_width):
    """
    Overlays high-visibility visual warnings on the video frame.
    """
    # 1. State-specific visual banner
    if state == "CRITICAL":
        # Draw flashing thick red border around entire frame
        cv2.rectangle(frame, (0, 0), (frame_width - 1, frame_height - 1), (0, 0, 255), 10)

        # Draw red warning box
        cv2.rectangle(frame, (20, frame_height // 2 - 50), (frame_width - 20, frame_height // 2 + 50), (0, 0, 255), -1)
        cv2.putText(frame, "DROWSINESS DETECTED! WAKE UP!", (35, frame_height // 2 + 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 3)

    elif state == "WARNING":
        # Yellow border
        cv2.rectangle(frame, (0, 0), (frame_width - 1, frame_height - 1), (0, 255, 255), 5)
        cv2.putText(frame, "DRIVER ALERT: EYE CLOSURE DETECTED", (30, 160),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)

    # 2. Status Dashboard in upper-left
    panel_color = (0, 0, 180) if state == "CRITICAL" else (40, 40, 40)
    cv2.rectangle(frame, (15, 15), (320, 130), panel_color, -1)
    cv2.rectangle(frame, (15, 15), (320, 130), (0, 255, 255), 2)

    status_color = (0, 0, 255) if state == "CRITICAL" else ((0, 255, 255) if state == "WARNING" else (0, 255, 0))

    cv2.putText(frame, f"Driver State: {state}", (30, 45),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, status_color, 2)
    cv2.putText(frame, f"Closed Frames: {closed_frames} / 20", (30, 75),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
    cv2.putText(frame, f"Total Alerts  : {total_alerts}", (30, 105),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)

    return frame


# Standalone testing block for Stage 7
if __name__ == "__main__":
    print("--- Stage 7: Drowsiness Detection & Prolonged Closure Test ---")
    print("Starting webcam... (Press 'q' to quit)")

    camera = start_camera(0)
    if camera is None:
        print("[-] Exiting: Unable to open webcam.")
        exit()

    face_detector = create_face_detector()
    drowsiness_detector = DrowsinessDetector(ear_threshold=EAR_THRESHOLD, warning_frames=10, drowsy_frames=20)

    while True:
        success, frame = get_frame(camera)
        if not success:
            print("[-] Error: Unable to read frame.")
            break

        frame_height, frame_width = frame.shape[:2]

        # 1. Detect facial landmarks
        landmarks = detect_face_landmarks(frame, face_detector)

        if landmarks is not None:
            # 2. Extract eyes & calculate EAR
            left_eye, right_eye = extract_eye_landmarks(landmarks, frame_width, frame_height)
            _, _, avg_ear = get_eyes_ear(left_eye, right_eye)

            # 3. Update Drowsiness State Machine
            state, is_drowsy, closed_frames, total_alerts = drowsiness_detector.update(avg_ear)

            # 4. Draw eye outlines
            frame = draw_eye_annotations(frame, left_eye, right_eye, is_closed=(avg_ear < EAR_THRESHOLD))

            # 5. Draw Visual Warnings & Dashboard
            frame = draw_drowsiness_alerts(frame, state, closed_frames, total_alerts, frame_height, frame_width)

        else:
            cv2.putText(frame, "No Face in View", (20, 40),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

        # Instructions at bottom
        cv2.putText(frame, "Stage 7: Drowsiness System (Press 'q' to Quit)", (20, frame_height - 20),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)

        cv2.imshow("Stage 7: Drowsiness Detection", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            print(f"[+] Total Drowsiness Alerts Triggered: {drowsiness_detector.total_alerts}")
            print("[+] 'q' pressed. Exiting...")
            break

    face_detector.close()
    release_camera(camera)
