<div align="center">
  <p style="font-size: 16pt; margin: 0;">A</p>
  <h1 style="border: none; margin: 6px 0; font-size: 20pt;">Capstone Project Report</h1>
  <p style="font-size: 16pt; margin: 4px 0;">On</p>
  <h1 style="border: none; margin: 6px 0; font-size: 20pt;">Driver Drowsiness Detection System</h1>
  <p style="font-size: 14pt; margin: 14px 0 6px 0;">Submitted during III semester in partial fulfilment of the requirements for the award of degree of</p>
  <p style="font-size: 18pt; font-weight: bold; margin: 4px 0;">Bachelor of Technology</p>
  <p style="font-size: 16pt; margin: 4px 0;">in</p>
  <p style="font-size: 18pt; font-weight: bold; margin: 4px 0;">Robotics &amp; Artificial Intelligence</p>
  <p style="font-size: 16pt; margin: 10px 0 4px 0;">by</p>
  <p style="font-size: 18pt; font-weight: bold; margin: 4px 0;">Prateek (25001020022)</p>
  <p style="font-size: 16pt; margin: 12px 0 4px 0;">Under supervision of</p>
  <p style="font-size: 18pt; font-weight: bold; margin: 4px 0 14px 0;">Dr. Bhaskar Nagar</p>
  <img src="assets/report_figures/ymca_logo.jpeg" alt="J.C. Bose UST YMCA Logo" width="160"/>
  <p style="font-size: 14pt; font-weight: bold; margin: 12px 0 2px 0;">Department of Mechanical Engineering</p>
  <p style="font-size: 14pt; font-weight: bold; margin: 2px 0;">FACULTY OF Robotics &amp; Artificial Intelligence</p>
  <p style="font-size: 14pt; font-weight: bold; margin: 2px 0;">J.C. Bose University of Science &amp; Technology, YMCA</p>
  <p style="font-size: 14pt; font-weight: bold; margin: 2px 0;">Faridabad – 121006</p>
  <p style="font-size: 14pt; font-weight: bold; margin: 6px 0;">July-Dec 2026</p>
</div>

---

\newpage

## CANDIDATE’S DECLARATION

I hereby certify that the work which is being presented in this Project titled **“Driver Drowsiness Detection System”** in fulfilment of the requirements for the degree of **Bachelor of Technology in Robotics & Artificial Intelligence** and submitted to **“J.C. Bose University of Science and Technology, YMCA, Faridabad”**, is an authentic record of my own work carried out under the supervision of **Dr. Bhaskar Nagar**.

The work contained in this project has not been submitted to any other University or Institute for the award of any degree or diploma by me.

<br><br><br>

<div align="right">
  <strong>Student’s Signature</strong><br>
  <strong>Prateek (25001020022)</strong>
</div>

---

\newpage

## CERTIFICATE

It is hereby certified that the project titled **“Driver Drowsiness Detection System”** submitted by **Prateek (25001020022)** of **2nd Year (III Semester)** to **“J. C. Bose University of Science and Technology, YMCA, Faridabad”** for the award of the degree of **Bachelor of Technology in Robotics & Artificial Intelligence** is a record of a bonafide work carried out by him in the Project Lab – J.C. Bose University of Science and Technology, YMCA, Faridabad under my supervision as mentor for **DEC-2026** examination.

In my opinion, the project has reached the standards of fulfilling the requirements of the regulations to the degree.

<br><br><br>

<div align="right">
  <strong>Dr. Bhaskar Nagar</strong><br>
  <strong>(Mentor)</strong><br>
  Department of Mechanical Engineering<br>
  J.C. Bose University of Science &amp; Technology, YMCA, Faridabad
</div>

---

\newpage

## ACKNOWLEDGEMENT

I have taken efforts in this project. However, it would not have been possible without the kind support and help of many individuals.

I would like to extend my sincere thanks to all them. I am highly indebted to my mentor **Dr. Bhaskar Nagar** for their guidance and constant supervision as well as for providing necessary information regarding the project & also for their support in completing the project.

I would like to express my gratitude towards my parents & members of **J.C. Bose University of Science and Technology** for their kind cooperation and encouragement which helped in the completion of this project. I would like to express my special gratitude and thanks to **Department of Mechanical Engineering** as well for their guidance.

<br><br><br>

<div align="right">
  <strong>Student’s Signature</strong><br>
  <strong>Prateek (25001020022)</strong>
</div>

---

\newpage

## TABLE OF CONTENTS

- **Candidate’s Declaration**
- **Certificate**
- **Acknowledgement**
- **List of Figures**
- **List of Tables**
- **Chapter 1: Introduction**
  - 1.1 Introduction of the project
  - 1.2 Problem Statement
  - 1.3 Objectives of the project
  - 1.4 Learning from the project
- **Chapter 2: Literature Review / Related Work**
  - 2.1 Related studies or Existing Systems
- **Chapter 3: Methodology**
  - 3.1 System/Model Architecture
  - 3.2 Dataset/ Data Collection
  - 3.3 Tools and Technologies Used
  - 3.4 Algorithms/Techniques Implemented
- **Chapter 4: Implementation**
  - 4.1 System Design
  - 4.2 Module Description
  - 4.3 Flowcharts/ Diagrams
  - 4.4 Development Process (Frontend and Backend)
- **Chapter 5: Results and Discussion**
  - 5.1 Experimental Setup
  - 5.2 Evaluation Metrics
  - 5.3 Results Analysis
- **Chapter 6: Conclusion and Future Work**
  - 6.1 Conclusion
  - 6.2 Limitations
  - 6.3 Future Scope
- **References**

---

\newpage

## LIST OF FIGURES

| Figure No. | Figure Title | Section |
| :--- | :--- | :--- |
| **Figure 3.1** | High-Level System Architecture of AI-Based Driver Drowsiness Detection | Section 3.1 |
| **Figure 3.2** | Geometric Landmark Topologies for Ocular (EAR) and Oral (MAR) Analysis | Section 3.4 |
| **Figure 3.3** | Head Pose Estimation via Perspective-n-Point (`solvePnP`) and Classification Regions | Section 3.4 |
| **Figure 4.1** | Modular Software Architecture and Runtime Orchestration | Section 4.3 |
| **Figure 4.2** | Finite State Machine for Blink Detection and Micro-Sleep Classification | Section 4.3 |
| **Figure 5.1** | Recorded Driving Session Telemetry (`data/history.csv`, Nov 2026) | Section 5.3 |
| **Figure 5.2** | Multi-Factor Fatigue Weighting and Temporal Debounce Response | Section 5.3 |

---

## LIST OF TABLES

| Table No. | Table Title | Section |
| :--- | :--- | :--- |
| **Table 2.1** | Comparative Evaluation of Existing and Proposed Fatigue Detection Methodologies | Section 2.1 |
| **Table 3.1** | Software Stack and Environment Specifications (Verified Setup) | Section 3.3 |
| **Table 3.2** | MediaPipe Face Mesh Landmark Index Mapping for Ocular, Oral, and Pose Pipelines | Section 3.4 |
| **Table 4.1** | Modular Software Architecture and File Inventory | Section 4.2 |
| **Table 5.1** | Empirical Driving Session Telemetry Recorded in `data/history.csv` | Section 5.3 |
| **Table 5.2** | Verified CPU Inference Throughput and State-Machine Validation Summary | Section 5.3 |

---

\newpage

# CHAPTER 1: INTRODUCTION

## 1.1 Introduction of the Project
Road traffic safety remains a critical global engineering and public health challenge. According to the World Health Organization (WHO), road traffic crashes cause approximately 1.19 million fatalities annually worldwide, with driver fatigue, drowsiness, and sustained inattention recognized as primary contributing factors in 20% to 30% of severe highway collisions. Drowsiness progressively degrades cognitive vigilance, impairs psychomotor coordination, narrows peripheral awareness, and severely delays emergency braking reaction times. At typical highway cruising speeds of 100 km/h (approximately 27.8 m/s), a brief 2-second **micro-sleep** episode causes the vehicle to travel more than 55 meters completely unguided.

Conventional automotive safety mechanisms—such as seatbelts, airbags, and anti-lock braking systems (ABS)—are predominantly passive or reactive safeguards that mitigate injury after loss of control has already begun. Modern Intelligent Transportation Systems (ITS) increasingly emphasize **active, preventive driver-assistance monitoring** capable of identifying physiological signs of exhaustion before a collision occurs. The **AI-Based Driver Drowsiness Detection System** developed in this capstone project provides a real-time, non-intrusive, computer-vision-driven safety solution using a standard webcam and CPU-based deep learning inference.

By extracting 478 three-dimensional facial landmarks via Google's MediaPipe Face Mesh and evaluating geometric ratios—specifically the **Eye Aspect Ratio (EAR)** and **Mouth Aspect Ratio (MAR)**—alongside 3D **Head Pose Estimation (`solvePnP`)**, the system detects prolonged eye closure, frequent yawning, and head nodding in real time. These signals are fused into a continuous **Multi-Factor Fatigue Score (0% to 100%)** that drives a real-time OpenCV Heads-Up Display (HUD), an asynchronous Pygame auditory siren, persistent CSV session logging, and an interactive Streamlit web analytics dashboard.

## 1.2 Problem Statement
Existing approaches to driver fatigue detection exhibit substantial practical, ergonomic, and economic barriers that limit widespread adoption in consumer and commercial vehicles:
- **Intrusive Physiological Sensing:** Biomedical techniques based on Electroencephalography (EEG), Electrocardiography (ECG), or Electrooculography (EOG) require electrodes or wearable bands in direct skin contact. Drivers experience physical discomfort during extended trips, making continuous deployment impractical.
- **Delayed Vehicular Telemetry:** Chassis-level systems that monitor steering wheel micro-corrections or lane departure detect fatigue indirectly and often trigger warnings only after the vehicle has already drifted across lane markings.
- **High Hardware and GPU Cost:** End-to-end deep video architectures such as 3D Convolutional Neural Networks (3D-CNNs) or Vision Transformers require dedicated GPU accelerators, increasing hardware cost and thermal load for edge deployment.
- **False-Positive Alarm Fatigue:** Naive threshold-based vision detectors frequently mistake natural eye blinks (100–400 ms) or ordinary speech for drowsiness, causing driver annoyance and manual disabling of the alert system.

Therefore, there is a clear engineering need for a **non-intrusive, scale-invariant, explainable, and computationally lightweight** drowsiness detection system that executes reliably in real time on standard CPU hardware.

## 1.3 Objectives of the Project
The primary objective of this project is to design, implement, and validate a modular, real-time AI-based driver drowsiness monitoring system using Python, OpenCV, MediaPipe, NumPy, Pygame, Pandas, and Streamlit. The specific technical objectives are:
- **Real-Time Video Acquisition:** Interface with a standard USB/integrated webcam via OpenCV DirectShow capture with horizontal mirror orientation for natural in-cabin alignment.
- **Dense 3D Facial Mesh Extraction:** Deploy MediaPipe Face Mesh with refined iris/eye contours (478 3D landmarks) on standard CPU hardware using the TensorFlow Lite XNNPACK delegate.
- **Scale-Invariant Ocular Analysis:** Compute the 6-point Eye Aspect Ratio (EAR) for both eyes to measure eyelid openness reliably regardless of driver-to-camera distance.
- **Debounced Blink vs. Micro-Sleep Classification:** Implement temporal finite-state machines that count natural blinks (2–12 closed frames) separately from warning states ($\ge 10$ frames) and critical micro-sleep events ($\ge 20$ frames).
- **Yawning & Head Kinematics Monitoring:** Measure the 8-point Mouth Aspect Ratio (MAR > 0.55 for $\ge 15$ frames) to distinguish yawning from speech, and estimate 3D head Pitch, Yaw, and Roll via `cv2.solvePnP` to detect nodding (Pitch < $-15^\circ$) and distraction ($|\text{Yaw}| > 28^\circ$).
- **Multi-Factor Fatigue Scoring & Multimodal Alerts:** Combine ocular closure, yawning frequency, and head pose into a 0–100% fatigue index, triggering an asynchronous non-blocking Pygame 880 Hz audio siren and flashing HUD banners.
- **Telemetry Persistence & Web Analytics:** Log session summaries automatically to CSV (`data/history.csv`) and provide an interactive Streamlit web dashboard with real-time sensitivity sliders and historical trend visualizations.

## 1.4 Learning from the Project
Completing this project under the B.Tech Robotics & Artificial Intelligence curriculum provided hands-on engineering experience across multiple domains:
- **Computer Vision & Camera Pipelines:** Mastered real-time frame acquisition, BGR-to-RGB color conversion, memory writeable-flag optimization, and custom Heads-Up Display (HUD) alpha-blending overlays in OpenCV.
- **Geometric AI & Landmark Processing:** Applied deep neural landmark inference (MediaPipe Face Mesh) in tandem with deterministic Euclidean distance ratios (EAR, MAR) and 3D-to-2D perspective projection (`solvePnP` with Rodrigues rotation decomposition).
- **Temporal State-Machine Design:** Designed hysteresis and debounce mechanisms to eliminate single-frame sensor jitter and prevent repeated alert inflation during continuous micro-sleep episodes.
- **Concurrent Audio Execution:** Integrated Pygame's SDL-based mixer to stream emergency alarms asynchronously on a background audio thread without blocking or dropping video frames.
- **Full-Stack Python Software Engineering:** Structured a 12-file modular codebase with clean functional boundaries, persistent Pandas CSV storage, and a reactive Streamlit analytics interface.

---

\newpage

# CHAPTER 2: LITERATURE REVIEW / RELATED WORK

## 2.1 Related Studies and Existing Systems
Research on automated operator fatigue detection spans biomedical engineering, automotive ergonomics, and computer vision. Existing methodologies can be categorized into three principal paradigms:

### 1. Physiological Signal-Based Systems
Biomedical studies by Lal and Craig (2001) established that transitions from alertness to drowsiness produce measurable shifts in Electroencephalogram (EEG) spectral power, notably increases in low-frequency theta and delta activity alongside decreases in beta waves. Complementary studies employ Electrocardiography (ECG) to track Heart Rate Variability (HRV) and Electrooculography (EOG) to record corneo-retinal potentials associated with slow eye movements. Although clinically sensitive to early drowsiness onset, these techniques require physical electrodes on the driver's scalp, face, or chest, making them intrusive, sensitive to road vibration artifacts, and unsuitable for everyday consumer adoption.

### 2. Vehicle Dynamics and Behavioral Telemetry Systems
Commercial automotive platforms—such as Mercedes-Benz Attention Assist and Volvo Driver Alert Control—infer fatigue from chassis telemetry, including steering wheel angle reversal rate, lane-keeping variance, and pedal modulation patterns. Because these systems rely entirely on existing vehicle bus sensors, they are completely non-intrusive. However, vehicular dynamics are lagging indicators: on straight highways, a drowsy driver can experience micro-sleep for several seconds before lateral lane drift occurs, and crosswinds or rough pavement can trigger false alarms.

### 3. Computer Vision and Deep Learning Systems
Camera-based monitoring offers direct, non-contact observation of the driver's face. Classical computer vision pipelines pioneered by Viola and Jones (2001) utilized Haar-like feature cascades for face and eye localization, which struggled significantly under head rotation, uneven lighting, and eyeglasses. Soukupová and Čech (2016) introduced the Eye Aspect Ratio (EAR), demonstrating that a simple normalized ratio of vertical-to-horizontal eyelid landmark distances reliably captures blinks while remaining invariant to head-to-camera distance. Subsequent datasets such as YawDD (Abtahi et al., 2014) and NTHU-DDD (Weng et al., 2016) catalyzed end-to-end 3D-CNN and CNN-LSTM classifiers; however, heavy spatiotemporal networks demand GPU acceleration and behave as opaque black boxes.

With the advent of lightweight real-time perception frameworks such as Google MediaPipe (Lugaresi et al., 2019), dense 3D facial landmark regression can now execute at high frame rates on standard CPUs. The present project bridges modern deep landmark inference with interpretable geometric metrics (EAR, MAR) and 3D head kinematics (`solvePnP`), combining high responsiveness with zero specialized hardware cost.

### Table 2.1: Comparative Evaluation of Existing and Proposed Fatigue Detection Methodologies
| Evaluation Criterion | Physiological (EEG / ECG) | Vehicle Telemetry (Steering / Lane) | End-to-End 3D-CNN | Proposed MediaPipe + Geometric System |
| :--- | :--- | :--- | :--- | :--- |
| **Intrusiveness** | High (body-worn electrodes) | None (chassis sensors) | None (camera-based) | **None (standard webcam)** |
| **Hardware Cost** | High (biomedical hardware) | High (OEM bus integration) | High (dedicated GPU) | **Very Low (standard CPU)** |
| **Detection Timing** | Early (bio-electric shift) | Late (post-drift reaction) | Real-time on GPU | **Real-time on CPU (>30 FPS budget)** |
| **False-Alarm Control** | Moderate (motion artifacts) | Low (road/wind noise) | Moderate | **High (temporal state machines)** |
| **Interpretability** | High (clinical bands) | Low (indirect proxy) | Low (black-box weights) | **High (explicit EAR, MAR, Pitch/Yaw)** |

---

\newpage

# CHAPTER 3: METHODOLOGY

## 3.1 System / Model Architecture
The system is architected as a modular, real-time feed-forward computer vision and behavioral inference pipeline. Each incoming frame from the webcam undergoes mirror flipping and BGR-to-RGB color conversion before being passed to MediaPipe Face Mesh, which regresses 478 normalized 3D facial landmarks. When a driver's face is detected, three parallel feature-extraction pipelines compute ocular closure (EAR), oral expansion (MAR), and 3D head orientation (Pitch, Yaw, Roll). These features feed into temporal state machines and a Multi-Factor Fatigue Score module that drives visual HUD alerts, non-blocking Pygame audio alarms, CSV telemetry logging, and the Streamlit web interface.

![Figure 3.1: High-Level System Architecture](assets/report_figures/fig3_1_architecture.png)
*Figure 3.1: High-Level System Architecture of AI-Based Driver Drowsiness Detection.*

## 3.2 Dataset / Data Collection
Unlike black-box image classifiers that require retraining across thousands of labeled bitmaps, the proposed architecture leverages Google MediaPipe's pre-trained 3D Face Mesh model paired with deterministic geometric ratios (EAR, MAR) and anthropometric 3D-2D perspective projection. Validation and threshold calibration incorporate two pillars:
- **Literature Reference Benchmarks:** Standard thresholds for eye closure (EAR < 0.22) and yawning (MAR > 0.55) are grounded in established facial landmark benchmarks including the NTHU Drowsiness Dataset and YawDD (Yawning Detection Dataset) baselines.
- **Live In-Cabin Session Telemetry:** Real-time webcam test sessions were executed and automatically recorded via `modules/data_logger.py` into `data/history.csv`, capturing session duration, blink counts, yawn counts, critical drowsiness alerts, peak fatigue scores, and overall safety status across five distinct test runs conducted in November 2026.

## 3.3 Tools and Technologies Used
All software dependencies are pinned in `requirements.txt` and verified using `verify_setup.py` on Python 3.11.0 (64-bit Windows) to ensure deterministic, conflict-free execution.

### Table 3.1: Software Stack and Environment Specifications (Verified Setup)
| Component | Library / Version | Role in System |
| :--- | :--- | :--- |
| **Runtime Environment** | Python 3.11.0 | Core execution runtime with verified binary wheel compatibility |
| **Computer Vision Engine** | `opencv-python` 4.11.0.86 | DirectShow webcam capture, `solvePnP` kinematics, HUD overlay |
| **Facial Landmark AI** | `mediapipe` 0.10.14 | 478-point 3D Face Mesh inference via TFLite XNNPACK CPU delegate |
| **Numerical Algebra** | `numpy` 1.26.4 | Vectorized Euclidean norms, 3D model matrices, intrinsic calibration |
| **Serialization Binding** | `protobuf` 4.25.9 | Binary message serialization required by MediaPipe 0.10.14 |
| **Audio Alert Engine** | `pygame` 2.6.1 (SDL 2.28.4) | Asynchronous background mixer playing 880 Hz WAV alarm loop |
| **Telemetry & Persistence** | `pandas` 2.3.3 | Structured DataFrame construction and CSV append logging |
| **Web Analytics Portal** | `streamlit` 1.35.0 | Interactive browser GUI, threshold sliders, and trip history charts |

## 3.4 Algorithms and Techniques Implemented

### 3.4.1 Eye Aspect Ratio (EAR) Algorithm
Following Soukupová and Čech (2016), six boundary landmarks are extracted around each eye contour. Vertical distances across the upper and lower eyelids are normalized against twice the horizontal eye corner width:

```text
EAR     = ( ||P2 - P6|| + ||P3 - P5|| ) / ( 2 * ||P1 - P4|| )
EAR_avg = ( EAR_Left + EAR_Right ) / 2
```

Because both numerator and denominator scale proportionally with driver-to-camera distance, EAR is inherently scale-invariant. In `modules/eye_detection.py`, an average EAR below `EAR_THRESHOLD = 0.22` classifies the eyes as CLOSED. Averaging left and right EAR prevents false alarms caused by unilateral winking or partial side-glance occlusion.

### 3.4.2 Mouth Aspect Ratio (MAR) Algorithm
To identify yawning as an early indicator of driver fatigue, eight lip contour landmarks are isolated in `modules/yawn_detection.py`—two horizontal mouth corners (`61, 291`) and three vertical upper/lower lip pairs (`39–181`, `0–17`, `269–405`):

```text
MAR = ( ||P39 - P181|| + ||P0 - P17|| + ||P269 - P405|| ) / ( 2 * ||P61 - P291|| )
```

When MAR exceeds `MAR_THRESHOLD = 0.55` for at least `YAWN_CONSECUTIVE_FRAMES = 15` consecutive frames, the `YawnDetector` state machine registers an authentic yawn and increments `total_yawns` once per episode, effectively filtering out transient lip openings during speech.

![Figure 3.2: EAR and MAR Geometric Landmark Topologies](assets/report_figures/fig3_2_ear_mar_geometry.png)
*Figure 3.2: Geometric Landmark Topologies for Ocular (EAR) and Oral (MAR) Analysis.*

### 3.4.3 Head Pose Estimation via Perspective-n-Point (`solvePnP`)
Head nodding and visual distraction away from the road are tracked in `modules/head_pose.py` by aligning a 6-point canonical 3D anthropometric facial model (Nose Tip, Chin, Left/Right Eye Outer Corners, Left/Right Mouth Corners) to their detected 2D pixel coordinates using OpenCV's iterative Levenberg-Marquardt solver (`cv2.solvePnP` with `SOLVEPNP_ITERATIVE`). An approximated pinhole camera intrinsic matrix `K` uses focal length `f = frame_width` and principal point `(frame_width/2, frame_height/2)` with zero distortion coefficients.

The resulting rotation vector is converted to a 3x3 rotation matrix via `cv2.Rodrigues` and decomposed with `cv2.decomposeProjectionMatrix` into Euler angles: Pitch, Yaw, and Roll. Head posture is classified as `NODDING DOWN (DROWSY)` when Pitch < $-15.0^\circ$, `HEAD TILTED UP` when Pitch > $18.0^\circ$, `LOOKING AWAY (DISTRACTED)` when $|\text{Yaw}| > 28.0^\circ$, and `FORWARD (FOCUSED)` otherwise.

![Figure 3.3: Head Pose Estimation and Classification Regions](assets/report_figures/fig3_3_head_pose.png)
*Figure 3.3: Head Pose Estimation via Perspective-n-Point (`solvePnP`) and Classification Regions.*

### 3.4.4 Multi-Factor Fatigue Score Formulation
In `modules/fatigue_score.py`, `FatigueCalculator` fuses ocular, oral, and kinematic signals into a bounded 0% to 100% fatigue index:

```text
Fatigue Score = min( 100.0,  S_eye + S_yawn + S_head )
S_eye  = 50.0 if is_drowsy else min(40.0, (closed_frames / 20.0) * 40.0)
S_yawn = min(30.0, total_yawns * 10.0)
S_head = 20.0 (Nodding) / 10.0 (Distracted) / 0.0 (Focused)
```

The resulting score is categorized into three operational bands: 0% to 35% as **NORMAL** (Green), 36% to 69% as **WARNING** (Yellow), and 70% to 100% as **CRITICAL** (Red).

### Table 3.2: MediaPipe Face Mesh Landmark Index Mapping
| Anatomical Feature | MediaPipe Landmark Indices | Pipeline Usage |
| :--- | :--- | :--- |
| **Right Eye (6-Point)** | `[33, 160, 158, 133, 153, 144]` | EAR computation & contour annotation |
| **Left Eye (6-Point)** | `[362, 385, 387, 263, 373, 380]` | EAR computation & contour annotation |
| **Mouth Contour (8-Point)** | `[61, 39, 0, 269, 291, 405, 17, 181]` | MAR computation & yawn tracking |
| **Canonical 3D Pose (6-Point)** | `[1, 152, 33, 263, 61, 291]` | `solvePnP` Pitch, Yaw, Roll head pose estimation |

---

\newpage

# CHAPTER 4: IMPLEMENTATION

## 4.1 System Design
The software architecture follows strict modular separation of concerns. Every functional capability—video acquisition, landmark extraction, ocular/oral geometry, state tracking, head kinematics, fatigue scoring, audio alerting, CSV persistence, and web visualization—is encapsulated in an independent Python module under `modules/` or `dashboard/`. Both the standalone desktop runner (`main.py`) and the interactive web portal (`dashboard/interface.py`) import and orchestrate the exact same core detection modules, guaranteeing identical algorithmic behavior across deployment modes.

## 4.2 Module Description

### Table 4.1: Modular Software Architecture and File Inventory
| File Path | Primary Classes / Functions | Core Responsibility |
| :--- | :--- | :--- |
| `modules/camera.py` | `start_camera`, `get_frame`, `release_camera` | DirectShow capture (`CAP_DSHOW`), mirror flip, safe hardware release |
| `modules/face_detection.py` | `create_face_detector`, `detect_face_landmarks` | MediaPipe 478-landmark FaceMesh initialization & contour drawing |
| `modules/eye_detection.py` | `extract_eye_landmarks`, `calculate_ear`, `get_eyes_ear` | Normalized-to-pixel mapping & scale-invariant EAR computation |
| `modules/blink_detection.py` | `BlinkDetector` | Finite state machine logging natural blinks (2–12 closed frames) |
| `modules/drowsiness.py` | `DrowsinessDetector`, `draw_drowsiness_alerts` | WARNING ($\ge 10\text{f}$) & CRITICAL ($\ge 20\text{f}$) classifier with alert debounce |
| `modules/yawn_detection.py` | `calculate_mar`, `YawnDetector` | 8-point lip MAR ratio & sustained yawn detector (MAR>0.55, $\ge 15\text{f}$) |
| `modules/head_pose.py` | `estimate_head_pose` | 3D-2D `solvePnP` + Rodrigues Euler angle head nodding/distraction detector |
| `modules/fatigue_score.py` | `FatigueCalculator` | Weighted 0–100% multi-factor fatigue index & severity classification |
| `modules/alarm.py` | `AlarmManager` | Non-blocking Pygame mixer looping `assets/alarm.wav` (880 Hz tone) |
| `modules/data_logger.py` | `init_history_file`, `log_session_data`, `get_session_history` | Pandas DataFrame serialization & append logging to `data/history.csv` |
| `dashboard/interface.py` | Streamlit Application | Live webcam monitor, threshold sliders, trip history table & charts |
| `main.py` | `draw_hud`, `main` | Master desktop loop, OpenCV HUD overlay, cleanup & session summary |

Key implementation safeguards across the modules include: (1) marking `rgb_frame.flags.writeable = False` during MediaPipe inference to eliminate unnecessary buffer copies; (2) explicit division-by-zero guards in `calculate_ear` and `calculate_mar` when horizontal distance is zero; (3) debounce flags (`_alert_counted` in `DrowsinessDetector` and `_yawn_counted` in `YawnDetector`) ensuring each sustained event increments total counters exactly once; (4) automatic synthetic 880 Hz WAV synthesis inside `AlarmManager._generate_beep_file` if `assets/alarm.wav` is absent; and (5) a `try...finally` block in both `main.py` and `dashboard/interface.py` guaranteeing that alarms stop, camera handles release, and session logs persist even on unexpected interruption.

## 4.3 Flowcharts / Diagrams
Figure 4.1 illustrates the two-tier modular orchestration connecting `main.py` and `dashboard/interface.py` to the ten core modules and persistent data/audio assets. Figure 4.2 depicts the finite state machine differentiating natural human blinks (2–12 closed frames) from transient warnings (10–19 frames) and critical micro-sleep emergencies ($\ge 20$ frames).

![Figure 4.1: Modular Software Architecture and Runtime Orchestration](assets/report_figures/fig4_1_module_pipeline.png)
*Figure 4.1: Modular Software Architecture and Runtime Orchestration.*

![Figure 4.2: Finite State Machine for Blink Detection and Micro-Sleep Classification](assets/report_figures/fig4_2_state_machine.png)
*Figure 4.2: Finite State Machine for Blink Detection and Micro-Sleep Classification.*

## 4.4 Development Process (Frontend and Backend)
The system integrates two complementary user interfaces over a unified computer-vision backend:
- **Desktop OpenCV Heads-Up Display (`main.py`):** Renders a semi-transparent dark telemetry panel (alpha-blended via `cv2.addWeighted`) in the upper-right corner showing elapsed session time, blinks, yawns, alert count, real-time EAR/MAR values, head state, and color-coded Fatigue Score, alongside a top-left FPS indicator and full-frame red/yellow border warnings.
- **Streamlit Interactive Web Dashboard (`dashboard/interface.py`):** Provides a three-tab browser portal (`Live Monitor`, `Trip History & Analytics`, and `System Architecture`) with sidebar sliders for live tuning of EAR threshold (0.15–0.32), MAR threshold (0.40–0.80), drowsiness frame limit (10–40 frames), and audio alarm enable/disable.
- **Asynchronous Audio Backend (`modules/alarm.py`):** Initializes `pygame.mixer` at 44,100 Hz (16-bit stereo, 512-byte buffer) and executes `sound.play(loops=-1)` on a background SDL audio thread so siren playback introduces zero blocking delay to the OpenCV frame loop and stops immediately upon eye reopening or face loss.

---

\newpage

# CHAPTER 5: RESULTS AND DISCUSSION

## 5.1 Experimental Setup
The complete software pipeline was verified on Windows 11 (64-bit) using Python 3.11.0 with the pinned dependencies listed in Table 3.1. Environment integrity was validated with `verify_setup.py`, confirming OpenCV 4.11.0, MediaPipe 0.10.14 with TensorFlow Lite XNNPACK CPU delegate, NumPy 1.26.4, Pygame 2.6.1 (SDL 2.28.4), Pandas 2.3.3, Streamlit 1.35.0, and `assets/alarm.wav`. Live webcam monitoring sessions were executed using the integrated camera (`CAP_DSHOW`) and logged automatically to `data/history.csv`, complemented by deterministic CPU latency and state-machine verification benchmarks.

## 5.2 Evaluation Metrics
System behavior and computational efficiency were evaluated across three operational dimensions:
- **Inference Latency & Throughput:** Per-frame MediaPipe Face Mesh inference duration (ms) and maximum CPU frame throughput (FPS) at 640x480 resolution relative to a 30 FPS (33.3 ms/frame) real-time camera budget.
- **Temporal State-Machine Discrimination:** Correct separation of natural blinks (2–12 frames below EAR = 0.22) from prolonged micro-sleep alerts ($\ge 20$ frames) and speech from sustained yawning (MAR > 0.55 for $\ge 15$ frames).
- **Session-Level Behavioral Telemetry:** End-to-end logging fidelity of blinks, yawns, debounced alert episodes, and peak multi-factor fatigue scores across live testing sessions stored in `data/history.csv`.

## 5.3 Results Analysis
Table 5.1 presents the five live monitoring sessions recorded in `data/history.csv` between November 9 and November 16, 2026, and Figure 5.1 visualizes event counts, peak fatigue scores, and monitoring durations across these sessions. In every critical session, prolonged eye closure and yawning triggers pushed the Multi-Factor Fatigue Score above the 70% threshold (ranging from 75.0% to 90.0%), activating both visual banners and the Pygame alert siren while logging summary metrics accurately upon exit.

### Table 5.1: Empirical Driving Session Telemetry Recorded in `data/history.csv`
| Session Timestamp | Duration (s) | Blinks | Yawns | Alerts | Max Fatigue (%) | Final Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **2026-11-09 11:16:18** | 120.5 | 45 | 2 | 1 | 75.0% | `CRITICAL` |
| **2026-11-09 11:20:53** | 81.6 | 16 | 6 | 9 | 90.0% | `CRITICAL (DROWSY)` |
| **2026-11-12 12:06:48** | 29.6 | 6 | 3 | 4 | 80.0% | `CRITICAL (DROWSY)` |
| **2026-11-15 16:15:46** | 35.4 | 27 | 3 | 4 | 80.0% | `CRITICAL (DROWSY)` |
| **2026-11-16 16:37:23** | 23.5 | 5 | 1 | 4 | 80.0% | `CRITICAL (DROWSY)` |

![Figure 5.1: Recorded Driving Session Telemetry](assets/report_figures/fig5_1_session_telemetry.png)
*Figure 5.1: Recorded Driving Session Telemetry (`data/history.csv`, Nov 2026).*

To evaluate real-time feasibility and deterministic state transitions independently of camera hardware variability, a 50-frame CPU benchmark and synthetic sequence verification were executed on the production modules. As summarized in Table 5.2 and illustrated in Figure 5.2, MediaPipe Face Mesh with the TFLite XNNPACK CPU delegate averaged **4.39 ms per 640x480 frame** (**228.0 FPS ceiling**), consuming only ~13.2% of a 33.3 ms (30 FPS) frame budget. Furthermore, deterministic sequence testing confirmed zero false alarms during a 5-frame blink (EAR = 0.16), immediate critical alert activation during a 22-frame micro-sleep (EAR = 0.15), single-event yawn counting over a 16-frame yawn (MAR = 0.68), and an **80.0% CRITICAL** fatigue score when micro-sleep, yawning, and downward head nodding co-occur.

![Figure 5.2: Multi-Factor Fatigue Weighting and Temporal Debounce Response](assets/report_figures/fig5_2_fatigue_model.png)
*Figure 5.2: Multi-Factor Fatigue Weighting and Temporal Debounce Response.*

### Table 5.2: Verified CPU Inference Throughput and State-Machine Validation Summary
| Verification Test / Metric | Measured Result | Engineering Significance |
| :--- | :--- | :--- |
| **MediaPipe FaceMesh CPU Latency (640x480)** | 4.39 ms / frame (50-run avg) | 228.0 FPS throughput ceiling on CPU XNNPACK delegate |
| **Natural Blink Sequence (5 frames @ EAR=0.16)** | Blinks = 1, Alerts = 0 | Filters normal blinks (2–12 frames) without false alarms |
| **Micro-Sleep Sequence (22 frames @ EAR=0.15)** | Blinks = 1, Alerts = 1 | Triggers CRITICAL state at $\ge 20$ frames with debounce |
| **Sustained Yawn Sequence (16 frames @ MAR=0.68)** | Yawns = 1 | Distinguishes sustained yawns ($\ge 15$ frames) from speech |
| **Multi-Factor Fatigue Score (Normal vs. Critical)** | 0.0% (NORMAL) vs. 80.0% (CRITICAL) | Combines Eye (50), Yawn (10), and Nodding (20) accurately |

---

\newpage

# CHAPTER 6: CONCLUSION AND FUTURE WORK

## 6.1 Conclusion
This capstone project successfully designed, implemented, and verified an autonomous, non-intrusive **AI-Based Driver Drowsiness Detection System** suitable for standard CPU-equipped hardware. By integrating Google MediaPipe's 478-landmark 3D Face Mesh with scale-invariant geometric metrics—Eye Aspect Ratio (EAR), Mouth Aspect Ratio (MAR), and Perspective-n-Point (`solvePnP`) head pose estimation—the system continuously evaluates driver alertness through a weighted 0–100% Multi-Factor Fatigue Score.

Temporal finite-state machines and debounce flags reliably separate natural blinks and speech from genuine micro-sleep and yawning episodes, while Pygame's asynchronous audio mixer delivers instantaneous 880 Hz emergency warnings without degrading video frame rates. Dual interfaces—an OpenCV HUD for real-time monitoring and a Streamlit web dashboard backed by Pandas CSV persistence—deliver a cohesive, practical driver-safety platform.

## 6.2 Limitations
During system design and testing, the following practical constraints were identified:
- **Visible-Spectrum Illumination Dependency:** Standard RGB webcams rely on ambient visible light; performance degrades in unlit night cabins without auxiliary near-infrared illumination.
- **Opaque or Mirrored Eyewear:** Dark sunglasses or heavy specular glare on lenses can obscure eyelid contours and prevent reliable EAR calculation, leaving only MAR and head pose operational.
- **Extreme Head Yaw ($> 60^\circ$):** Sharp lateral head turns during blind-spot checks can occlude one side of the face, temporarily interrupting landmark detection.
- **Pinhole Camera Approximation & Non-Medical Scope:** The `solvePnP` solver approximates focal length from frame width without intrinsic lens calibration, and the system serves purely as an assistive behavioral alert rather than a medical diagnostic device.

## 6.3 Future Scope
Several engineering extensions can transition this software prototype into an automotive-grade embedded safety module:
- **Near-Infrared (NIR) Night Vision Camera:** Pairing an 850 nm or 940 nm IR-pass camera and LED illuminator enables reliable 24-hour cabin monitoring in total darkness without distracting the driver.
- **Dedicated Edge Hardware Deployment:** Porting the Python/MediaPipe pipeline to embedded edge boards such as Raspberry Pi 5 or NVIDIA Jetson Orin Nano for standalone dashboard mounting.
- **Personalized Baseline Calibration:** Adding an automated 10-second startup calibration routine to adapt EAR and MAR thresholds dynamically to each driver's resting facial geometry.
- **OBD-II / CAN Bus & Cloud Fleet Telemetry:** Integrating vehicle speed and steering telemetry from the OBD-II port alongside cellular MQTT notifications to alert fleet dispatchers during prolonged critical fatigue events.

---

\newpage

# REFERENCES

1. T. Soukupová and J. Čech, “Real-Time Eye Blink Detection using Facial Landmarks,” in *Proceedings of the 21st Computer Vision Winter Workshop (CVWW)*, Rimske Toplice, Slovenia, Feb. 2016, pp. 1–8.
2. C. Lugaresi, J. Tang, H. Nash, C. McClanahan, E. Uboweja, M. Hays, F. Zhang, C.-L. Wang, G. Liang, H. Nguyen, and M. Grundmann, “MediaPipe: A Framework for Building Perception Pipelines,” *arXiv preprint arXiv:1906.08172*, 2019.
3. G. Bradski, “The OpenCV Library,” *Dr. Dobb's Journal of Software Tools*, vol. 25, no. 11, pp. 120–125, 2000.
4. P. Viola and M. Jones, “Rapid Object Detection using a Boosted Cascade of Simple Features,” in *Proceedings of the IEEE Computer Society Conference on Computer Vision and Pattern Recognition (CVPR)*, Kauai, HI, USA, 2001, pp. I-511–I-518.
5. S. K. L. Lal and A. Craig, “A critical review of the psychophysiology of driver fatigue,” *Biological Psychology*, vol. 55, no. 3, pp. 173–194, 2001.
6. F. Abtahi, M. Omidyeganeh, S. Shirmohammadi, and B. Hariri, “YawDD: A Yawning Detection Dataset,” in *Proceedings of the 5th ACM Multimedia Systems Conference (MMSys)*, Singapore, 2014, pp. 24–28.
7. C.-H. Weng, Y.-H. Lai, and S.-H. Lai, “Driver Drowsiness Detection via a Hierarchical Temporal Deep Framework,” in *Asian Conference on Computer Vision (ACCV)*, Taipei, Taiwan, 2016, pp. 117–133.
8. World Health Organization (WHO), *Global Status Report on Road Safety 2023*, Geneva, Switzerland: World Health Organization, 2023.
9. W. McKinney, “Data Structures for Statistical Computing in Python,” in *Proceedings of the 9th Python in Science Conference (SciPy)*, Austin, TX, USA, 2010, pp. 51–56.
10. OpenCV Development Team, “Camera Calibration and 3D Reconstruction (`solvePnP`),” *OpenCV 4.x Documentation*, 2024.
