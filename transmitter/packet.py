from dataclasses import dataclass


@dataclass
class Packet:
    packet_id: int
    total_packets: int
    payload_length: int
    crc32: int
    payload: bytes