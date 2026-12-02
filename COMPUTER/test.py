required_keys = {"size", "data_type", "color"}
available_keys = {"size", "data_type"}

if required_keys - available_keys != set():
    raise TypeError("Do not match")


