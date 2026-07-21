from transmitter.packetizer import packetize
from receiver.reassembler import reassemble
from config.config import PACKET_SIZE

import hashlib


def sha256(file_path: str):
    """Returns SHA-256 hash of a file."""

    hasher = hashlib.sha256()

    with open(file_path, "rb") as file:
        while chunk := file.read(4096):
            hasher.update(chunk)

    return hasher.hexdigest()


def main():

    input_file = "images/Red_Circle(small).svg.webp"
    output_file = "output/reconstructed.webp"

    packets = packetize(input_file, PACKET_SIZE)

    print("=" * 50)
    print("SatLink-T Packetization Report")
    print("=" * 50)

    print(f"Packets Created : {len(packets)}")
    print(f"Packet Size     : {PACKET_SIZE} bytes\n")

    print("First Five Packets\n")

    for packet in packets[:5]:
        print(
            f"Packet {packet.packet_id:03d} | "
            f"Payload : {len(packet.payload):4d} bytes"
        )

    print("\nLast Packet\n")

    print(
        f"Packet {packets[-1].packet_id:03d} | "
        f"Payload : {len(packets[-1].payload):4d} bytes"
    )

    # Reassemble
    reassemble(packets, output_file)

    print("\nReassembly Complete.")

    original_hash = sha256(input_file)
    reconstructed_hash = sha256(output_file)

    print("\nSHA-256 Verification")

    print(f"Original      : {original_hash}")
    print(f"Reconstructed : {reconstructed_hash}")

    if original_hash == reconstructed_hash:
        print("\nSUCCESS : Files are identical.")
    else:
        print("\nERROR : File mismatch detected.")


if __name__ == "__main__":
    main()