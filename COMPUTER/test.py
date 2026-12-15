try: 
    if isinstance(analysis["brightness"], int): 
        print("Validation successful.")

except TypeError as error:
    print(f"Validation failed: {error}")