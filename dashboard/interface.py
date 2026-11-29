# dashboard/interface.py
# Member 4 Responsibility: Professional Streamlit Dashboard for Driver Monitoring System

import streamlit as st
import cv2
import time
import os
import sys
import pandas as pd
import numpy as np

# Ensure parent directory is accessible
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from modules.camera import start_camera, get_frame, release_camera
from modules.face_detection import create_face_detector, detect_face_landmarks, draw_landmarks_on_face
from modules.eye_detection import extract_eye_landmarks, get_eyes_ear, draw_eye_annotations, EAR_THRESHOLD
from modules.blink_detection import BlinkDetector
from modules.drowsiness import DrowsinessDetector, draw_drowsiness_alerts
from modules.yawn_detection import calculate_mar, extract_mouth_landmarks, draw_mouth_annotations, YawnDetector
from modules.head_pose import estimate_head_pose
from modules.fatigue_score import FatigueCalculator
from modules.alarm import AlarmManager
from modules.data_logger import log_session_data, get_session_history

# Page Configuration
st.set_page_config(
    page_title="AI Driver Drowsiness Detection System",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling
st.markdown("""
<style>
    .main-title {
        font-size: 2.2rem;
        font-weight: 700;
        color: #1E88E5;
        margin-bottom: 0px;
    }
    .sub-title {
        font-size: 1.05rem;
        color: #9E9E9E;
        margin-bottom: 20px;
    }
    .status-normal {
        background-color: #1b5e20;
        color: white;
        padding: 8px 16px;
        border-radius: 8px;
        font-weight: bold;
        text-align: center;
    }
    .status-warning {
        background-color: #f57f17;
        color: black;
        padding: 8px 16px;
        border-radius: 8px;
        font-weight: bold;
        text-align: center;
    }
    .status-critical {
        background-color: #b71c1c;
        color: white;
        padding: 8px 16px;
        border-radius: 8px;
        font-weight: bold;
        text-align: center;
        animation: blinker 1s linear infinite;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🚗 AI Driver Drowsiness Detection Dashboard</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Computer Vision & AI-Powered Real-Time Driver Fatigue Monitoring</div>', unsafe_allow_html=True)

# Sidebar: System Controls & Sensitivity Settings
st.sidebar.header("⚙️ System Configuration")
ear_thresh = st.sidebar.slider("Eye Aspect Ratio (EAR) Threshold", 0.15, 0.32, float(EAR_THRESHOLD), 0.01)
mar_thresh = st.sidebar.slider("Mouth Aspect Ratio (MAR) Threshold", 0.40, 0.80, 0.55, 0.01)
drowsy_frames_thresh = st.sidebar.slider("Drowsiness Frame Limit", 10, 40, 20, 1)
enable_sound = st.sidebar.checkbox("Enable Audio Alarm", value=True)

st.sidebar.markdown("---")
st.sidebar.markdown("### 👥 Project Team")
st.sidebar.info("""
**Team Members:**
- Member 1: OpenCV & Face Detection
- Member 2: Eye Tracking, EAR & Blinks
- Member 3: Yawning, Head Pose & Fatigue
- Member 4: Alarm, Dashboard & Integration
""")

# Dashboard Tabs
tab_live, tab_history, tab_about = st.tabs(["🎥 Live Monitor", "📊 Trip History & Analytics", "ℹ️ System Architecture"])

with tab_live:
    col_video, col_telemetry = st.columns([7, 3])

    with col_telemetry:
        st.subheader("📈 Driver Telemetry")
        status_placeholder = st.empty()
        
        m_col1, m_col2 = st.columns(2)
        with m_col1:
            blink_metric = st.empty()
            ear_metric = st.empty()
        with m_col2:
            yawn_metric = st.empty()
            mar_metric = st.empty()

        alert_metric = st.empty()
        head_metric = st.empty()
        fatigue_bar = st.empty()
        timer_metric = st.empty()

    with col_video:
        video_placeholder = st.empty()
        run_camera = st.checkbox("▶️ Start Driver Monitoring System", value=False)

    if run_camera:
        camera = start_camera(0)
        if camera is None:
            st.error("Failed to access laptop webcam. Make sure no other program is using it.")
        else:
            face_detector = create_face_detector()
            blink_detector = BlinkDetector()
            drowsiness_detector = DrowsinessDetector(ear_threshold=ear_thresh, drowsy_frames=drowsy_frames_thresh)
            yawn_detector = YawnDetector(mar_threshold=mar_thresh)
            fatigue_calculator = FatigueCalculator()
            alarm_manager = AlarmManager() if enable_sound else None

            session_start_time = time.time()
            max_fatigue_seen = 0.0

            try:
                while run_camera:
                    success, frame = get_frame(camera)
                    if not success:
                        st.warning("Frame read failed.")
                        break

                    frame_height, frame_width = frame.shape[:2]
                    elapsed = time.time() - session_start_time
                    mins, secs = divmod(int(elapsed), 60)
                    timer_str = f"{mins:02d}:{secs:02d}"

                    # AI Processing
                    landmarks = detect_face_landmarks(frame, face_detector)

                    if landmarks is not None:
                        # 1. Eyes & EAR
                        left_eye, right_eye = extract_eye_landmarks(landmarks, frame_width, frame_height)
                        _, _, avg_ear = get_eyes_ear(left_eye, right_eye)

                        # 2. Blinks
                        total_blinks, _, is_closed = blink_detector.update(avg_ear, ear_threshold=ear_thresh)

                        # 3. Drowsiness
                        drowsy_state, is_drowsy, closed_frames, total_alerts = drowsiness_detector.update(avg_ear)

                        # 4. Yawning
                        mar = calculate_mar(landmarks, frame_width, frame_height)
                        is_yawning, total_yawns, _ = yawn_detector.update(mar)

                        # 5. Head Pose
                        pitch, yaw, roll, head_state = estimate_head_pose(landmarks, frame_width, frame_height)

                        # 6. Fatigue Score
                        fatigue_score, fatigue_level, _ = fatigue_calculator.calculate(
                            closed_frames, total_yawns, head_state, is_drowsy
                        )
                        max_fatigue_seen = max(max_fatigue_seen, fatigue_score)

                        # 7. Audio Alarm
                        if alarm_manager:
                            if is_drowsy or fatigue_level == "CRITICAL":
                                alarm_manager.trigger_alarm()
                            else:
                                alarm_manager.stop_alarm()

                        # 8. Annotations on video
                        frame = draw_landmarks_on_face(frame, landmarks)
                        frame = draw_eye_annotations(frame, left_eye, right_eye, is_closed)
                        mouth_pts = extract_mouth_landmarks(landmarks, frame_width, frame_height)
                        frame = draw_mouth_annotations(frame, mouth_pts, is_yawning)
                        frame = draw_drowsiness_alerts(frame, drowsy_state, closed_frames, total_alerts, frame_height, frame_width)

                        # Update Live Telemetry Metrics
                        if drowsy_state == "CRITICAL":
                            status_placeholder.markdown('<div class="status-critical">⚠️ CRITICAL: DROWSINESS DETECTED!</div>', unsafe_allow_html=True)
                        elif drowsy_state == "WARNING":
                            status_placeholder.markdown('<div class="status-warning">⚡ WARNING: DROWSINESS RISK</div>', unsafe_allow_html=True)
                        else:
                            status_placeholder.markdown('<div class="status-normal">✅ NORMAL: DRIVER ALERT</div>', unsafe_allow_html=True)

                        blink_metric.metric("Blinks", total_blinks)
                        yawn_metric.metric("Yawns", total_yawns)
                        ear_metric.metric("EAR", f"{avg_ear:.3f}")
                        mar_metric.metric("MAR", f"{mar:.3f}")
                        alert_metric.metric("Total Warnings", total_alerts)
                        head_metric.metric("Head Position", head_state[:18])
                        fatigue_bar.progress(int(fatigue_score), text=f"Fatigue Score: {fatigue_score}% ({fatigue_level})")
                        timer_metric.caption(f"⏱️ Session Duration: {timer_str}")

                    else:
                        if alarm_manager:
                            alarm_manager.stop_alarm()
                        status_placeholder.warning("⚠️ Face Not Detected in Camera View")

                    # Convert OpenCV BGR to RGB for Streamlit rendering
                    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                    video_placeholder.image(rgb_frame, channels="RGB", use_column_width=True)

                    time.sleep(0.01)

            finally:
                if alarm_manager:
                    alarm_manager.stop_alarm()
                face_detector.close()
                release_camera(camera)

                final_status = "CRITICAL" if drowsiness_detector.total_alerts > 0 else "NORMAL"
                log_session_data(
                    duration_sec=time.time() - session_start_time,
                    blinks=blink_detector.total_blinks,
                    yawns=yawn_detector.total_yawns,
                    alerts=drowsiness_detector.total_alerts,
                    max_fatigue=max_fatigue_seen,
                    final_status=final_status
                )
                st.success("Session finished and saved to data/history.csv!")

with tab_history:
    st.subheader("📋 Past Driving Session History")
    history_df = get_session_history()

    if not history_df.empty:
        st.dataframe(history_df, use_container_width=True)

        st.subheader("📊 Fatigue and Alert Trends")
        chart_col1, chart_col2 = st.columns(2)
        with chart_col1:
            st.markdown("**Max Fatigue Score Trend**")
            st.line_chart(history_df["Max_Fatigue_Score"])
        with chart_col2:
            st.markdown("**Total Alerts per Session**")
            st.bar_chart(history_df["Total_Alerts"])
    else:
        st.info("No driving sessions recorded yet. Start a session in the 'Live Monitor' tab to log data.")

with tab_about:
    st.subheader("💡 System Architecture & Technical Specifications")
    st.markdown("""
    ### System Modules:
    - **OpenCV**: Handles 30 FPS video streaming and real-time Heads-Up Display (HUD) graphics.
    - **MediaPipe Face Mesh**: Deep learning model inferencing 478 3D landmarks in real time on CPU.
    - **Eye Aspect Ratio (EAR)**: Geometric distance ratio detecting eye closures and micro-sleep.
    - **Mouth Aspect Ratio (MAR)**: Identifies prolonged mouth opening characteristic of fatigue yawning.
    - **Head Pose Estimation**: Utilizes OpenCV `solvePnP` with 3D-2D point correspondence for nodding detection.
    - **Fatigue Calculator**: Cumulative score combining ocular, yawning, and head orientation indicators.
    - **Pygame Audio Mixer**: Non-blocking asynchronous alarm alerting the driver without camera lag.
    """)
