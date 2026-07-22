from transmitter.packetizer import packetize
from config.config import PACKET_SIZE


def transmit(file_path: str):

    packets = packetize(file_path, PACKET_SIZE)

    print("\n========== TRANSMITTER ==========")
    print(f"Input File      : {file_path}")
    print(f"Packets Created : {len(packets)}")

    print("\nFirst Three CRC Values")

    for packet in packets[:3]:
        print(
            f"Packet {packet.packet_id:03d} : "
            f"{packet.crc32}"
        )

    print("=================================\n")

    return packets