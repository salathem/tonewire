# Implementations

None conforms to a released version, because there is none yet.

| Implementation | Platform | State |
|---|---|---|
| Mixer app by salathe | macOS | Sends class F, receives. In testing |
| Receiver by salathe | Windows | Receives. In testing |

## What was tested

| Date | Test | Result |
|---|---|---|
| 26 December 2026 | macOS app to Windows receiver over cable, 2 channels, L24, 48 kHz, class F | 829,964 packets, 27 lost |
| 26 December 2026 | Same setup after a Windows network setting was changed, 20 ms buffer, about 25 minutes | 1,531,538 packets, none lost, none late |

Not tested: any mixing console, any Dante or RAVENNA device, any network clock.
