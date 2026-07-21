from transmitter.packet import Packet


def packetize(file_path: str, packet_size: int):
    """
    Reads a file and splits it into fixed-size packets.
    """

    with open(file_path, "rb") as file:
        data = file.read()

    packets = []

    for packet_id, start in enumerate(range(0, len(data), packet_size)):
        payload = data[start:start + packet_size]
        packets.append(Packet(packet_id, payload))

    return packets