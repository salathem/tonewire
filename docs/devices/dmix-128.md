# Violet Audio dMix 128

Measured on one console in November and December 2026, firmware 3.0.6 when it was last read. What was only seen with 2.0.4 says so. Its maker has nothing to do with this project. *Manual* means the maker says so and we have not tried it.

## In short

| You want | Do this |
|---|---|
| **Send to the console** | Follow its PTP clock and name it in the announcement. It then lists the stream by itself. **Announce at least every 30 seconds,** better every 10 |
| **Receive from it** | Just use the announcement. With firmware 2.0.4, take the payload type from the packets instead |
| **Choose an address** | Stay outside its own range 239.200.x.x. 239.69.x.x works |
| **Send more than 8 channels** | Several streams of 8. *Manual:* up to 48 streams of 2 to 8 channels. We have tried five streams at once, with 2 and 8 channels |

## The console sends

| What | Measured |
|---|---|
| Format of a stream made for others | 48 kHz, L24, 2 channels, 1 ms, port 5004 |
| Its own channels and buses | Announced too, but with 96 kHz. A listener for 48 kHz cannot play them |
| **Payload type** | Announces 96 and sends 96. **With firmware 2.0.4 it announced 96 and sent 99:** a receiver that insisted on the announced number stayed silent. See section 2 of the specification |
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
- **It drops a stream that has not been announced for about 40 seconds,** also while its packets still arrive, and takes it back with the next announcement. Measured with firmware 3.0.6 and four streams for 9 minutes: announced every 10 or 30 seconds, never dropped. Every 45 seconds, dropped 4 times, silent for 0.9 to 2.4 seconds. Every 90 seconds, dropped 6 times, mostly silent for 31 to 42 seconds. It looks every 20 seconds: up to 39.1 seconds after the last announcement all streams stayed, from 41.0 seconds on 10 of 11 went. RFC 2974 has at least 300 seconds between announcements and keeps a session for at least an hour.
- It only fetches a stream when a channel uses it as its source.
- After its own restart, and after a change of its network settings, it took up a stored stream again by itself.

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

- Whether several streams stay together to the sample.
- Whether its RTP timestamps follow its PTP clock.
