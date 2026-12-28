# Icon

A network cable that becomes a sound wave. It is the same on every system, and it has the colors of [tonewire.org](https://tonewire.org/).

| File | For |
|---|---|
| `icon.svg` | 40 pixels and more |
| `icon-small.svg` | 32 pixels and less: the same course, wider, without dots and shadow. It lies exactly on the grid of 16 pixels |
| `Tonewire.ico` | Windows, 16 to 256 pixels |
| `png/` | Everything else |

| Color | Value |
|---|---|
| Plate | `#ff6238` |
| Cable | `#1d0d0a` |
| Dots | `#ffd447` |
| Shadow | `#a92f12` |

Do not draw it anew, recolor it or change only one size. To change it, edit both SVG files and run:

```sh
swift render-icon.swift . <output folder>
```

This needs a Mac. It also writes `Tonewire.iconset` for macOS, where Apple wants an empty margin around the plate. Then copy the files into the programs.
