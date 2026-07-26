from fec.hamming import encode_bytes
from fec.hamming import decode_bytes

message = b"HELLO"

print("Original :", message)

encoded = bytearray(
    encode_bytes(message)
)

print("Encoded Length :", len(encoded))

# Introduce a one-bit error
encoded[3] ^= 1 << 2

decoded, corrected = decode_bytes(
    bytes(encoded)
)

print("Decoded :", decoded)

print("Corrections :", corrected)