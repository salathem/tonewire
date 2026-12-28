# The window

Both programs look the same: the same places, widths, heights, spaces, colors and words. **All sizes below count on every system.** A point is one point on the Mac and one device-independent pixel (1/96 inch) on Windows, so the window has the same size in both.

Only the style is that of the system: on Windows the modern one of Windows 11, with Segoe UI Variable, its buttons, menus, slider and rounded corners, on the Mac that of macOS. If a word gets wider in another font, it is shortened. Nothing moves because of it.

The pictures are sketches with German words, not screenshots.

| Picture | Shows |
|---|---|
| `8-channels-light.png` | Three streams come in, one of them has a problem. Somebody listens to input 3 |
| `nothing-received-dark.png` | Nothing chosen yet |
| `64-channels-dark.png` | Everything in use |

## Order

1. **Two fields next to each other, built exactly alike:** sending on the left, receiving on the right. If a program only receives, the left field stays, pale and with the reason.
2. **In each field, from top to bottom:** light and title, two lines of numbers, the channels.
3. **Below both:** the output for listening with its volume, then the clock (or what somebody is listening to) and the button for the settings.

## A channel

Always the same, for sending and receiving, with 2 and with 64 channels: level, number, headphones.

| Part | Size in points |
|---|---|
| From one channel to the next | 21 |
| Level | 9 wide, 56 high; from 16 channels on 42 high; corners 2.5 |
| Number | 9, digits of equal width |
| Headphones | button 18 × 17, corners 4, symbol 9 |
| Between these three | 3 |

- The level goes from −60 to 0 dBFS: green, yellow above −12, red above −3.
- Up to 8 channels: one row of 8 places. From 16 channels on: rows of 16.
- An input without a stream is pale (35 %), and its headphones do nothing.

## A stream

It lies as a bar above its channels, 18 high, 3 less wide than they are, corners 5. If its channels go on in the next row, so does the bar.

| Channels in this row | The bar shows |
|---|---|
| 1 | A dot |
| 2 or 3 | A dot and the name, 9.5 points, shortened |
| 4 or 5 | A tick and the name, 10.5 points |
| 6 and more | Also three dots at the end |

- A problem makes the bar orange, with a warning sign instead of the tick. The reason stands below the numbers of the field.
- The pointer over a bar shows the whole name. A click anywhere on it opens the details: whole name, address, state in words, latency (also to change it), smallest reserve, late, lost, "Copy description" for our own streams, "Remove" for others.
- The first free inputs next to each other carry a dashed bar with a plus: "Add a stream …". With 3 to 6 places it says "Stream …", with fewer only the plus. If nothing is free, it is missing.

## Numbers

| Field | First line | Second line |
|---|---|---|
| Sending | Latency | How often it was stuck, packets left out |
| Receiving | Latency, smallest reserve of all streams | Late, lost, of all streams together |

A value other than zero for stuck, left out, late or lost is orange until somebody has looked at the details.

## Spaces and colors

The window has a margin of 16, a field 12, and 12 lie between both fields. Corners of a field: 10. Titles 14 bold, numbers 10.5, everything else 12.

| | Light | Dark |
|---|---|---|
| Window | `#ffffff` | `#1f1f1f` |
| Field | `#f8f8f8` | `#292929` |
| Empty level | `#e8e8e8` | `#383838` |
| Bar, button | `#ededed` | `#3d3d3d` |
| Quiet text | `#737373` | `#9e9e9e` |

Green `#40bf61`, yellow `#ffcc33`, red `#f24d40`, orange `#f58f1f`, blue `#0a73f2`.

## Listening to a channel

You hear it only as long as you press its headphones. The button is blue then, and the line below says which one it is. No output is chosen at the beginning.

## Clicking

Everything that can be clicked is at least as large as it looks, with the word next to it. Lines that open something can be clicked over their whole width and are at least 28 high.
