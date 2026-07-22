from transmitter.transmitter import transmit
from receiver.receiver import validate_packets
from receiver.reassembler import reassemble
from channel.channel import transmit_through_channel

import hashlib
import os


def sha256(file_path: str):
    """
    Returns the SHA-256 hash of a file.
    """
    hasher = hashlib.sha256()

    with open(file_path, "rb") as file:
        while chunk := file.read(4096):
            hasher.update(chunk)

    return hasher.hexdigest()


def main():

    input_file = "images/Red_Circle(small).svg.webp"
    output_file = "output/reconstructed.webp"

    print("=" * 50)
    print("SatLink-T Transmission Report")
    print("=" * 50)

    # ---------------- TRANSMITTER ----------------

    packets = transmit(input_file)

    # ---------------- CHANNEL ----------------

    received_packets = transmit_through_channel(packets)

    # ---------------- RECEIVER ----------------

    if validate_packets(received_packets):
        reassemble(received_packets, output_file)
    else:
        print("\nReassembly aborted.")
        return

    # ---------------- REPORT ----------------

    print("\nTransmission Statistics")
    print("-----------------------")
    print(f"Packets Sent     : {len(packets)}")
    print(f"Packets Received : {len(received_packets)}")
    print(f"Packets Lost     : {len(packets) - len(received_packets)}")

    print(f"\nOutput saved to:")
    print(os.path.abspath(output_file))

    # ---------------- INTEGRITY CHECK ----------------

    print("\nSHA-256 Verification")

    original_hash = sha256(input_file)
    reconstructed_hash = sha256(output_file)

    print(f"Original      : {original_hash}")
    print(f"Reconstructed : {reconstructed_hash}")

    if original_hash == reconstructed_hash:
        print("\nSUCCESS : Files are identical.")
    else:
        print("\nWARNING : File corruption detected.")


if __name__ == "__main__":
    main()