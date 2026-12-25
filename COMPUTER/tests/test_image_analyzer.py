import numpy as np 
from ..perception.image_analyzer import analyze_image
import pytest

# Create 3 BGR pixel with 8-bit color values
array_b = np.array([200, 50, 20], dtype=np.uint8)
array_r = np.array([20, 50, 200], dtype=np.uint8)
array_g = np.array([20, 200, 50], dtype=np.uint8)

# pytest parametrization
@pytest.mark.parametrize("array_type, array_color", [
    (array_b, ["Blue"]),
    (array_r, ["Red"]),
    (array_g, ["Green"])
    ],
    ids = ["array_blue", "array_red", "array_green"]                     
)

def test_analyze_image(array_type, array_color):    
    
    # Repeat the pixel to create a 100x100 image.
    image = np.tile(array_type, (100, 100, 1))

    # Analyze the generated image.
    analysis = analyze_image(image) 

    # assert that dominant color is equal to Blue
    assert analysis["dominant_color"] == array_color, f"{array_color} did not return accepted value"    