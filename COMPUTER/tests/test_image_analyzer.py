import numpy as np 
from ..perception.image_analyzer import analyze_image

def test_analyze_image():
    # Create a BGR pixel with 8-bit color values.
    array = np.array([200, 50, 20], dtype=np.uint8)

    # Repeat the pixel to create a 100x100 image.
    image = np.tile(array, (100, 100, 1))

    # Analyze the generated image.
    analysis = analyze_image(image) 

    # assert that dominant color is equal to Blue
    assert analysis["dominant_color"] == ["Blue"], "Blue did not return accepted value"    