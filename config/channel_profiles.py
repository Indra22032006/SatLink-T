CHANNEL_PROFILES = {

    "CLEAR": {

        "packet_loss_rate": 0.00,
        "bit_error_rate": 0.00,
        "burst_error_rate": 0.00,
        "burst_length": 8

    },

    "NOISY": {

        "packet_loss_rate": 0.00,
        "bit_error_rate": 0.0005,
        "burst_error_rate": 0.00,
        "burst_length": 8

    },

    "BURST": {

        "packet_loss_rate": 0.00,
        "bit_error_rate": 0.00,
        "burst_error_rate": 0.20,
        "burst_length": 8

    },

    "STORM": {

        "packet_loss_rate": 0.05,
        "bit_error_rate": 0.002,
        "burst_error_rate": 0.30,
        "burst_length": 16

    },

    "SPACE_WEATHER": {

        "packet_loss_rate": 0.02,
        "bit_error_rate": 0.001,
        "burst_error_rate": 0.10,
        "burst_length": 12

    }

}