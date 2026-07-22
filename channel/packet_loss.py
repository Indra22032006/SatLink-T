import random

from transmitter.packet import Packet


def simulate_packet_loss(
    packets: list[Packet],
    loss_rate: float
) -> list[Packet]:
    """
    Randomly drops packets according to the packet loss rate.
    """

    received_packets = []

    for packet in packets:
        if random.random() >= loss_rate:
            received_packets.append(packet)
        else:
            print(f"Dropped Packet {packet.packet_id}")

    return received_packets