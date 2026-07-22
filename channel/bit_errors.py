import random

from transmitter.packet import Packet


def flip_random_bit(byte: int) -> int:
    """
    Flips one random bit in a byte.
    """
    bit = random.randint(0, 7)
    return byte ^ (1 << bit)


def simulate_bit_errors(
    packets: list[Packet],
    bit_error_rate: float
) -> list[Packet]:

    corrupted_packets = []

    for packet in packets:

        payload = bytearray(packet.payload)

        corrupted = False

        for i in range(len(payload)):

            if random.random() < bit_error_rate:

                payload[i] = flip_random_bit(payload[i])

                corrupted = True

        if corrupted:
            print(f"Bit Error Introduced : Packet {packet.packet_id}")

        corrupted_packets.append(

            Packet(
                packet_id=packet.packet_id,
                total_packets=packet.total_packets,
                payload_length=packet.payload_length,
                crc32=packet.crc32,
                payload=bytes(payload)
            )

        )

    return corrupted_packets