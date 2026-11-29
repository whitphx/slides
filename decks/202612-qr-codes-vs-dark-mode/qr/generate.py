"""Generate every QR code image the deck shows, into ../public/qr/.

Run from this directory:  UV_NO_CONFIG=1 uv run generate.py
"""

from pathlib import Path

import pyqrcode
import qrcode
import segno
from qrcode.image.svg import SvgPathFillImage, SvgPathImage

from config import (
    CHECKIN_DEMO_URL,
    DIAGRAM_URL,
    QUIET_ZONE,
    SLIDE_BG,
    SLIDES_URL,
)

OUT = Path(__file__).resolve().parent.parent / "public" / "qr"


def qr_matrix(data: str) -> list[list[bool]]:
    """The symbol's modules (True = dark), without any quiet zone."""
    qr = qrcode.QRCode(border=0, error_correction=qrcode.constants.ERROR_CORRECT_M)
    qr.add_data(data)
    qr.make(fit=True)
    return qr.get_matrix()


def run_rects(matrix: list[list[bool]], *, dark: bool, offset: int) -> str:
    """SVG path data covering the dark (or light) modules, merged into horizontal runs.

    Every edge sits on an integer coordinate of a module-unit viewBox, so with
    shape-rendering="crispEdges" nothing is antialiased or rounded.
    """
    parts = []
    for y, row in enumerate(matrix):
        x = 0
        while x < len(row):
            if row[x] == dark:
                start = x
                while x < len(row) and row[x] == dark:
                    x += 1
                parts.append(f"M{start + offset} {y + offset}h{x - start}v1h-{x - start}z")
            else:
                x += 1
    return "".join(parts)


def qr_svg(
    matrix: list[list[bool]],
    *,
    border: int,
    dark_color: str,
    light_color: str,
    quiet_zone_color: str | None,
) -> str:
    """A QR code as SVG, sized in modules: (N + 2*border) x (N + 2*border).

    The light modules are always drawn explicitly. The quiet zone is drawn in
    `quiet_zone_color`, or left out when it is None (or the border is 0).
    """
    n = len(matrix)
    size = n + 2 * border
    zone = (
        f'<rect width="{size}" height="{size}" fill="{quiet_zone_color}"/>'
        if quiet_zone_color and border
        else ""
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" '
        f'shape-rendering="crispEdges">'
        f"{zone}"
        f'<path fill="{light_color}" d="{run_rects(matrix, dark=False, offset=border)}"/>'
        f'<path fill="{dark_color}" d="{run_rects(matrix, dark=True, offset=border)}"/>'
        f"</svg>\n"
    )


def quiet_zone_diagram(matrix: list[list[bool]]) -> str:
    """The QR code with its quiet zone tinted and gridded, plus two 4-module rulers.

    Coordinates are in modules; the symbol's top-left corner (including the quiet
    zone) is at (0, 0). The canvas extends 5 modules up and left for the rulers and their labels.
    """
    n = len(matrix)
    b = QUIET_ZONE
    size = n + 2 * b
    pad = 5
    grid = []
    for i in range(size + 1):
        grid.append(f"M{i} 0V{size}" if i <= b or i >= n + b else f"M{i} 0V{b}M{i} {n + b}V{size}")
        grid.append(f"M0 {i}H{size}" if i <= b or i >= n + b else f"M0 {i}H{b}M{n + b} {i}H{size}")
    zone = f"M0 0H{size}V{size}H0Z M{b} {b}V{n + b}H{n + b}V{b}Z"
    ruler_h = f"M0 -1.2H{b}M0 -1.8V-0.6" + "".join(f"M{i} -1.6V-0.8" for i in range(1, b)) + f"M{b} -1.8V-0.6"
    ruler_v = f"M-1.2 0V{b}M-1.8 0H-0.6" + "".join(f"M-1.6 {i}H-0.8" for i in range(1, b)) + f"M-1.8 {b}H-0.6"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-pad} {-pad} {size + pad} {size + pad}" '
        f'shape-rendering="crispEdges">'
        f'<rect width="{size}" height="{size}" fill="#ffffff"/>'
        f'<path fill="#000000" d="{run_rects(matrix, dark=True, offset=b)}"/>'
        f'<path fill="#f59e0b" fill-opacity="0.28" fill-rule="evenodd" d="{zone}"/>'
        f'<path stroke="#b45309" stroke-opacity="0.55" stroke-width="0.08" fill="none" d="{"".join(grid)}"/>'
        # One module of the top-left finder pattern, outlined, to show the unit.
        f'<rect x="{b}" y="{b}" width="1" height="1" fill="none" stroke="#ef4444" stroke-width="0.2" '
        f'shape-rendering="geometricPrecision"/>'
        f'<path stroke="#fbbf24" stroke-width="0.16" fill="none" shape-rendering="geometricPrecision" '
        f'd="{ruler_h}{ruler_v}"/>'
        f"</svg>\n"
    )


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)

    # Slides 1 and 8: one matrix, one geometry, two quiet-zone colours.
    slides = qr_matrix(SLIDES_URL)
    for name, zone_color in [("slides-no-quiet-zone.svg", SLIDE_BG), ("slides-quiet-zone.svg", "#ffffff")]:
        (OUT / name).write_text(
            qr_svg(
                slides,
                border=QUIET_ZONE,
                dark_color=SLIDE_BG,
                light_color="#ffffff",
                quiet_zone_color=zone_color,
            )
        )

    # Slides 3 and 5: the check-in reproduction, before (no margin) and after (4-module white margin).
    checkin = qr_matrix(CHECKIN_DEMO_URL)
    (OUT / "checkin-no-margin.svg").write_text(
        qr_svg(checkin, border=0, dark_color="#000000", light_color="#ffffff", quiet_zone_color=None)
    )
    (OUT / "checkin-with-margin.svg").write_text(
        qr_svg(checkin, border=QUIET_ZONE, dark_color="#000000", light_color="#ffffff", quiet_zone_color="#ffffff")
    )

    # Slide 4: the annotated quiet-zone diagram.
    (OUT / "quiet-zone-diagram.svg").write_text(quiet_zone_diagram(qr_matrix(DIAGRAM_URL)))

    # Slide 6: each library's own output, with its default quiet zone (nothing border-related is passed).
    qrcode.make(SLIDES_URL).save(OUT / "lib-qrcode.png")
    segno.make_qr(SLIDES_URL).save(OUT / "lib-segno.png")
    pyqrcode.create(SLIDES_URL).png(str(OUT / "lib-pyqrcode.png"))

    # Slide 7: the two SVG image factories of the `qrcode` library, exactly as the slide's code calls them.
    qrcode.make(SLIDES_URL, image_factory=SvgPathImage).save(OUT / "svg-path-image.svg")
    qrcode.make(SLIDES_URL, image_factory=SvgPathFillImage).save(OUT / "svg-path-fill-image.svg")

    for path in sorted(OUT.iterdir()):
        print(path.relative_to(OUT.parent.parent))


if __name__ == "__main__":
    main()
