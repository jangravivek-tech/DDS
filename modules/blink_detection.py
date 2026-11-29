# modules/blink_detection.py
# Member 2 Responsibility: Blink Detection and Counting Logic

import cv2
import sys
import os

# Ensure parent directory is accessible
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from modules.camera import start_camera, get_frame, release_camera
from modules.face_detection import create_face_detector, detect_face_landmarks
from modules.eye_detection import extract_eye_landmarks, get_eyes_ear, draw_eye_annotations, EAR_THRESHOLD


class BlinkDetector:
    """
    A simple blink detector that tracks eyelid transitions.
    A blink is counted when eyes close briefly (between MIN_FRAMES and MAX_FRAMES)
    and then reopen.
    """
    def __init__(self, min_frames=2, max_frames=12):
        self.total_blinks = 0
        self.closed_frames = 0
        self.min_frames = min_frames  # Minimum frames to filter out camera noise
        self.max_frames = max_frames  # Maximum frames for a normal blink (longer is drowsiness)

    def update(self, avg_ear, ear_threshold=EAR_THRESHOLD):
        """
        Updates the blink detector state based on the current EAR.
        Returns: (total_blinks, closed_frames, is_blinking)
        """
        is_eye_closed = avg_ear < ear_threshold

        if is_eye_closed:
            # Eye is currently closed, increment consecutive counter
            self.closed_frames += 1
        else:
            # Eye has just reopened!
            # Check if it was closed for the duration of a normal blink
            if self.min_frames <= self.closed_frames <= self.max_frames:
                self.total_blinks += 1
            
            # Reset closed frame counter as eyes are open
            self.closed_frames = 0

        return self.total_blinks, self.closed_frames, is_eye_closed

    def reset(self):
        """Resets the blink counter."""
        self.total_blinks = 0
        self.closed_frames = 0


# Standalone testing block for Stage 6
if __name__ == "__main__":
    print("--- Stage 6: Blink Detection and Counter Test ---")
    print("Starting webcam... (Press 'q' to quit)")
    
    camera = start_camera(0)
    if camera is None:
        print("[-] Exiting: Unable to open webcam.")
        exit()

    face_detector = create_face_detector()
    blink_detector = BlinkDetector(min_frames=2, max_frames=12)

    while True:
        success, frame = get_frame(camera)
        if not success:
            print("[-] Error: Unable to read frame.")
            break

        frame_height, frame_width = frame.shape[:2]

        # 1. Detect facial landmarks
        landmarks = detect_face_landmarks(frame, face_detector)

        if landmarks is not None:
            # 2. Extract eye points & calculate EAR
            left_eye, right_eye = extract_eye_landmarks(landmarks, frame_width, frame_height)
            _, _, avg_ear = get_eyes_ear(left_eye, right_eye)

            # 3. Update blink counter
            total_blinks, closed_frames, is_closed = blink_detector.update(avg_ear)

            # 4. Draw visual annotations
            frame = draw_eye_annotations(frame, left_eye, right_eye, is_closed)

            # 5. Visual Dashboard on video frame
            status_text = "EYES CLOSED" if is_closed else "EYES OPEN"
            status_color = (0, 0, 255) if is_closed else (0, 255, 0)

            # Display Blink Count with a highlight box
            cv2.rectangle(frame, (15, 15), (280, 140), (40, 40, 40), -1)
            cv2.rectangle(frame, (15, 15), (280, 140), (0, 255, 255), 2)

            cv2.putText(frame, f"Blinks: {total_blinks}", (30, 50), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 255), 2)
            cv2.putText(frame, f"Status: {status_text}", (30, 80), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, status_color, 2)
            cv2.putText(frame, f"EAR   : {avg_ear:.3f}", (30, 105), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            cv2.putText(frame, f"Closed: {closed_frames} frames", (30, 125), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)

        else:
            cv2.putText(frame, "No Face in View", (20, 40), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

        # Instructions
        cv2.putText(frame, "Stage 6: Blink Detection (Press 'q' to Quit)", (20, frame_height - 20), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)

        cv2.imshow("Stage 6: Blink Counter", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            print(f"[+] Total Blinks recorded during session: {blink_detector.total_blinks}")
            print("[+] 'q' pressed. Exiting...")
            break

    face_detector.close()
    release_camera(camera)
