# qr/

Generates every QR code image the deck shows, and checks the claims the deck makes about them.

| File | What it does |
| --- | --- |
| `config.py` | **The one place to change the slides URL** (`SLIDES_URL`), plus the colours shared with the slides. |
| `generate.py` | Writes all images to `../public/qr/`. |
| `verify.py` | Measures each library's default quiet zone, decodes the images, and writes `RESULTS.md`. |
| `screenshot.mjs` | Screenshots each QR code in the built deck, for `verify.py` to decode. |
| `RESULTS.md` | The latest verification output. Not edited by hand. |

## Run

From the deck directory (`decks/202612-qr-codes-vs-dark-mode/`):

```sh
pnpm qr:generate                 # regenerate public/qr/*
pnpm build                       # build the deck with the default base "/"
node qr/screenshot.mjs           # screenshot the built deck into qr/screenshots/
pnpm qr:verify screenshots/      # decode everything, rewrite qr/RESULTS.md
```

`UV_NO_CONFIG=1` (already in the `pnpm` scripts) makes `uv` resolve against public PyPI rather than a machine-level mirror. After re-locking, check `grep -c pypi.org uv.lock` is non-zero.

## The images

| File | Slide | How it is made |
| --- | --- | --- |
| `slides-no-quiet-zone.svg` | 1 | `SLIDES_URL`, 33 x 33 modules, 4-module quiet zone painted in the slide colour `#121212`. Dark modules are `#121212` too, so the edge of the code merges with the slide. |
| `slides-quiet-zone.svg` | 8 | The same matrix, size and module colours. Only the quiet zone is white. |
| `checkin-no-margin.svg`, `checkin-with-margin.svg` | 3, 5 | A placeholder check-in URL, without and with a 4-module white margin. A reproduction, not taken from connpass. The layout loosely follows connpass's ticket page (in English, no branding). connpass's page after the fix draws an inline SVG with a white `<rect>` and a 4-module quiet zone; what exactly the fix changed is not known. |
| `quiet-zone-diagram.svg` | 4 | The DENSO WAVE URL, with the quiet zone tinted and gridded, and 4-module rulers. |
| `lib-qrcode.png`, `lib-segno.png`, `lib-pyqrcode.png` | 6 | Each library's PNG output with its default settings. |
| `svg-path-image.svg`, `svg-path-fill-image.svg` | 7 | `qrcode.make(url, image_factory=SvgPathImage / SvgPathFillImage)`, saved unmodified. |

The hand-drawn SVGs (`slides-*`, `checkin-*`, `quiet-zone-diagram`) use a module-unit `viewBox` with `shape-rendering="crispEdges"`: square modules, edges on whole-number coordinates, no rounding or decoration. The slides show the PNGs with `image-rendering: pixelated`, so no interpolation blurs the modules when they are scaled up.

Slides 1 and 8 render the same component (`components/TodaysSlides.vue`) with only the image swapped. A pixel diff of the two slides at 1280 x 720 in Chromium found differences only inside the QR code's own box.

## Library defaults: sources

Measured results are in `RESULTS.md`. The defaults in the source code (versions in `RESULTS.md`):

- **qrcode** ([lincolnloop/python-qrcode](https://github.com/lincolnloop/python-qrcode)): `QRCode.__init__(..., border=4, ...)` in `qrcode/main.py`, with the comment "Spec says border should be at least four boxes wide". `qrcode.make()` passes its keyword arguments to `QRCode`.
- **segno** ([heuer/segno](https://github.com/heuer/segno)): `border=None` means the default quiet zone, "4 for QR Codes, 2 for Micro QR Codes" (`QRCode.symbol_size` docstring, `segno/__init__.py`). `segno.make()` may choose a Micro QR code for short content. The deck uses `segno.make_qr()`, which is `make(..., micro=False)`.
- **PyQRCode** ([mnooner256/pyqrcode](https://github.com/mnooner256/pyqrcode)): `QRCode.png(..., quiet_zone=4)` and the other writers (`svg`, `eps`, `xbm`, …) all default `quiet_zone=4` in `pyqrcode/__init__.py`. PNG output needs `pypng`.
- **qrcode SVG factories**: in `qrcode/image/svg.py`, `SvgPathFillImage` sets `background = "white"`; `SvgPathImage` has no background, so it draws only the dark modules.

## The specification

- ISO/IEC 18004, *Information technology — Automatic identification and data capture techniques — QR Code bar code symbology specification*. A regular QR code needs a quiet zone of at least 4 modules on all four sides; Micro QR codes need 2.
- DENSO WAVE (the inventor of QR Code): <https://www.qrcode.com/en/howto/code.html>.

These pages could not be fetched from the machine that built the deck (the hosts were not reachable), so the links were not re-checked. Check them before the talk. The 4-module and 2-module figures also appear in the qrcode and segno sources above.

## Caveats

- The decode tests use two decoders (OpenCV `QRCodeDetector`, zxing-cpp) on clean digital images. Phone camera apps use other decoders, and they see a photo of a projected screen. Their results can differ in either direction. Do not read `RESULTS.md` as a promise about any particular phone.
- One example: OpenCV *did* decode the `SvgPathImage` code on the dark background (black on `#121212`), and zxing-cpp did not. Low contrast makes a code hard to read; it does not make it unreadable for every decoder. The deck says "a similar problem", not "unreadable".
