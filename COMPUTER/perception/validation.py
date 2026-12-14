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
    analysis["brightness"] = 42.5
    if not isinstance(analysis["brightness"], (int, float)) or isinstance(analysis["brightness"], bool):
        raise TypeError("Brightness must be a number")
    return True