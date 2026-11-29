

import cv2
import time
import sys
import os

# Ensure modules directory is accessible
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from modules.camera import start_camera, get_frame, release_camera
from modules.face_detection import create_face_detector, detect_face_landmarks, draw_landmarks_on_face
from modules.eye_detection import extract_eye_landmarks, get_eyes_ear, draw_eye_annotations, EAR_THRESHOLD
from modules.blink_detection import BlinkDetector
from modules.drowsiness import DrowsinessDetector, draw_drowsiness_alerts
from modules.yawn_detection import calculate_mar, extract_mouth_landmarks, draw_mouth_annotations, YawnDetector
from modules.head_pose import estimate_head_pose
from modules.fatigue_score import FatigueCalculator
from modules.alarm import AlarmManager
from modules.data_logger import log_session_data


def draw_hud(frame, duration_str, blinks, yawns, alerts, avg_ear, mar, head_state, fatigue_score, fatigue_level, fps):
    """
    Renders an informative, professional Heads-Up Display (HUD) overlay on the camera frame.
    """
    height, width = frame.shape[:2]

    # Semi-transparent telemetry side panel (top-right)
    panel_x1, panel_y1 = width - 290, 10
    panel_x2, panel_y2 = width - 10, 260
    overlay = frame.copy()
    cv2.rectangle(overlay, (panel_x1, panel_y1), (panel_x2, panel_y2), (20, 20, 20), -1)
    cv2.addWeighted(overlay, 0.7, frame, 0.3, 0, frame)
    cv2.rectangle(frame, (panel_x1, panel_y1), (panel_x2, panel_y2), (0, 255, 255), 1)

    # Title & Session Timer
    cv2.putText(frame, "DRIVER TELEMETRY", (panel_x1 + 15, panel_y1 + 25),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
    cv2.putText(frame, f"Session : {duration_str}", (panel_x1 + 15, panel_y1 + 50),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

    # Core Metrics
    cv2.putText(frame, f"Blinks  : {blinks}", (panel_x1 + 15, panel_y1 + 75),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    cv2.putText(frame, f"Yawns   : {yawns}", (panel_x1 + 15, panel_y1 + 100),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    cv2.putText(frame, f"Alerts  : {alerts}", (panel_x1 + 15, panel_y1 + 125),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 100, 255) if alerts > 0 else (255, 255, 255), 1)
    cv2.putText(frame, f"EAR     : {avg_ear:.3f}", (panel_x1 + 15, panel_y1 + 150),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    cv2.putText(frame, f"MAR     : {mar:.3f}", (panel_x1 + 15, panel_y1 + 175),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

    # Head Orientation
    cv2.putText(frame, f"Head    : {head_state[:16]}", (panel_x1 + 15, panel_y1 + 200),
                cv2.FONT_HERSHEY_SIMPLEX, 0.45, (200, 200, 200), 1)

    # Fatigue Indicator
    fatigue_color = (0, 0, 255) if fatigue_level == "CRITICAL" else ((0, 255, 255) if fatigue_level == "WARNING" else (0, 255, 0))
    cv2.putText(frame, f"Fatigue : {fatigue_score}% [{fatigue_level}]", (panel_x1 + 15, panel_y1 + 230),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, fatigue_color, 2)

    # FPS counter in top-left
    cv2.putText(frame, f"FPS: {fps:.1f}", (20, 25),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)

    return frame


def main():
    print("==========================================================")
    print("  DRIVER DROWSINESS DETECTION SYSTEM - STARTING SESSION ")
    print("==========================================================")

    # 1. Initialize all modules
    camera = start_camera(0)
    if camera is None:
        print("[-] Fatal: Could not access laptop webcam.")
        return

    face_detector = create_face_detector()
    blink_detector = BlinkDetector()
    drowsiness_detector = DrowsinessDetector()
    yawn_detector = YawnDetector()
    fatigue_calculator = FatigueCalculator()
    alarm_manager = AlarmManager()

    session_start_time = time.time()
    prev_time = time.time()
    max_fatigue_recorded = 0.0

    print("[+] All detection sub-systems active. Press 'q' on video window to stop.")

    try:
        while True:
            success, frame = get_frame(camera)
            if not success:
                print("[-] Warning: Failed to grab video frame.")
                break

            frame_height, frame_width = frame.shape[:2]

            # Calculate FPS
            current_time = time.time()
            fps = 1.0 / max(0.001, (current_time - prev_time))
            prev_time = current_time

            # Calculate session elapsed time
            elapsed_sec = current_time - session_start_time
            mins, secs = divmod(int(elapsed_sec), 60)
            duration_str = f"{mins:02d}:{secs:02d}"

            # 2. AI Face Mesh Detection
            landmarks = detect_face_landmarks(frame, face_detector)

            if landmarks is not None:
                # 3. Eye Landmark & EAR Processing
                left_eye, right_eye = extract_eye_landmarks(landmarks, frame_width, frame_height)
                left_ear, right_ear, avg_ear = get_eyes_ear(left_eye, right_eye)

                # 4. Blink Detection
                total_blinks, _, is_closed = blink_detector.update(avg_ear)

                # 5. Drowsiness Analysis (Prolonged Eye Closure)
                drowsy_state, is_drowsy, closed_frames, total_alerts = drowsiness_detector.update(avg_ear)

                # 6. Mouth / Yawn Detection (MAR)
                mar = calculate_mar(landmarks, frame_width, frame_height)
                is_yawning, total_yawns, _ = yawn_detector.update(mar)

                # 7. Head Pose Estimation (Nodding / Distraction)
                pitch, yaw, roll, head_state = estimate_head_pose(landmarks, frame_width, frame_height)

                # 8. Cumulative Fatigue Score (0% to 100%)
                fatigue_score, fatigue_level, _ = fatigue_calculator.calculate(
                    closed_frames, total_yawns, head_state, is_drowsy
                )
                max_fatigue_recorded = max(max_fatigue_recorded, fatigue_score)

                # 9. Audio Alarm Management (Non-blocking)
                if is_drowsy or fatigue_level == "CRITICAL":
                    alarm_manager.trigger_alarm()
                else:
                    alarm_manager.stop_alarm()

                # 10. Visual Annotations & HUD Drawing
                frame = draw_landmarks_on_face(frame, landmarks)
                frame = draw_eye_annotations(frame, left_eye, right_eye, is_closed)
                mouth_pts = extract_mouth_landmarks(landmarks, frame_width, frame_height)
                frame = draw_mouth_annotations(frame, mouth_pts, is_yawning)
                frame = draw_drowsiness_alerts(frame, drowsy_state, closed_frames, total_alerts, frame_height, frame_width)

                # Overlay HUD panel
                frame = draw_hud(
                    frame, duration_str, total_blinks, total_yawns, total_alerts,
                    avg_ear, mar, head_state, fatigue_score, fatigue_level, fps
                )

            else:
                # No face visible
                alarm_manager.stop_alarm()
                cv2.putText(frame, "DRIVER NOT DETECTED IN CAMERA VIEW", (30, 60),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

            # Bottom instruction
            cv2.putText(frame, "AI Driver Drowsiness Detection System | Press 'q' to Quit", (20, frame_height - 15),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 255), 1)

            # Display main output window
            cv2.imshow("AI Driver Drowsiness Detection System", frame)

            # Exit key 'q'
            if cv2.waitKey(1) & 0xFF == ord('q'):
                print("[+] 'q' pressed. Ending monitoring session...")
                break

    finally:
        # Final cleanup and session logging
        session_duration = time.time() - session_start_time
        alarm_manager.stop_alarm()
        face_detector.close()
        release_camera(camera)

        final_status = "CRITICAL (DROWSY)" if drowsiness_detector.total_alerts > 0 else "NORMAL (ALERT)"
        log_session_data(
            duration_sec=session_duration,
            blinks=blink_detector.total_blinks,
            yawns=yawn_detector.total_yawns,
            alerts=drowsiness_detector.total_alerts,
            max_fatigue=max_fatigue_recorded,
            final_status=final_status
        )

        print("==========================================================")
        print("                 SESSION SUMMARY REPORT                   ")
        print("==========================================================")
        print(f"Total Duration     : {int(session_duration)} seconds")
        print(f"Total Blinks       : {blink_detector.total_blinks}")
        print(f"Total Yawns        : {yawn_detector.total_yawns}")
        print(f"Drowsiness Alerts  : {drowsiness_detector.total_alerts}")
        print(f"Max Fatigue Score  : {max_fatigue_recorded}%")
        print(f"Session Logged to  : data/history.csv")
        print("==========================================================")


if __name__ == "__main__":
    main()
