# Tonewire, draft 0.2

28 December 2026. **Draft: every rule may still change.** Copyright 2026 The Tonewire authors, licensed under the [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0).

MUST, SHOULD and MAY are used as in RFC 2119. Each rule says why it exists. *(untested)* means this project has not yet tried it on real devices. *(one console)* means it was measured with exactly one mixing console; the numbers are in [devices](../docs/devices/README.md). *(secondary)* means it was taken from public guides, not from the text of AES67 itself.

## 1. Scope

Tonewire is a **profile and a set of tests on top of AES67**, not a new audio format. AES67 describes how audio travels. It leaves open how devices find each other, what they do with faulty announcements, what they tell the user, and how phones take part. This document fills those gaps.

It does not implement or describe Dante's native protocol.

**Roles.** A *talker* sends streams. A *listener* receives them. A *monitor* is a phone or tablet that receives one personal mix (section 8).

**Two classes of talker.**

| Class | Clock | May be called AES67? |
|---|---|---|
| **S**, synchronous | Locked to the network clock (PTPv2), directly or through a stream (section 7) | Yes, if it meets AES67 |
| **F**, free-running | Its own clock, same packets | **No.** AES67 receivers may reject it or drift |

Class F exists because many small setups have no network clock, and because listening and recording do not need one. A product MUST tell the user which class it is using.

Class F follows [IPMX](https://ipmx.io) wherever IPMX already has an answer. IPMX itself warns that AES67 receivers may reject such a stream or drift against it, so class F is not a way into Dante or AES67 equipment.

That is what happened *(one console)*: it did not list a class F stream at all. Connected by hand, it played the stream, but its buffer grew by about 1 ms per minute and later jumped back. **A talker meant for a console SHOULD be class S.**

## 2. Audio

| Rule | Why |
|---|---|
| Talkers MUST offer 48 kHz with 1 ms packets, as L24 or L16 | The combination AES67 devices have in common *(secondary)* |
| Listeners MUST accept L24 and L16 at 48 kHz and 1 ms, with 1 to 8 channels | Same reason |
| Other rates and packet times MAY be offered in addition | Newer Dante devices also support 96 kHz, older ones do not |
| Talkers MUST be able to send 2 channels and SHOULD be able to send 8 | Eight channels of L24 still fit into one packet |
| Payload types MUST be from 96 to 127 and MUST be the ones announced | RFC 3551 |
| Listeners MUST check the destination address of every packet, not only the port | Many streams share port 5004 on one computer |
| Listeners MUST stay silent on anything they do not understand | A wrong format is full-scale noise in someone's ear |

**When payload type and announcement disagree.** RFC 3550 tells receivers to ignore payload types they do not understand. In practice a mixing console was measured announcing 96 and sending 99. A listener MAY play such a stream only if all of these are true:

- the description offers exactly one format,
- the source address matches,
- packet size **and** the step between RTP timestamps match that format for at least 100 packets in a row.

It MUST then start with a fade and SHOULD tell the user. Otherwise it MUST stay silent. Packet size alone is not enough: 288 bytes can be two channels of L24 or three channels of L16.

**More than 8 channels.** Ten channels of L24 would fit into a packet, but AES67 receivers need to accept only eight *(secondary)*. So a talker with more channels MUST split them:

- into streams of at most 8 channels, filled in order: channels 1 to 8, 9 to 16, and so on,
- all with the same clock, and with the same timestamp for the same moment, so that a listener can line them up again.

The names SHOULD end with the channels ("Stage 1–8"), and the addresses SHOULD follow one another. *(untested)*

## 3. Addresses and network

- Audio MUST go to a multicast address. Talkers MUST NOT use 239.255.0.0/16, where announcements live. Listeners MUST accept any valid multicast address.
- The range a talker uses MUST be configurable. Some receivers only accept streams from their own range: the connection then looks fine and stays silent. Audinate documents this for Dante devices.
- The suggested default range is 239.69.0.0/16. A console whose own streams are in another range played streams from there *(one console)*.
- An address range MUST NOT be taken as proof of who sends. Drivers on several computers were seen sending in the range of a console.
- The default port is 5004. It MUST be opened as a shared port, because other drivers and network MIDI use it too.
- Before the first packet, a talker MUST listen on the address for at least 10 seconds and MUST NOT start if someone else sends or announces there. It MAY skip this when it resumes its own stream on the address it used last.
- If the address is in use, the talker MUST stay silent and MUST say so. It SHOULD listen again every 30 seconds and start when the address is free, but only after the same 10 seconds of listening.
- When its own address on the network changes, a talker MUST treat it as another network and listen again before it sends.
- The default TTL for audio is 1, so packets stay in the local network. It MUST be configurable for routed networks, and the value in the description MUST match.
- Audio SHOULD be marked DSCP 34 (AF41) and clock messages DSCP 46 (EF). Both MUST be configurable, because Dante and RAVENNA networks use other defaults.
- Audio MUST NOT be sent as multicast over Wi-Fi.

### When nobody is there

A computer that feeds a console is often switched on by someone who never opens the app, and in any order.

- Sending MUST NOT begin by itself unless the user has chosen that for this stream.
- If the user has chosen it, the stream MUST begin after every start without any action, and **nothing else may begin with it**: no other output, no headphones, no phone (section 9).
- The order MUST NOT matter. There may be no cable yet, no address, only a temporary one, no clock and no console. The talker MUST go on trying without a limit, and take each of them when it comes.

## 4. Finding streams

### Announcing: strict

- Every stream MUST be announced with SAP (RFC 2974) to 239.255.255.255, port 9875, with TTL 255. This address is common practice; RFC 2974 only asks for the highest address of the range in use.
- The payload type field MUST be `application/sdp` followed by one zero byte.
- Announcements SHOULD repeat every 10 seconds, plus or minus one at random. More randomness helps nobody: with a third, two lost in a row can already mean 40 seconds without one. RFC 2974 asks for at least 300 seconds, but on stage nobody waits that long. With more than a hundred streams the interval MAY grow, so that all announcements together stay near 40,000 bit/s, but it SHOULD stay below 30 seconds. We first had 4000 bit/s here, like RFC 2974. With 40 streams that was one announcement in 20 to 40 seconds, and a console drops a stream after about 40 seconds without one *(one console)*.
- The message identifier hash MUST NOT be zero and MUST change whenever the description changes.
- When a stream ends, the talker MUST send a deletion message containing the `o=` line. It SHOULD repeat it three times.

### Reading: tolerant

- Listeners MUST accept `application/sdp` followed by a zero byte, CR LF, LF, or nothing, and MUST accept a missing field if the text starts with `v=0`. One driver was seen on the network using CR LF.
- Listeners MUST accept lines ending in CR LF or LF.
- Listeners MUST identify an announcement by its originating source **and** its hash. The same driver was seen, on one computer, announcing the constant hash 0x1234.
- Listeners SHOULD NOT offer streams whose audio address is 239.255.255.255. That address was seen as a placeholder without audio.
- A stream not announced for 60 seconds SHOULD be shown as "not seen recently". It SHOULD be removed after ten times its observed interval or one hour, whichever is longer.
- **Neither a timeout nor a deletion message may stop a stream that is playing.** Deletions are not authenticated, anyone can send them.
- Everything in an announcement is untrusted: limit length and number, and show names as plain text.

### By hand

- Every listener MUST let the user enter address, port, format and channel count.
- Every talker SHOULD let the user copy the full description as text. Dante Controller 4.17 and later can import it.

### The description

```
v=0
o=- 1234567890 3999000001 IN IP4 192.0.2.10
s=Monitor mix
c=IN IP4 239.69.10.1/1
t=0 0
m=audio 5004 RTP/AVP 98
a=rtpmap:98 L24/48000/2
a=ptime:1
a=ts-refclk:localmac=00-00-5E-00-53-01
a=mediaclk:sender
a=recvonly
```

- This example is class F. The same stream as [class S](examples/stereo-class-s.sdp) differs only in the two lines about the clock. A class F talker SHOULD write `ts-refclk:localmac` with the hardware address of its network port, as VSF TR-10-1 (IPMX) requires. It MAY write `ts-refclk:local` (RFC 7273) if it does not want to publish that address. Do not expect a device to list such a stream: one that named `localmac`, `local` or `private` was ignored, and the same announcement with a PTP clock was listed within 10 seconds *(one console)*.
- A class S talker MUST write `a=ts-refclk:ptp=IEEE1588-2008:<grandmaster>:<domain>` and `a=mediaclk:direct=<offset>`.
- The name of a clock is complete only with all its parts: `ptp=IEEE1588-2008:`, eight bytes in hexadecimal joined by dashes, a colon, and a domain from 0 to 127. A driver was seen writing a dash instead of the first colon. A talker MUST NOT pass on an incomplete name.
- A talker MUST NOT name a clock it does not follow. It MUST take the name from the clock itself, or from the announcement of exactly the stream it follows, never from any other announcement it happens to hear.
- A talker that follows a stream MUST write the `mediaclk` offset of that stream. A talker that follows PTP directly writes the offset between its timestamps and the network clock, normally 0.
- When a talker gains a clock, it SHOULD announce that within 2 seconds, because some devices list it only then. When it loses the clock, it runs on at the last speed, and it MAY go on naming the clock for up to 10 seconds. A short gap should not make devices drop the stream.
- Listeners MUST accept any offset and MUST NOT reject a description because `ptime`, `ts-refclk`, `mediaclk` or `recvonly` is missing.
- The name and the session number (first number after `o=-`) MUST stay the same after a restart, so that a device can find a stored stream again. The second number MUST increase with every change, also across restarts.

## 5. Connecting

Multicast has no handshake. A listener joins the group and packets arrive. Listeners MUST support IGMPv2 and MAY support IGMPv3. They MUST join only on the network interfaces the user chose.

A talker cannot know who listens. A console showed one listener while two devices were listening *(one console)*. So a talker MUST NOT tell the user that somebody receives the stream, only that it is being sent.

Listeners MUST show which of these is true:

1. No packets arrive.
2. Packets arrive, but they are silent.
3. Packets arrive in a format this listener cannot play.
4. Audio is playing.

A listener SHOULD play again within 3 seconds after a cable is back or a talker has restarted, without any action. A new SSRC means a restarted talker: fade in again.

AES67 uses SIP for unicast streams. This profile does not use SIP.

## 6. Timing

- Listeners MUST be able to buffer at least 3 ms and SHOULD be able to buffer 20 ms. *(secondary)* The current delay MUST be visible and SHOULD be adjustable.
- Talkers MUST keep the variation of their sending times below 17 ms and SHOULD keep it below 1 ms. *(secondary)* On a busy computer this is the hardest rule in this document. Measure it while other audio software is running.
- Class F talkers SHOULD send RTCP sender reports about every 10 ms to the next higher port, as VSF TR-10-1 (IPMX) requires. Class S talkers MAY. Listeners MUST work without them, because AES67 devices usually send none.

## 7. Clocks

- **Listening without a network clock.** A listener MUST be able to play a stream by following the rate of its packets.
- **Class S** talkers follow the network clock, PTPv2 (IEEE 1588-2008), in one of two ways:
  - **Directly.** Domain 0 is the default and MUST be configurable. If several clocks announce themselves, the talker MUST follow the best one by the rules of IEEE 1588, not the last one heard. Listening is enough: without delay requests the timestamps are late by the way through the network, far below 1 ms on a cable. *(untested)*
  - **Through a stream** whose announcement names a PTP clock, by following the rate and the timestamps of its packets. The buffer of a console stayed within 1.3 ms for 110 minutes that way *(one console)*.
- **Changing the clock.** When a talker takes a clock, changes it or loses it, there MUST NOT be a click: fade out, take the new timestamps, fade in. Without a clock it SHOULD go on sending and tell the user, instead of falling silent.
- **Never lead by surprise.** Software MUST NOT become the network clock leader unless the user turned that on.
- **No circles.** If device A follows the rate of a stream from device B, B must not follow a stream from A. How a device can recognise this from the announcement is an open question.

## 8. Phones and tablets

This section is outside AES67. Multicast audio is not reliable on Wi-Fi, so a monitor gets its own unicast stream. The existing app uses a private packet format; this section describes the goal.

- The host announces itself with DNS-SD.
- The monitor asks for a mix, and the host answers with RTP.
- Both sides send a sign of life every second. After 3 seconds of silence the connection has ended.
- A monitor MUST NOT start playing through a loudspeaker or a different output by itself, for example when headphones are unplugged.

## 9. Ears first

In-ear monitoring puts hearing at risk. Every product that plays into headphones:

- MUST start and resume with a fade,
- MUST limit its output,
- MUST NOT apply an old stored level that makes the sound suddenly louder,
- SHOULD let the user mute or turn down at any time, even when other controls are locked,
- MUST NOT open an output because a stream was set to start by itself (section 3).

## 10. Security

AES67 has no encryption and no authentication. Anyone on the network can listen, send and announce. Use a separate network for audio. This profile does not change that.

## 11. Open questions

1. Do consoles accept streams from outside their own address range? One does (section 3). Others are not tried.
2. Which lines must a description contain so that Dante Controller lists it?
3. How does a talker state that it follows another stream, so that circles can be avoided?
4. Which packet format do phones use, and can it be plain RTP?
5. AES67-2023 extended the multicast range. To which limits?
6. Which rules repeat or contradict the text of AES67? The authors have not read the standard itself yet, only public guides. This must happen before version 1.0.
7. A talker can take its timing from the RTP timestamps of a stream that is itself locked to PTP, without speaking PTP. Its timestamps are then late by the network delay. Draft 0.2 calls this class S, because one console accepts it. Is that also true for others?
8. Do the RTP timestamps of consoles follow their PTP clock? If not, a talker that follows PTP directly and one that follows a stream carry different timestamps.
9. Does a console take up a stored stream again by itself after its own restart?
10. Does a console line up several streams with the same timestamps to the sample?

## 12. Version 1.0

Version 1.0 needs two independent implementations that pass every case in [tests](tests/README.md) with each other, with one mixing console and with one Dante device in AES67 mode, and a run of four hours without a dropout.

## References

- [RFC 2974](https://www.rfc-editor.org/rfc/rfc2974.html) SAP, [RFC 3190](https://www.rfc-editor.org/rfc/rfc3190.html) L24, [RFC 3550](https://www.rfc-editor.org/rfc/rfc3550.html) RTP, [RFC 3551](https://www.rfc-editor.org/rfc/rfc3551.html) payload types, [RFC 7273](https://www.rfc-editor.org/rfc/rfc7273.html) clocks in SDP, [RFC 8866](https://www.rfc-editor.org/rfc/rfc8866.html) SDP
- [AES67 Practical Guide](https://ravenna-network.com/wp-content/uploads/2020/02/AES67-Practical-Guide-1.pdf)
- [Audinate: ST 2110-30 and AES67, January 2026](https://www.getdante.com/resources/catalog/dante-support-for-st-2110-30-aes67-whats-new-and-whats-supported-2026) and [Dante Controller: RTP Config](https://dev.audinate.com/GA/dante-controller/userguide/webhelp/content/rtp_config_tab.htm)
- [VSF TR-10-1](https://static.vsf.tv/download/technical_recommendations/VSF_TR-10-1_2024-02-23.pdf), system timing in IPMX, with and without a network clock
- [IPMX PCM profile](https://ipmx.io/technical-information/IPMX-PCM-Digital-Audio-Profile-Requirements/current), the closest relative of this document
