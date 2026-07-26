def encode_nibble(nibble):
    """
    Encodes a 4-bit nibble using
    Hamming (7,4).

    Input:
        0-15

    Output:
        7-bit integer
    """

    if not (0 <= nibble <= 15):
        raise ValueError(
            "Nibble must be between 0 and 15."
        )

    # -------------------------
    # Extract data bits
    # -------------------------

    d1 = (nibble >> 3) & 1
    d2 = (nibble >> 2) & 1
    d3 = (nibble >> 1) & 1
    d4 = nibble & 1

    # -------------------------
    # Calculate parity bits
    # -------------------------

    p1 = d1 ^ d2 ^ d4

    p2 = d1 ^ d3 ^ d4

    p4 = d2 ^ d3 ^ d4

    # -------------------------
    # Assemble codeword
    # -------------------------

    codeword = (
        (p1 << 6) |
        (p2 << 5) |
        (d1 << 4) |
        (p4 << 3) |
        (d2 << 2) |
        (d3 << 1) |
        d4
    )

    return codeword
def decode_nibble(codeword):
    """
    Decodes a Hamming (7,4) codeword.

    Corrects one-bit errors.

    Returns
    -------
    tuple

    (decoded_nibble, corrected)
    """

    if not (0 <= codeword <= 127):
        raise ValueError(
            "Codeword must be between 0 and 127."
        )

    # -------------------------
    # Extract bits
    # -------------------------

    b1 = (codeword >> 6) & 1
    b2 = (codeword >> 5) & 1
    b3 = (codeword >> 4) & 1
    b4 = (codeword >> 3) & 1
    b5 = (codeword >> 2) & 1
    b6 = (codeword >> 1) & 1
    b7 = codeword & 1

    # -------------------------
    # Syndrome
    # -------------------------

    s1 = b1 ^ b3 ^ b5 ^ b7
    s2 = b2 ^ b3 ^ b6 ^ b7
    s4 = b4 ^ b5 ^ b6 ^ b7

    syndrome = (
        (s4 << 2) |
        (s2 << 1) |
        s1
    )

    corrected = False

    # -------------------------
    # Correct error
    # -------------------------

    if syndrome != 0:

        corrected = True

        bit_to_flip = 7 - syndrome

        codeword ^= (1 << bit_to_flip)

        # Re-extract corrected bits

        b1 = (codeword >> 6) & 1
        b2 = (codeword >> 5) & 1
        b3 = (codeword >> 4) & 1
        b4 = (codeword >> 3) & 1
        b5 = (codeword >> 2) & 1
        b6 = (codeword >> 1) & 1
        b7 = codeword & 1

    # -------------------------
    # Recover nibble
    # -------------------------

    nibble = (
        (b3 << 3) |
        (b5 << 2) |
        (b6 << 1) |
        b7
    )

    return nibble, corrected
def encode_bytes(data: bytes):
    """
    Encodes every byte using
    Hamming (7,4).

    Each input byte becomes
    two output bytes.

    Returns
    -------
    bytes
    """

    encoded = bytearray()

    for byte in data:

        upper = (byte >> 4) & 0x0F
        lower = byte & 0x0F

        encoded.append(
            encode_nibble(upper)
        )

        encoded.append(
            encode_nibble(lower)
        )

    return bytes(encoded)


def decode_bytes(data: bytes):
    """
    Decodes a Hamming encoded byte stream.

    Every two encoded bytes become
    one decoded byte.

    Returns
    -------
    tuple

    (decoded_bytes,
     corrected_errors)
    """

    if len(data) % 2 != 0:

        raise ValueError(
            "Encoded stream length must be even."
        )

    decoded = bytearray()

    corrected_errors = 0

    for i in range(0, len(data), 2):

        upper, corrected1 = decode_nibble(
            data[i]
        )

        lower, corrected2 = decode_nibble(
            data[i + 1]
        )

        if corrected1:
            corrected_errors += 1

        if corrected2:
            corrected_errors += 1

        decoded.append(
            (upper << 4) | lower
        )

    return bytes(decoded), corrected_errors