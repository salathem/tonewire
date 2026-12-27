# How the parts fit together

Draft. Describes the plan, not existing software.

Both apps do the same few things and nothing more: find a stream, connect it, send your own, and show what is wrong. No mixer, no account.

```
network ──► finder ───► list of streams ──► window
        ──► receiver ─► clock ──► sound card ──► any audio program
        ◄── sender ◄─── clock ◄── sound card ◄── any audio program
```

| Part | What it does | Rules |
|---|---|---|
| Finder | Reads announcements, tolerates known mistakes, accepts entries by hand | Section 4 |
| Receiver | Checks packets, orders them, fills gaps with silence, reports one of four states | Sections 2, 5, 6 |
| Sender | Checks that the address is free, sends on time, announces and signs off | Sections 3, 4, 6 |
| Clock | Follows the stream or the network clock, never leads by surprise | Section 7 |
| Sound card | Makes the streams visible to other programs | |
| Window | One list, plain sentences | Section 5 |

## Two implementations on purpose

The macOS app and the Windows app share **no code**, only the rules and the tests. If they understand each other from the text alone, the text is good. A shared core can come later.

## Rules for the code

- The real-time path takes no locks, allocates no memory and calls nothing that can wait.
- Everything that comes from the network is untrusted.
- Parts that only calculate (packets, announcements, clock) use no operating system features, so they can be tested anywhere.
- Sending starts by itself only for a stream where the user has chosen that. Nothing else starts with it.
- No dependency without a reason, and none under a copyleft license.
