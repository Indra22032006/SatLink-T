import random

from transmitter.packet import Packet


def flip_random_bit(byte: int):

    bit = random.randint(0, 7)

    return byte ^ (1 << bit)


def simulate_burst_errors(
    packets,
    burst_probability,
    burst_length
):

    output = []

    for packet in packets:

        payload = bytearray(packet.payload)

        if (
            len(payload) > burst_length
            and
            random.random() < burst_probability
        ):

            start = random.randint(
                0,
                len(payload) - burst_length
            )

            print(
                f"Burst Error : "
                f"Packet {packet.packet_id}"
            )

            for i in range(
                start,
                start + burst_length
            ):

                payload[i] = flip_random_bit(
                    payload[i]
                )

        output.append(

            Packet(
                packet_id=packet.packet_id,
                total_packets=packet.total_packets,
                payload_length=packet.payload_length,
                crc32=packet.crc32,
                payload=bytes(payload)
            )

        )

    return output