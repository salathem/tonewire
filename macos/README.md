# Tonewire for macOS

**The code lives in its own project, [tonewire-macos](https://github.com/salathem/tonewire-macos), with an [installer](https://github.com/salathem/tonewire-macos/releases/latest).** There is none here. It is an early version that has run on one Mac.

A small app with a sound card on the network, for every audio program on the Mac. It sends and receives with 2 to 64 channels at 48 kHz, finds streams by itself and comes back by itself after a pulled cable or a restart. It sends class S when it hears a network clock, and class F otherwise. What was tried is in [IMPLEMENTATIONS](../IMPLEMENTATIONS.md). A real network clock, a Dante or RAVENNA device and more than 8 channels: so far only in tests.

## Layout

| Folder | Content |
|---|---|
| `Sources/TonewireCore` | Packets, announcements, clock estimation. Swift, no Apple frameworks |
| `Sources/TonewireNet` | Sockets: receive, send, find |
| `Sources/TonewireAudio` | Buffers and resampling between network and sound card |
| `Driver` | The sound card (AudioServerPlugIn, C) |
| `App` | The window (SwiftUI) |
| `Tests` | One test per case in [the test list](../spec/tests/README.md) that a computer can check |

## Good to know

- A driver like this is not allowed in the Mac App Store. It is a signed and notarized download from its project only.
- Free alternatives exist today: [aes67eleven](https://github.com/Gemini2350/aes67eleven) and [AES67 macOS Audio Driver](https://github.com/soundsofthesir/AES67_macos_Driver).
