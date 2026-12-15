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
    if analysis["lighting"] not in allowed_brightness_values:
        raise ValueError(f"Lighting value not accepted. \n Current value is {analysis['lighting']}")
    return True
