import numpy as np 
from ..perception.image_analyzer import analyze_image

def test_analyze_image():
    # Create 3 BGR pixel with 8-bit color values.
    array_b = np.array([200, 50, 20], dtype=np.uint8)
    array_r = np.array([20, 50, 200], dtype=np.uint8)
    array_g = np.array([20, 200, 50], dtype=np.uint8)
    
    # create a tuple inlcuding each array
    array_tuple = [(array_b, ["Blue"]), (array_r, ["Red"]), (array_g, ["Green"])]
    
    for color, value in array_tuple:
        
        # Repeat the pixel to create a 100x100 image.
        image = np.tile(color, (100, 100, 1))

        # Analyze the generated image.
        analysis = analyze_image(image) 

        # assert that dominant color is equal to Blue
        assert analysis["dominant_color"] == value, f"{value} did not return accepted value"    