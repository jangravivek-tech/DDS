# modules/camera.py
# Member 1 Responsibility: OpenCV Webcam Access and Frame Handling

import cv2

def start_camera(camera_index=0):
    """
    Initializes and opens the laptop webcam.
    On Windows, cv2.CAP_DSHOW helps start the webcam quickly.
    """
    # Open camera with DirectShow backend for faster startup on Windows
    cap = cv2.VideoCapture(camera_index, cv2.CAP_DSHOW)
    
    # Fallback to default if DirectShow fails
    if not cap.isOpened():
        cap = cv2.VideoCapture(camera_index)
        
    if not cap.isOpened():
        print(f"[-] Error: Could not open camera at index {camera_index}")
        return None
        
    print(f"[+] Camera {camera_index} initialized successfully!")
    return cap


def get_frame(cap):
    """
    Captures a single frame from the webcam.
    Flips the frame horizontally so it acts like a natural mirror.
    """
    if cap is None or not cap.isOpened():
        return False, None

    success, frame = cap.read()
    if not success:
        return False, None

    # Flip horizontally for natural mirror view
    frame = cv2.flip(frame, 1)
    return True, frame


def release_camera(cap):
    """
    Releases the camera hardware and closes all OpenCV windows.
    """
    if cap is not None:
        cap.release()
    cv2.destroyAllWindows()
    print("[+] Camera released and windows closed.")


# Standalone testing for Member 1 and the team
if __name__ == "__main__":
    print("--- Starting Webcam Test (Press 'q' on the video window to quit) ---")
    camera = start_camera(0)
    
    if camera is None:
        print("[-] Exiting: Webcam could not be started.")
        exit()

    while True:
        success, frame = get_frame(camera)
        
        if not success:
            print("[-] Error: Failed to grab frame from camera.")
            break

        # Display helper instructions on the video frame
        cv2.putText(
            frame, 
            "Webcam Test: Press 'q' to Quit", 
            (20, 40), 
            cv2.FONT_HERSHEY_SIMPLEX, 
            0.8, 
            (0, 255, 0), 
            2
        )

        # Show live video window
        cv2.imshow("Stage 2: Live Camera Feed", frame)

        # Wait 1ms for keyboard press 'q' to break loop
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("[+] 'q' pressed. Closing camera...")
            break

    # Clean up hardware resources
    release_camera(camera)
