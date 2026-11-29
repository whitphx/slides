# QR Codes vs. Dark Mode — plan

**Status:** built. The arc and slide list come from the author's own brief, so the usual approval gate was skipped. Event name and date not yet known; the `202612` prefix is a placeholder.

5-minute lightning talk, Python community event, English. Dark theme (`colorSchema: dark`).

## Arc

1. **A mystery the audience lives through**: a "Today's slides" QR code that their phones fail to read.
2. **The real story**: connpass check-in QR code + forced dark mode → black modules melt into the dark page.
3. **The answer**: the quiet zone, ≥ 4 modules on every side (ISO/IEC 18004).
4. **Resolution, part 1**: reported → connpass fixed it.
5. **The Python angle**: `qrcode`, `segno`, `PyQRCode` all default to 4 modules. All good…
6. **…except SVG**: `qrcode`'s `SvgPathImage` keeps the 4-module space, but it is transparent (quiet zone *and* light modules). `SvgPathFillImage` fills it white.
7. **Resolution, part 2**: the opening slide again, now with a white quiet zone. Scan works.

## Slides

| # | Title | Format | Clicks |
|---|---|---|---|
| 1 | Today's slides | `TodaysSlides` (no quiet zone) | 0 |
| 2 | QR Codes vs. Dark Mode | cover | 0 |
| 3 | Dark mode broke my QR code. | two `CheckinPage` mocks, light / dark | 1 |
| 4 | The Quiet Zone | annotated diagram + references | 0 |
| 5 | Bug reported. Bug fixed. | before → after mocks, "Thanks, connpass!" | 2 |
| 6 | What about Python? | three libraries' real output, "All good!" | 2 |
| 7 | One more thing: SVG | code + two real SVGs on a stage that turns dark | 2 |
| 8 | Today's slides | `TodaysSlides fixed` | 0 |

Images and their verification: see `qr/README.md` and `qr/RESULTS.md`.
