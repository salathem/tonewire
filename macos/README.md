# Tonewire for macOS

**There is no app yet.** This page describes the plan. The code will live in its own project, `tonewire-macos`. So far it holds `TonewireCore` (packets, announcements, several streams on one timeline), `TonewireNet` (finding, receiving and sending streams) and `TonewireAudio` (the buffer between the network and a sound card, in both directions). It sends class S when it hears a network clock, and class F otherwise. The app will have one page for the setup and one light that says whether the sound goes out, with 2 to 64 channels. All of this has only been tested inside one computer, never with a real sound card or a real network clock.

A small app with a sound card on the network, for every audio program on the Mac.

## Planned layout

| Folder | Content |
|---|---|
| `Sources/TonewireCore` | Packets, announcements, clock estimation. Swift, no Apple frameworks |
| `Sources/TonewireNet` | Sockets: receive, send, find |
| `Sources/TonewireAudio` | Buffers and resampling between network and sound card |
| `Driver` | The sound card (AudioServerPlugIn, C) |
| `App` | The window (SwiftUI) |
| `Installer` | Signed and notarized package |
| `Tests` | One test per case in [the test list](../spec/tests/README.md) that a computer can check |

## Where the code comes from

Most of it exists in a private app by the same author, where it receives and sends streams today. It will move here step by step: translated to English, checked for private data, and with its tests.

## Good to know

- A driver like this is not allowed in the Mac App Store. It will be a signed and notarized download from this project only.
- Free alternatives exist today: [aes67eleven](https://github.com/Gemini2350/aes67eleven) and [AES67 macOS Audio Driver](https://github.com/soundsofthesir/AES67_macos_Driver).
