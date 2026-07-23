import zlib

from transmitter.packet import Packet


def validate_packets(packets: list[Packet]):
    """
    Validates packet reception and CRC integrity.

    Returns:
        tuple:
        (
            transmission_valid,
            packets_received,
            crc_failures
        )
    """

    if not packets:
        print("No packets received.")
        return False, 0, 0

    expected = packets[0].total_packets
    received = len(packets)

    print("\n========== RECEIVER ==========")
    print(f"Expected Packets : {expected}")
    print(f"Received Packets : {received}")

    # ---------------- Packet Validation ----------------

    if expected != received:

        ids = {packet.packet_id for packet in packets}

        missing = [
            i
            for i in range(expected)
            if i not in ids
        ]

        print("\nTransmission Incomplete")
        print(f"Missing Packets : {missing}")

        return False, received, 0

    # ---------------- CRC Validation ----------------

    crc_failures = 0

    for packet in packets:

        calculated_crc = zlib.crc32(packet.payload)

        if calculated_crc != packet.crc32:

            crc_failures += 1

            print(
                f"CRC FAILED : Packet {packet.packet_id}"
            )

    if crc_failures:

        print(f"\nCRC Failures : {crc_failures}")

        return False, received, crc_failures

    print("All packets passed CRC.")

    return True, received, 0