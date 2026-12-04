import cv2
import numpy as np 
import mss 
import subprocess

def get_monitors():
    with mss.mss() as sct:
        _monitors = sct.monitors[1:]
        return _monitors

def capture_screen(monitor_index=0):
    with mss.mss() as sct:
        # select the monitor that you want to take a screenshot of
        selected_monitor = sct.monitors[monitor_index + 1]
        
        # subprocess call for taking screenshot on linux
        result = subprocess.run(
            ["grim", "-o", selected_monitor["output"], "-"],
            capture_output=True,
            check=True
        )
        
        image_data = np.frombuffer(result.stdout, dtype=np.uint8)
        frame = cv2.imdecode(image_data, cv2.IMREAD_COLOR)
        # Check that decoding succeded 
        if frame is None:
            raise ValueError("Failed to decode image: result.stdout may be empty or not a valid image format (PNG/JPEG).")
        print("Available monitors:", sct.monitors)
        print("Selected monitor:", selected_monitor)
        

        print("Raw screenshot:", frame.shape, frame.min(), frame.max(), frame.mean())

        

        return frame

