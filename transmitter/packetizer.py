import math
import zlib

from transmitter.packet import Packet


def packetize(file_path: str, packet_size: int):
    """
    Reads a file and splits it into fixed-size packets.

    Args:
        file_path (str): Path to the input file.
        packet_size (int): Size of each packet payload in bytes.

    Returns:
        list[Packet]: List of Packet objects.
    """

    # Read the entire file as raw bytes
    with open(file_path, "rb") as file:
        data = file.read()

    packets = []

    # Calculate the total number of packets
    total_packets = math.ceil(len(data) / packet_size)

    # Split the file into packets
    for packet_id, start in enumerate(range(0, len(data), packet_size)):

        # Extract the payload
        payload = data[start:start + packet_size]

        # Calculate payload length
        payload_length = len(payload)

        # Generate CRC32 checksum
        crc32 = zlib.crc32(payload)

        # Create packet
        packet = Packet(
            packet_id=packet_id,
            total_packets=total_packets,
            payload_length=payload_length,
            crc32=crc32,
            payload=payload
        )

        packets.append(packet)

    return packets