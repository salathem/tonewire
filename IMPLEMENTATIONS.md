# Implementations

None conforms to a released version, because there is none yet.

| Implementation | Platform | State |
|---|---|---|
| Mixer app by salathe | macOS | Sends class F, or class S by following a stream. Receives. In testing |
| Receiver by salathe | Windows | Receives. In testing |
| [Tonewire for macOS 0.3.3](https://github.com/salathem/tonewire-macos) | macOS | Sends, class S or F, and receives, 2 to 64 channels. Published, early version |
| [Tonewire for Windows 2.8.0](https://github.com/salathem/tonewire-windows) | Windows | Sends and receives, 2 to 64 channels. Published, early version |

## What was tested

| Date | Test | Result |
|---|---|---|
| 26 December 2026 | macOS app to Windows receiver over cable, 2 channels, L24, 48 kHz, class F | 829,964 packets, 27 lost |
| 26 December 2026 | Same setup, 100 ms buffer, 13:20 to 15:02 | 6,163,181 packets, 4,736 lost, 601 late |
| 26 December 2026 | Same setup, Windows network throttling (`NetworkThrottlingIndex`) switched off and PC restarted, 20 ms buffer, 15:14 to 16:02, playback through the ASIO driver | 2,889,532 packets, none lost, none late. Lowest buffer level read: 3.2 ms (read every 3 s until 15:45) |
| 27 December 2026 | Console to macOS app over a switch, 2 channels, 15 s | 15,003 packets, none lost |
| 27 December 2026 | Console to Windows receiver on a second PC, Windows 10, 20 ms buffer, two hours | 7,203,861 packets, 7 lost, no interruption |
| 27 December 2026 | macOS app to console, class F, 2 channels | Plays when connected by hand. Buffer grows by 16 ppm |
| 27 December 2026 | macOS app to console, class S by following a stream, 2 channels | Listed by itself. Buffer steady for 110 minutes |
| 28 December 2026 | Tonewire for Windows 2.0.0 to a Mac that only counts, home network, class F, 2 channels, silence, 60 s | 60,006 packets, none lost, none late or twice. Longest pause 7.3 ms. Listed by its name. DSCP was 0, not 34 |
| 28 December 2026 | Tonewire for macOS 0.1.0 to Tonewire for Windows 2.0.1, home network, class F, 2 channels, music. Counted for 10 minutes on the Mac that sends | 600,003 packets, none lost. Longest pause 5.7 ms, while the Mac was also compiling. Sounds clean on the PC |
| 28 December 2026 | The same stream, counted on the PC that receives, over about 50 minutes | 3,016,039 packets, 54 lost within two minutes (11:45 to 11:47), none late, no interruption. Both computers were busy with builds and tests. Where they were lost is not known |
| 28 December 2026 | Tonewire for macOS 0.1.0 and Tonewire for Windows 2.1.1 to each other at the same time, home network, class F, 8 channels each. A different tone on every channel, measured in the network on the Mac | 284,999 packets each way in 285 seconds, none lost. Every tone on its own channel, at the right level. In the driver on the PC: 323,012 packets, none lost, none late, at least 9.1 ms in reserve with a latency of 20 ms |
| 28 December 2026 | The same two, disturbed on purpose. Everything came back by itself, in both directions | The Mac changes from 8 to 2 channels and back: sound again about 13 seconds after the last packet, both times. Network cable of the PC out and in again: about 5 seconds after the port was ready. PC restarted: 21 seconds after somebody had logged in |
| 28 December 2026 | Tonewire for macOS 0.2.0 receives Tonewire for Windows 2.2.0, home network, class F, 8 channels, into Ableton Live | Heard on the Mac. The adapter of the Mac failed five times (loose contact): it sent again 0.2 to 0.4 seconds after it had an address |
| 28 December 2026 | The Mac moves to another network adapter with another address. Group, name and session number stay the same | The PC plays on by itself and remembers the new origin |
| 28 December 2026 | Tonewire for macOS 0.2.0 and Tonewire for Windows 2.2.0 to each other, home network, class F, 8 channels each way, 42 minutes, while the Mac was compiling. Counted on the PC, latency 20 ms | None lost, none late, no interruption. No gap in the stream of the PC either, seen from the Mac |
| 28 December 2026 | Tonewire for macOS 0.2.0 and Tonewire for Windows to each other, home network, class F, 8 channels each way, counted in the network on the Mac for 2 hours and 17 minutes | More than 10.7 million packets each way, none lost in between. Once the PC began its stream anew: 6.4 seconds of silence |
| 28 December 2026 | Tonewire for macOS 0.3.0 follows the clock of a sound card with a Thunderbolt connection. Measured for 30 seconds against the clock of the Mac | The sound card runs about 19 ppm slower, our card 19.4, our stream 19.2. The PC follows our stream by itself: 19.1. No packet was lost when it changed |
| 28 December 2026 | Network cable of the Mac out for 15 to 20 seconds, three times, address by DHCP | Sound back 5.4, 5.6 and 4.1 seconds after plugging in. macOS needs 3.8 to 4.9 seconds of that until it has its address. It knows the hardware address of the router at the same moment. The first time it took its address back after 3.5 seconds for another 2.6, and the sound stopped once more for 3.1 |
| 29 December 2026 | Tonewire for Windows 2.6.0 on the same PC with Windows 10 receives a console, 2 channels, for about an hour | 3.8 million packets, none lost. When the console was updated and started again, the sound came back by itself |
| 29 December 2026 | Tonewire for macOS 0.3.1 to the same console, 2 channels, in a network with about 40 other streams | **At least four dropouts on the console, 0.5 to 8 seconds long.** No packet was lost. The console drops a stream that has not been announced for about 40 seconds, and with that many streams we announced only every 20 to 40 seconds |
| 29 December 2026 | The same with Tonewire for macOS 0.3.2, which announces every 10 seconds again. 59 minutes, counted on another Mac in the same network | 3,553,201 packets, none lost, one 3.9 ms late. The console never dropped the stream and reported no dropout |
| 29 December 2026 | Once before that, during tests with many other streams | The console reported an empty buffer for up to 4 seconds. It had not dropped the stream. The cause is not known |
| 29 December 2026 | Tonewire for macOS 0.3.2, 16 channels in two streams, from a program for multitracks to the console, 45 seconds with sound | 89,999 packets, none lost. Every instrument on its own channel |
| 29 December 2026 | Three Macs with Tonewire to the same console at once, 2, 16 and 16 channels, for 40 minutes. Measured 159 times | All streams stayed within 0.4 ms of the clock of the console. It reported no dropout. For two of the five streams its own buffer was about 4 ms longer than for the others, the cause is not known |
| 31 December 2026 | Tonewire for macOS 0.3.3 on two Macs that were already on. The console, which is also the way to the router, was switched on last. Until then one Mac had no link and the other only an address of its own (169.254) | Both sent again by themselves, 32 seconds after the link and 14 seconds after the address came, and followed the clock of the console about 17 seconds later. Nobody had to click |
| 31 December 2026 | Tonewire for Windows 2.6.0 in the same test, after a fast startup of Windows | **No sound.** The PC got its address 5 minutes after the console. Then its USB network adapter passed no multicast at all, although Tonewire had joined the group. After unplugging the adapter once, the sound was there after 4 seconds, 20,152 packets, none lost. After full starts it always worked. Turning off fast startup avoids it |
| 1 January 2027 | The console was restarted while two Macs with Tonewire for macOS 0.3.3 and a PC with Tonewire for Windows 2.6.0 were running | All three were connected again by themselves. Nobody measured how long it took |

The console is described in [docs/devices](docs/devices/README.md).

The tests of 26 December: one PC with Windows 11, one home network. The effect of the setting and of the restart were not tested separately. Dropouts at the output device were not counted.

Not tested: Tonewire for Windows 2.7.0 and 2.8.0 with a console (so far only inside one PC), any Dante or RAVENNA device, more than 16 channels from one computer, sending from Windows to a console, four hours without a dropout.
