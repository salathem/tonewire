# Tonewire for Windows

**There is no code here.** It will live in its own project, `tonewire-windows`, and is not uploaded yet.

A small app with an ASIO driver, so that recording and livestream programs can use streams from the network. It receives and sends, with 2 to 64 channels. Sending is off until somebody turns it on. So far it has only been tested inside one computer, not on a real network and not with a console.

## Planned layout

| Folder | Content |
|---|---|
| `core` | Packets, announcements, clock estimation. C++17, no Windows features |
| `net` | Sockets: receive, send, find |
| `driver` | The ASIO driver, as thin as possible |
| `app` | The window |
| `installer` | Signed package |
| `tests` | One test per case in [the test list](../spec/tests/README.md) that a computer can check |

## Where the code comes from

It grew out of a private receiver by the same author: C++17, Windows system libraries only, with a thin ASIO driver. Before it is uploaded it needs the license lines, English texts and test scripts, shorter lines, no private data, and a comparison with the open projects that were tried out during its development.

## Open points

- **ASIO.** The driver uses [cwASIO](https://github.com/s13n/cwASIO) (MIT) and no file from Steinberg's SDK. No file from that SDK goes in here. How the name ASIO may be used still has to be checked.
- **A sound card for all Windows programs** needs a driver signed by Microsoft. It is not part of the plan for the first version.

ASIO is a registered trademark of Steinberg Media Technologies GmbH.
