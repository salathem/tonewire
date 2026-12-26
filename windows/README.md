# Tonwire for Windows

**There is no code here yet.** This page describes the plan.

A small app with an ASIO driver, so that recording and livestream programs can use streams from the network.

## Planned layout

| Folder | Content |
|---|---|
| `core` | Packets, announcements, clock estimation. No Windows features |
| `net` | Sockets: receive, send, find |
| `driver` | The ASIO driver, as thin as possible |
| `app` | The window |
| `installer` | Signed package |
| `tests` | One test per case in [the test list](../spec/tests/README.md) that a computer can check |

## Open points

- **ASIO.** Steinberg offers its SDK under GPLv3 or under its own agreement. Which way this project takes is not decided. Until then no file from the SDK goes in here.
- **A sound card for all Windows programs** needs a driver signed by Microsoft. It is not part of the plan for the first version.

ASIO is a registered trademark of Steinberg Media Technologies GmbH.
