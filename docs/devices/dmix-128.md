# Violet Audio dMix 128

Measured on one console in November and December 2026, firmware 2.0.4 when it was last read. Its maker has nothing to do with this project. *Manual* means the maker says so and we have not tried it.

## In short

| You want | Do this |
|---|---|
| **Send to the console** | Follow its PTP clock and name it in the announcement. It then lists the stream by itself |
| **Receive from it** | Take the payload type from the packets, not from the announcement |
| **Choose an address** | Stay outside its own range 239.200.x.x. 239.69.x.x works |
| **Send more than 8 channels** | Several streams of 8. *Manual:* up to 48 streams of 2 to 8 channels. We have tried only 2 channels |

## The console sends

| What | Measured |
|---|---|
| Format of a stream made for others | 48 kHz, L24, 2 channels, 1 ms, port 5004 |
| Its own channels and buses | Announced too, but with 96 kHz. A listener for 48 kHz cannot play them |
| **Payload type** | **Announces 96, sends 99.** A receiver that insists on the announced number stays silent. See section 2 of the specification |
| Announcement | SAP about every 10 seconds, names its PTP clock, `mediaclk:direct=0` for the 48 kHz stream |
| Losses | None in 15 s on a Mac, 7 of 7.2 million packets in two hours on a PC |
| Listeners | It shows a number, no names. It showed 1 while two devices were listening |

## The console receives

| Announcement of our stream | Result |
|---|---|
| `ts-refclk:ptp=IEEE1588-2008:<its clock>:0`, `mediaclk:direct=0` | **Listed by itself** within 10 seconds |
| `ts-refclk:private`, `local` or `localmac`, `mediaclk:sender` | **Not listed** (`private` watched for hours, the other two for 20 seconds). Can be connected by hand with its description (SDP) through the NMOS interface of the console, and then plays |

- **Without the clock of the console** the stream drifts. Its buffer grew by 16 ppm, about 1 ms per minute, reached about 70 ms, and later was found much smaller again. What happens at that moment, and whether it can be heard, was not observed.
- **With its clock** (by following one of its streams) the buffer stayed between 84 and 143 frames for 110 minutes.
- The console reports the fill level without a unit. We read it as frames at 48 kHz, because its growth then matches the difference between the clocks that we measured on the network.
- Payload type 98, TTL 1 and an address outside its own range are fine.
- After a deletion message the entry stays for a while without signal and then disappears.

## Its clock

| What | Measured |
|---|---|
| Version and domain | PTPv2, domain 0 |
| Messages | 4 Sync and 1 Announce per second, no Follow_Up seen |
| Quality | priority1 128, clock class 248, priority2 128 |

With firmware 2.0.3 there were announcements but no Sync. Be ready for that: send with your own clock until one comes.

## Other computers in its range

The maker's own driver for computers also sends in 239.200.x.x. It was seen writing the clock name with a dash where the first colon belongs. A talker that copied the last clock name it heard announced the wrong clock because of that. The console accepted it, a stricter device might not. Section 4 of the specification now rules it out.

*Manual:* only two computers can use that driver at the same time. AES67 streams do not count.

## Nobody has tried

- More than 2 channels, and whether several streams stay together to the sample.
- Following its PTP clock directly instead of a stream.
- Whether its RTP timestamps follow its PTP clock.
- Whether it takes up a stored stream again after its own restart, or when the talker was there first.
