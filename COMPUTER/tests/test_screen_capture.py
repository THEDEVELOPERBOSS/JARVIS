from ..perception.screen_capture import get_monitors, capture_screen
from ..perception.image_analyzer import analyze_image

if __name__ == "__main__":
    frame = capture_screen() # takes a screenshot 
    analysis = analyze_image(frame)
    
    # checks to make sure analysis is a dictionary as not to confuse JARVIS
    if not isinstance(analysis, dict):
        raise TypeError("Image analyzer did not return a dictionary.")
               
    print(f"""Size: {analysis["size"]}, 
        Data Type: {analysis["data_type"]}, 
        Color: {analysis["color"]}, 
        Brightness: {analysis["brightness"]}, 
        Lighting: {analysis["lighting"]}, 
        Blue Channel: {analysis["blue_channel"]}, 
        Green Channel: {analysis["green_channel"]},
        Red Channel: {analysis["red_channel"]}, 
        Dominant Intensity: {analysis["dominant_intensity"]},
        Dominant Color: {analysis["dominant_color"]}""")
    
def test_get_monitors():
    monitors = get_monitors()
    assert isinstance(monitors, list)
    assert len(monitors) > 0 