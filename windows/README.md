# Tonewire for Windows

**There is no code here.** It lives in its own project, `tonewire-windows`, which is being prepared for publication.

A small app with an ASIO driver, so that recording and livestream programs can use streams from the network. It receives and sends, with 2 to 64 channels. Sending is off until somebody turns it on. It has run on one PC, to and from one Mac ([what was measured](../IMPLEMENTATIONS.md)), and not with a console.

## Planned layout

| Folder | Content |
|---|---|
| `core` | Packets, announcements, clock estimation. C++17, no Windows features |
| `net` | Sockets: receive, send, find |
| `driver` | The ASIO driver, as thin as possible |
| `app` | The window |
| `installer` | Signed package |
| `tests` | One test per case in [the test list](../spec/tests/README.md) that a computer can check |

## Open points

- **ASIO.** The driver uses [cwASIO](https://github.com/s13n/cwASIO) (MIT) and no file from Steinberg's SDK. No file from that SDK goes in here. How the name ASIO may be used still has to be checked.
- **A sound card for all Windows programs** needs a driver signed by Microsoft. It is not part of the plan for the first version.

ASIO is a registered trademark of Steinberg Media Technologies GmbH.
