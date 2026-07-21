from dataclasses import dataclass

@dataclass
class Packet:
    packet_id: int
    payload: bytes