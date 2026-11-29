# modules/head_pose.py
# Member 3 Responsibility: Head Pose Estimation & Nodding Detection using solvePnP

import cv2
import numpy as np

# 6 3D reference model points for a generic human face
MODEL_POINTS_3D = np.array([
    (0.0, 0.0, 0.0),          # Nose tip (Point 1)
    (0.0, -330.0, -65.0),     # Chin (Point 152)
    (-225.0, 170.0, -135.0),  # Left eye outer corner (Point 33)
    (225.0, 170.0, -135.0),   # Right eye outer corner (Point 263)
    (-150.0, -150.0, -125.0), # Left mouth corner (Point 61)
    (150.0, -150.0, -125.0)   # Right mouth corner (Point 291)
], dtype=np.float64)

# Corresponding MediaPipe landmark indices
LANDMARK_INDICES = [1, 152, 33, 263, 61, 291]


def estimate_head_pose(face_landmarks, frame_width, frame_height):
    """
    Estimates head Pitch, Yaw, and Roll angles using OpenCV solvePnP.
    Returns: (pitch, yaw, roll, head_state)
    - pitch: Nodding forward (negative) or backward (positive)
    - yaw  : Turning left (negative) or right (positive)
    - roll : Tilting head sideways
    """
    if face_landmarks is None:
        return 0.0, 0.0, 0.0, "UNKNOWN"

    landmarks_list = face_landmarks.landmark

    # 2D image coordinates from MediaPipe
    image_points_2d = []
    for idx in LANDMARK_INDICES:
        lm = landmarks_list[idx]
        x = int(lm.x * frame_width)
        y = int(lm.y * frame_height)
        image_points_2d.append([x, y])

    image_points_2d = np.array(image_points_2d, dtype=np.float64)

    # Approximate camera intrinsic matrix (focal length & center)
    focal_length = frame_width
    center = (frame_width / 2.0, frame_height / 2.0)
    camera_matrix = np.array([
        [focal_length, 0, center[0]],
        [0, focal_length, center[1]],
        [0, 0, 1]
    ], dtype=np.float64)

    dist_coeffs = np.zeros((4, 1))  # Assuming no lens distortion

    # Solve Perspective-n-Point
    success, rotation_vector, translation_vector = cv2.solvePnP(
        MODEL_POINTS_3D,
        image_points_2d,
        camera_matrix,
        dist_coeffs,
        flags=cv2.SOLVEPNP_ITERATIVE
    )

    if not success:
        return 0.0, 0.0, 0.0, "UNKNOWN"

    # Convert rotation vector to 3x3 rotation matrix
    rotation_matrix, _ = cv2.Rodrigues(rotation_vector)

    # Decompose rotation matrix into Euler angles (Pitch, Yaw, Roll)
    proj_matrix = np.hstack((rotation_matrix, translation_vector))
    _, _, _, _, _, _, euler_angles = cv2.decomposeProjectionMatrix(proj_matrix)

    pitch = float(euler_angles[0, 0])
    yaw = float(euler_angles[1, 0])
    roll = float(euler_angles[2, 0])

    # Classify Head Position
    if pitch < -15.0:
        head_state = "NODDING DOWN (DROWSY)"
    elif pitch > 18.0:
        head_state = "HEAD TILTED UP"
    elif abs(yaw) > 28.0:
        head_state = "LOOKING AWAY (DISTRACTED)"
    else:
        head_state = "FORWARD (FOCUSED)"

    return pitch, yaw, roll, head_state
