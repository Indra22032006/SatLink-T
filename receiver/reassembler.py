from transmitter.packet import Packet


def reassemble(packets: list[Packet], output_path: str):
    """
    Reassembles packets into the original file.
    """

    # Ensure packets are in order
    packets = sorted(packets, key=lambda packet: packet.packet_id)

    with open(output_path, "wb") as file:
        for packet in packets:
            file.write(packet.payload)