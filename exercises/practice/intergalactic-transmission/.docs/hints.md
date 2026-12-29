# Hints

## General

- A [`bytes` object][bytes] contains **_integers_**, not single-character strings.
  The methods [`bytes.fromhex()`][bytes-fromhex] and [`bytes.hex()`][bytes-hex] can help you construct and inspect byte sequences while experimenting.
- Python's [bitwise operations][bitwise-operations] can help you work with individual bits in each integer.
  You can also work with binary representations; the exercise does not require one particular approach.
- Leading zero bits still belong to the message.
  Each original byte contributes eight data bits, even when its numeric value is zero.
- Seven-bit payload boundaries do not always coincide with the original eight-bit byte boundaries.
  Consider the six-, seven-, and eight-byte examples when checking how your code handles leftover bits and padding.
- Check the parity of every received byte, including the final byte containing padding.
  Decoding should recover complete eight-bit bytes and discard the remaining padding bits.

[bitwise-operations]: https://docs.python.org/3/library/stdtypes.html#bitwise-operations-on-integer-types
[bytes]: https://docs.python.org/3/library/stdtypes.html#bytes
[bytes-fromhex]: https://docs.python.org/3/library/stdtypes.html#bytes.fromhex
[bytes-hex]: https://docs.python.org/3/library/stdtypes.html#bytes.hex
