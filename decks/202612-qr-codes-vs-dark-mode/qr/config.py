"""The one place to configure what the deck's QR codes encode and how they are drawn."""

# The URL of the deployed deck. Every deck in this repo is served at
# https://slides.whitphx.info/<deck directory name>/ (see scripts/build.sh and worker.js),
# so this is where this deck will live once it is merged. Change it here and re-run
# `uv run generate.py` if the deck is hosted elsewhere.
SLIDES_URL = "https://slides.whitphx.info/202612-qr-codes-vs-dark-mode/"

# What the connpass reproduction encodes. A placeholder: it is a reproduction, not the real ticket.
CHECKIN_DEMO_URL = "https://example.com/check-in/demo"

# What the quiet-zone diagram encodes: the DENSO WAVE page it cites.
DIAGRAM_URL = "https://www.qrcode.com/en/"

# The background of the dark slides. The opening QR code draws its dark modules and its
# quiet zone in exactly this colour, so the code's outer edge disappears into the slide.
SLIDE_BG = "#121212"

# An approximation of the dark background that a forced dark mode (such as Chrome's Auto Dark Mode) paints over a white page.
DARK_PAGE_BG = "#181a1b"

QUIET_ZONE = 4  # modules, for regular QR codes (ISO/IEC 18004)
