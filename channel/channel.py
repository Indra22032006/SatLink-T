from channel.packet_loss import simulate_packet_loss
from channel.bit_errors import simulate_bit_errors

from config.config import (
    PACKET_LOSS_RATE,
    BIT_ERROR_RATE
)


def transmit_through_channel(packets):

    packets = simulate_packet_loss(
        packets,
        PACKET_LOSS_RATE
    )

    packets = simulate_bit_errors(
        packets,
        BIT_ERROR_RATE
    )

    return packets