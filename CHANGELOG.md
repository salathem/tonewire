# Changelog

## After 0.2, in progress

- Announcements come every 9 to 11 seconds, also in a network with many streams (section 4). Before, all of them together had to stay near 4000 bit/s, and a console dropped streams because of that.
- Measured with the console on 29 December: three Macs at once, 34 channels, and when it drops a stream. See [docs/devices](docs/devices/README.md).

## 0.2, draft, December 2026

After the first day with a real mixing console. The project is public since 28 December 2026.

- New: starting without anyone there, in any order (section 3).
- New: more than 8 channels (section 2).
- New: how a clock is named, when it is announced, and that the name comes only from the clock that is followed (section 4).
- Class S may follow a stream that is locked to PTP (section 7).
- An address in use is tried again every 30 seconds (section 3).
- A talker must not claim that somebody listens (section 5).
- Question 1 is answered for one console. Questions 8 to 10 are new.
- Ten new tests, numbers 21 to 30.
- Measured devices have their own pages in [docs/devices](docs/devices/README.md).

## 0.1, draft, December 2026

First text. Not released.

- Class F now follows IPMX: `ts-refclk:localmac` and RTCP sender reports are recommended.
- Related projects and independent test tools are listed.
- New open question: taking the timing from a PTP-locked stream.
- Folders for the specification, the macOS app and the Windows app.
