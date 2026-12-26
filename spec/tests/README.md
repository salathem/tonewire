# Tests

Draft list. The test tool does not exist yet. Until then the cases can be run by hand.

Use independent tools where they exist: [SDPoker](https://github.com/AMWA-TV/sdpoker) for stream descriptions and [rtp-monitor](https://github.com/holoplot/rtp-monitor) as a second opinion on packets and losses.

| Nr | Case | Expected |
|---|---|---|
| **Finding** | | |
| 1 | Announcement with a zero byte, CR LF, LF, nothing, or no payload type field | Stream is listed in all five cases |
| 2 | Description with audio address 239.255.255.255 | Not listed |
| 3 | Two sources with the same hash | Both listed |
| 4 | Announcement repeated only every 5 minutes | Stays in the list |
| 5 | Forged deletion while the stream plays | Audio continues |
| 6 | 3000 damaged announcements | No crash, valid streams stay listed |
| **Audio** | | |
| 7 | L24 and L16, 1 to 8 channels, 48 kHz, 1 ms | Every channel in the right place |
| 8 | Payload type differs from the announcement | Plays after the checks in section 2, or stays silent |
| 9 | L16 packets on a stream announced as L24 | Silence, never noise |
| 10 | 1 % of packets lost, 1 % swapped | No clicks, losses are counted |
| 11 | Packet for another address on the same port | Ignored |
| **Time** | | |
| 12 | Talker clock 50 ppm too fast, then too slow, 1 hour each | No dropouts |
| 13 | Talker disappears and returns with a new SSRC | Audio within 3 seconds, with a fade |
| 14 | All packets 300 ms late, then at once | Audio returns, delay goes back to normal |
| 15 | No network clock at all | Audio plays |
| **Sending** | | |
| 16 | Address already in use | Talker does not start and says why |
| 17 | Restart of the talker | Same name and session number, higher version |
| 18 | Sending while another audio program runs under load, 1 hour | Time variation below 17 ms, report the worst value |
| **Ears** | | |
| 19 | Start, stop, reconnect at full level | Always a fade, never above the limit |
| 20 | Headphones unplugged on a phone | Silence until the user confirms |
