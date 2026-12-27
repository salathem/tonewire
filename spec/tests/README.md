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
| **Network clock** | | |
| 21 | Two announcements in the same address range name different clocks | The talker names only the one it follows |
| 22 | An incomplete clock name in an announcement | Never passed on |
| 23 | The clock comes after the stream has started, goes, and comes back with another time | No click, and the description changes as in section 4 |
| 24 | Two clocks in the domain, the worse one is louder and later | The better one is followed |
| 25 | PTPv1, another domain, damaged messages | Ignored |
| 26 | Any of the above, recorded on the network for 10 minutes | The software has never sent a PTP message |
| **Many channels** | | |
| 27 | 16, 32 and 64 channels | Every channel in the right stream and place, the same timestamps in all streams |
| **Nobody is there** | | |
| 28 | Start without a cable, then a temporary address, then the right one, then the clock, then the console | Sends without any action, and takes the clock |
| 29 | The address is in use, and free later | Silent as long as it is in use, starts by itself after listening again |
| 30 | A stream starts by itself while other outputs were open the last time | The other outputs stay silent until somebody turns them on |
