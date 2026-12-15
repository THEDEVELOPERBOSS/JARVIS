from ..perception.screen_capture import get_monitors, capture_screen
from ..perception.image_analyzer import analyze_image
from ..perception.validation import validate_image_analysis 

if __name__ == "__main__":
    # takes a screenshot
    frame = capture_screen() 
    print("Minimum pixel value:", frame.min())
    print("Maximum pixel value:", frame.max())
    print("Average pixel value:", frame.mean())
    analysis = analyze_image(frame)

    validate_image_analysis(analysis)
    print("Image analysis validated succesfully")
        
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

    print(get_monitors())
        
def test_get_monitors():
    monitors = get_monitors()
    assert isinstance(monitors, list)
    assert len(monitors) > 0 
    