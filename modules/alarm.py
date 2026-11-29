# modules/alarm.py
# Member 4 Responsibility: Pygame Audio Alert System (Non-Blocking Audio Alarm)

import pygame
import os
import sys

# Ensure parent directory is accessible
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


class AlarmManager:
    """
    Manages audio alerts using Pygame's non-blocking mixer.
    - Plays audio on a background thread so the video feed never freezes.
    - Loops continuously while drowsiness is detected.
    - Stops immediately when the driver reopens their eyes.
    """
    def __init__(self, sound_path=None):
        if sound_path is None:
            # Default to assets/alarm.wav relative to project root
            base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
            self.sound_path = os.path.join(base_dir, "assets", "alarm.wav")
        else:
            self.sound_path = sound_path

        self.is_playing = False
        self.sound = None
        self._init_mixer()

    def _init_mixer(self):
        """Initializes Pygame mixer and loads the sound file."""
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=512)
            
            # If sound file doesn't exist, create a clean beep tone automatically
            if not os.path.exists(self.sound_path):
                self._generate_beep_file(self.sound_path)

            self.sound = pygame.mixer.Sound(self.sound_path)
            print(f"[+] Alarm audio loaded successfully: {self.sound_path}")
        except Exception as e:
            print(f"[-] Warning: Failed to initialize audio alarm: {e}")
            self.sound = None

    def _generate_beep_file(self, filepath):
        """Generates a synthetic beep tone if assets/alarm.wav is missing."""
        import wave, math, struct
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        sample_rate = 44100
        duration = 0.8
        frequency = 880.0  # High pitch alert frequency
        num_samples = int(sample_rate * duration)
        with wave.open(filepath, 'w') as wav_file:
            wav_file.setnchannels(1)
            wav_file.setsampwidth(2)
            wav_file.setframerate(sample_rate)
            for i in range(num_samples):
                # Sine wave formula
                value = int(32767.0 * math.sin(2.0 * math.pi * frequency * (i / sample_rate)))
                data = struct.pack('<h', value)
                wav_file.writeframesraw(data)
        print(f"[+] Synthetic alert tone created at: {filepath}")

    def trigger_alarm(self):
        """
        Starts playing the alarm in a continuous loop if not already playing.
        Non-blocking: Will not slow down the camera frame rate!
        """
        if self.sound is not None and not self.is_playing:
            # loops=-1 causes the audio to repeat indefinitely until stopped
            self.sound.play(loops=-1)
            self.is_playing = True

    def stop_alarm(self):
        """
        Immediately silences the alarm when the driver is alert.
        """
        if self.sound is not None and self.is_playing:
            self.sound.stop()
            self.is_playing = False


# Standalone testing block for Stage 8
if __name__ == "__main__":
    import cv2
    from modules.camera import start_camera, get_frame, release_camera
    from modules.face_detection import create_face_detector, detect_face_landmarks
    from modules.eye_detection import extract_eye_landmarks, get_eyes_ear, draw_eye_annotations, EAR_THRESHOLD
    from modules.drowsiness import DrowsinessDetector, draw_drowsiness_alerts

    print("--- Stage 8: Integrated Audio + Visual Alarm Test ---")
    print("Starting webcam... (Press 'q' to quit)")

    camera = start_camera(0)
    if camera is None:
        print("[-] Exiting: Unable to open webcam.")
        exit()

    face_detector = create_face_detector()
    drowsiness_detector = DrowsinessDetector(ear_threshold=EAR_THRESHOLD, warning_frames=10, drowsy_frames=20)
    alarm_manager = AlarmManager()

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

            # 4. Audio Alarm Triggering
            if is_drowsy:
                alarm_manager.trigger_alarm()
            else:
                alarm_manager.stop_alarm()

            # 5. Draw eye outlines
            frame = draw_eye_annotations(frame, left_eye, right_eye, is_closed=(avg_ear < EAR_THRESHOLD))

            # 6. Draw Visual Warnings & Dashboard
            frame = draw_drowsiness_alerts(frame, state, closed_frames, total_alerts, frame_height, frame_width)

            # Audio Status Badge on Screen
            audio_text = "ALARM: SOUNDING!" if alarm_manager.is_playing else "ALARM: SILENT"
            audio_color = (0, 0, 255) if alarm_manager.is_playing else (0, 255, 0)
            cv2.putText(frame, audio_text, (frame_width - 240, 45), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, audio_color, 2)

        else:
            # Silence alarm if face leaves the screen
            alarm_manager.stop_alarm()
            cv2.putText(frame, "No Face in View", (20, 40),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

        # Instructions
        cv2.putText(frame, "Stage 8: Audio Warning System (Press 'q' to Quit)", (20, frame_height - 20),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)

        cv2.imshow("Stage 8: Drowsiness with Audio Alarm", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            print(f"[+] Total Drowsiness Alerts: {drowsiness_detector.total_alerts}")
            print("[+] 'q' pressed. Exiting...")
            break

    # Clean up all resources
    alarm_manager.stop_alarm()
    face_detector.close()
    release_camera(camera)
    pygame.mixer.quit()
