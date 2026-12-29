def transmit_sequence(message):
    """Pack each seven data bits with a rightmost even-parity bit."""
    bits = "".join(f"{byte:08b}" for byte in message)
    transmitted = bytearray()
    for start in range(0, len(bits), 7):
        payload = bits[start : start + 7].ljust(7, "0")
        parity = payload.count("1") % 2
        transmitted.append((int(payload, 2) << 1) | parity)
    return bytes(transmitted)


def decode_message(message):
    """Validate parity and recover complete eight-bit message bytes."""
    if any(byte.bit_count() % 2 for byte in message):
        raise ValueError("wrong parity")
    bits = "".join(f"{byte >> 1:07b}" for byte in message)
    return bytes(
        int(bits[start : start + 8], 2) for start in range(0, len(bits) - 7, 8)
    )
