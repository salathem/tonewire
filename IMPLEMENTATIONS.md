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
| 26 December 2026 | Same setup, 100 ms buffer, 13:20 to 15:02 | 6,163,181 packets, 4,736 lost, 601 late |
| 26 December 2026 | Same setup, Windows network throttling (`NetworkThrottlingIndex`) switched off and PC restarted, 20 ms buffer, 15:14 to 16:02, playback through the ASIO driver | 2,889,532 packets, none lost, none late. Lowest buffer level read: 3.2 ms (read every 3 s until 15:45) |

One PC, one home network. The effect of the setting and of the restart were not tested separately. Dropouts at the output device were not counted.

Not tested: any mixing console, any Dante or RAVENNA device, any network clock.
