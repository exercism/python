def to_bytes(hex_values):
    """Convert canonical hexadecimal strings into Python byte values."""
    return bytes(int(value, 16) for value in hex_values)
