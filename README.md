# Tonewire

Clear, testable rules for live audio over a normal network, built on AES67.

It is **not a new audio format**. AES67 already describes how audio travels, and many consoles and interfaces speak it. Tonewire covers what AES67 leaves open: finding streams, reading faulty announcements, telling the user what is wrong, phones on stage, and protecting ears.

**Status: draft 0.2.** Nothing is final and no product can claim conformance. We have not read the text of AES67 itself, which is sold by the AES. The rules rest on public documents and on [what was measured](IMPLEMENTATIONS.md): so far between one Mac and one PC, and with one mixing console.

| Folder | Content | State |
|---|---|---|
| [spec](spec/SPEC.md) | The rules, the [tests](spec/tests/README.md) and [examples](spec/examples) | Draft 0.2 |
| [macos](macos/README.md) | Small app with a sound card driver for the Mac | Early version, in [its own project](https://github.com/salathem/tonewire-macos) with an installer |
| [windows](windows/README.md) | Small app with an ASIO driver for Windows | Early version, in [its own project](https://github.com/salathem/tonewire-windows) with an installer |
| [brand](brand/README.md) | The icon, and [how the window looks](brand/window/README.md) on every system | In use |
| [docs](docs/architecture.md) | How the parts fit together, and [what real devices do](docs/devices/README.md) | Draft |

[Who implements it and what was tested](IMPLEMENTATIONS.md) · [How to contribute](CONTRIBUTING.md) · [Changes](CHANGELOG.md)

## Do we need this?

Fair question. [IPMX](https://ipmx.io) is a larger, certified framework for professional AV and builds on the same audio format. If you make broadcast equipment, start there. Tonewire is meant for bands, event crews, small studios and the people who write software for them: short enough to read in one evening, with test cases anyone can run.

## Related work

You may not need anything new. These free projects already exist (December 2026, not tested by us):

- **Sound card for AES67 on the Mac:** [aes67eleven](https://github.com/Gemini2350/aes67eleven), [AES67 macOS Audio Driver](https://github.com/soundsofthesir/AES67_macos_Driver)
- **Checking stream descriptions:** [SDPoker](https://github.com/AMWA-TV/sdpoker)
- **Watching streams:** [rtp-monitor](https://github.com/holoplot/rtp-monitor)

## Trademarks

Dante is a trademark of Audinate. ASIO is a registered trademark of Steinberg Media Technologies GmbH. Names of devices and makers belong to their owners and are used only to say what was tested. This project is not made, endorsed or certified by Audinate, Steinberg, the AES or any manufacturer.

## License

Apache License 2.0, for text and code. See [LICENSE](LICENSE).
