# SatLink-T

SatLink-T is a modular simulation of a classical satellite communication channel for reliable file transmission over a configurable noisy digital communication channel.

## Features

-  File Packetization
-  File Reassembly
-  SHA-256 Integrity Verification

## Roadmap

- [ ] Packet Headers
- [ ] Packet Loss Simulation
- [ ] Bit Error Simulation
- [ ] Burst Error Simulation
- [ ] CRC Validation
- [ ] BER Metrics
- [ ] PSNR / SSIM Evaluation

## Project Status

**Current Version:** v0.1
                 SatLink-T v0.1

        File
         │
         ▼
   Packetizer
         │
         ▼
 Packet Stream
         │
         ▼
  Ideal Channel
         │
         ▼
 Packet Stream
         │
         ▼
  Reassembler
         │
         ▼
 Recovered File
         │
         ▼
 SHA-256 Verification                 SatLink-T v0.1

        File
         │
         ▼
   Packetizer
         │
         ▼
 Packet Stream
         │
         ▼
  Ideal Channel
         │
         ▼
 Packet Stream
         │
         ▼
  Reassembler
         │
         ▼
 Recovered File
         │
         ▼
 SHA-256 Verification