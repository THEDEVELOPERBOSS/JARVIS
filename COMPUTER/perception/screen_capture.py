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
        
        # subprocess call for taking screenshot on linux using grim
        result = subprocess.run(
            ["grim", "-o", selected_monitor["output"], "-"],
            capture_output=True, # raises an exception when the command fails
            check=True # Also checks to see if the screenshot was taken?
        )
        if not result.stdout: # decodes after bytes are received 
            raise ValueError("Screenshot command returned no image data")
        # Task 2 attempt
        # lines 17-21 seem like they run grim 

        
        
        image_data = np.frombuffer(result.stdout, dtype=np.uint8) # assigns 8-bit integer result to image_data
        frame = cv2.imdecode(image_data, cv2.IMREAD_COLOR) # takes image_data and makes it into a normal image array
        # Check that decoding succeded 
        if frame is None: # check to see if the image actually has anything 
            raise ValueError("Failed to decode image: result.stdout may be empty or not a valid image format (PNG/JPEG).")
        print("Frame Type: ", type(frame)) # shows if the frame is a numpy array 
        print("Frame Shape: ", frame.shape)
        print("Frame dtype: ", frame.dtype) # type of individual values stored in the arrray 
        print("Available monitors:", sct.monitors)
        print("Selected monitor:", selected_monitor)
        

        print("Raw screenshot:", frame.shape, frame.min(), frame.max(), frame.mean())

        

        return frame

