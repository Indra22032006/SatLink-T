from channel.packet_loss import simulate_packet_loss
from channel.bit_errors import simulate_bit_errors
from channel.burst_error import simulate_burst_errors

from config.config import (
    PACKET_LOSS_RATE,
    BIT_ERROR_RATE,
    BURST_ERROR_RATE,
    BURST_LENGTH
)


def transmit_through_channel(packets):
    """
    Simulates transmission through the communication channel.
    """

    # ---------------- Packet Loss ----------------

    packets = simulate_packet_loss(
        packets,
        PACKET_LOSS_RATE
    )

    # ---------------- Bit Errors ----------------

    packets = simulate_bit_errors(
        packets,
        BIT_ERROR_RATE
    )

    # ---------------- Burst Errors ----------------

    packets = simulate_burst_errors(
        packets,
        BURST_ERROR_RATE,
        BURST_LENGTH
    )

    return packets