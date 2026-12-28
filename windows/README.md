# Tonewire for Windows

**The code lives in its own project, [tonewire-windows](https://github.com/salathem/tonewire-windows), with an [installer](https://github.com/salathem/tonewire-windows/releases/latest).** There is none here.

A small app with an ASIO driver, so that recording and livestream programs can use streams from the network. It receives and sends, with 2 to 64 channels. Sending is off until somebody turns it on. It has run on one PC, to and from one Mac ([what was measured](../IMPLEMENTATIONS.md)), and not with a console.

## Good to know

- **ASIO.** The driver uses [cwASIO](https://github.com/s13n/cwASIO) (MIT) and no file from Steinberg's SDK. ASIO is a registered trademark of Steinberg Media Technologies GmbH.
- **A sound card for all Windows programs** needs a driver signed by Microsoft. It is not planned for now.
