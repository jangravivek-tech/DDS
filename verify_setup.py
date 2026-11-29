# verify_setup.py
# Stage 1 Verification Script for Driver Drowsiness Detection System

import sys

print("==================================================")
print(" STAGE 1: SYSTEM AND LIBRARIES VERIFICATION CHECK ")
print("==================================================")

# 1. Check Python Version
print(f"[+] Python Version: {sys.version.split()[0]}")
if sys.version_info < (3, 9) or sys.version_info >= (3, 12):
    print("    [WARNING] Recommended Python version for MediaPipe stability is 3.10 or 3.11.")
else:
    print("    [OK] Python version is ideal!")

# 2. Check OpenCV
try:
    import cv2
    print(f"[+] OpenCV (cv2) Version: {cv2.__version__} -> [OK]")
except ImportError as e:
    print(f"[-] OpenCV failed: {e}")

# 3. Check MediaPipe
try:
    import mediapipe as mp
    print(f"[+] MediaPipe Version: {mp.__version__}")
    if hasattr(mp, "solutions") and hasattr(mp.solutions, "face_mesh"):
        # Test FaceMesh model loading
        mesh = mp.solutions.face_mesh.FaceMesh(
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        print("    [OK] MediaPipe Face Mesh model loaded successfully!")
    else:
        print("    [ERROR] MediaPipe solutions module is missing.")
except Exception as e:
    print(f"[-] MediaPipe check failed: {e}")

# 4. Check NumPy
try:
    import numpy as np
    print(f"[+] NumPy Version: {np.__version__} -> [OK]")
except ImportError as e:
    print(f"[-] NumPy failed: {e}")

# 5. Check Pygame
try:
    import pygame
    pygame.mixer.init()
    print(f"[+] Pygame Version: {pygame.__version__} (Audio mixer ready) -> [OK]")
except Exception as e:
    print(f"[-] Pygame failed: {e}")

# 6. Check Pandas
try:
    import pandas as pd
    print(f"[+] Pandas Version: {pd.__version__} -> [OK]")
except ImportError as e:
    print(f"[-] Pandas failed: {e}")

# 7. Check Streamlit
try:
    import streamlit as st
    print(f"[+] Streamlit Version: {st.__version__} -> [OK]")
except ImportError as e:
    print(f"[-] Streamlit failed: {e}")

# 8. Check Assets
import os
if os.path.exists("assets/alarm.wav"):
    print("[+] Alarm sound file: assets/alarm.wav found -> [OK]")
else:
    print("[-] Alarm sound file: assets/alarm.wav NOT found.")

print("==================================================")
print(" ALL CHECKS COMPLETED! READY FOR STAGE 2. ")
print("==================================================")
