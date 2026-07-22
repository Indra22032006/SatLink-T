import zlib

from transmitter.packet import Packet


def validate_packets(packets: list[Packet]):

    if not packets:
        print("No packets received.")
        return False

    expected = packets[0].total_packets
    received = len(packets)

    print("\n========== RECEIVER ==========")
    print(f"Expected Packets : {expected}")
    print(f"Received Packets : {received}")

    if expected != received:

        ids = {p.packet_id for p in packets}

        missing = [
            i
            for i in range(expected)
            if i not in ids
        ]

        print("\nTransmission Incomplete")
        print(f"Missing Packets : {missing}")

        return False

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

        return False

    print("All packets passed CRC.")

    return True