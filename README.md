# Tonwire

Clear, testable rules for live audio over a normal network, built on AES67.

It is **not a new audio format**. AES67 already describes how audio travels, and many consoles and interfaces speak it. Tonwire covers what AES67 leaves open: finding streams, reading faulty announcements, telling the user what is wrong, phones on stage, and protecting ears.

**Status: draft 0.1.** Nothing is final and no product can claim conformance.

| Path | Content |
|---|---|
| [SPEC.md](SPEC.md) | The rules, each with its reason |
| [tests](tests/README.md) | What a product has to pass |
| [examples](examples) | Stream descriptions to copy |
| [IMPLEMENTATIONS.md](IMPLEMENTATIONS.md) | Who implements it, and what was tested |
| [CONTRIBUTING.md](CONTRIBUTING.md) | How to report, propose and change |

## Do we need this?

Fair question. [IPMX](https://ipmx.io) is a larger, certified framework for professional AV and builds on the same audio format. If you make broadcast equipment, start there. Tonwire is meant for bands, event crews, small studios and the people who write software for them: short enough to read in one evening, with test cases anyone can run.

## Related work

You may not need anything new. These free projects already exist (December 2026, not tested by us):

- **Sound card for AES67 on the Mac:** [aes67eleven](https://github.com/Gemini2350/aes67eleven), [AES67 macOS Audio Driver](https://github.com/soundsofthesir/AES67_macos_Driver)
- **Checking stream descriptions:** [SDPoker](https://github.com/AMWA-TV/sdpoker)
- **Watching streams:** [rtp-monitor](https://github.com/holoplot/rtp-monitor)

## Trademarks

Dante is a trademark of Audinate. ASIO is a registered trademark of Steinberg Media Technologies GmbH. This project is not made, endorsed or certified by Audinate, Steinberg, the AES or any manufacturer.

## License

Apache License 2.0, for text and code. See [LICENSE](LICENSE).
