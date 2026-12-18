import numpy as np 

REQUIRED_IMAGE_ANALYSIS_KEYS = {
    "size",
    "data_type",
    "color",
    "brightness",
    "lighting",
    "blue_channel",
    "green_channel",
    "red_channel",
    "dominant_intensity",
    "dominant_color"
}

def validate_image_analysis(analysis):
    if not isinstance(analysis, dict):
        raise TypeError("Image analyzer did not return a dictionary.")
    
    available_keys = set(analysis.keys()) # converts into a set and retrives dictionary's keys
    missing_keys = REQUIRED_IMAGE_ANALYSIS_KEYS - available_keys
    if missing_keys != set():
        raise TypeError(f"{missing_keys} is missing value in analyzer")
    if not isinstance(analysis["brightness"], (int, float)) or isinstance(analysis["brightness"], bool):
        raise TypeError("Brightness must be a number")
    allowed_brightness_values = ["Dark", "Normal", "Bright"]
    # validation for lighting
    if analysis["lighting"] not in allowed_brightness_values:
        raise ValueError(f"Lighting value not accepted. \n Current value is {analysis['lighting']}")
    # validation for dominant color
    allowed_colors = ["Red", "Blue", "Green"]
    if not isinstance(analysis["dominant_color"], list):
        raise TypeError("Dominant Color is in string form not list")
    elif analysis["dominant_color"] == []:
        raise ValueError("Dominant Color is an empty list")
    elif any(not isinstance(x, str) for x in analysis["dominant_color"]):
        raise TypeError(f"At least one item in dominant colors is not a string")
    elif any(color not in allowed_colors for color in analysis["dominant_color"]):
        raise ValueError(f"Dominant Color value not accepted. \n Current value is {analysis['dominant_color']}")
    dominant_channel = [analysis['blue_channel'], analysis['green_channel'], analysis['red_channel'], analysis['dominant_intensity']]
    for i in dominant_channel:
        if not isinstance(i, (int, float)) or isinstance(i, (bool)):
            raise TypeError(f"{i} is not a numeric value")
    # color validation 
    if analysis['color'] != 3 or isinstance(analysis['color'], (bool, float)):
        raise TypeError(f"Color value is {analysis['color']}. \n Only 3 is allowed")
    # size validation
    if not isinstance(analysis['size'], tuple):
        raise TypeError(f"{analysis['size']} is not in tuple form")
    len_size = len(analysis['size'])
    if len_size != 3:
        raise ValueError( f"{analysis['size']} must contain exactly 3 values. "
        f"Current length is {len_size}")
    for i in analysis['size']:
        if isinstance(i, bool):
            raise TypeError(f"{analysis['size']} is a boolean. Must be positve integer")      
        if not isinstance(i, int):
            raise TypeError(f"{analysis['size']} is not an integer. Must be a postiive integer")  
        if i <= 0:
            raise ValueError(f"{analysis['size']} is a negative number or equals 0. Must be positive integer")
        if np.uint8 != analysis['data_type']:
            raise TypeError(f"Data type {analysis['data_type']} is invalid. Expected np.uint8.")    
    return True
