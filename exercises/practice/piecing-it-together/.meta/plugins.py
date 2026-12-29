def python_fields(data):
    """Use Python field names in the puzzle dictionaries."""
    return {
        "aspect_ratio" if name == "aspectRatio" else name: value
        for name, value in data.items()
    }
