// Screenshot every QR code of the built deck, for verify.py to decode.
//
//   pnpm build                      # from the deck directory, default base "/"
//   node qr/screenshot.mjs          # writes qr/screenshots/*.png
//   pnpm qr:verify -- screenshots/  # or: cd qr && uv run verify.py screenshots/
//
// Uses the Playwright that is installed globally, which only `require` resolves.
import fs from "node:fs";
import http from "node:http";
import { createRequire } from "node:module";
import path from "node:path";
import { fileURLToPath } from "node:url";

const { chromium } = createRequire(import.meta.url)("playwright");
const HERE = path.dirname(fileURLToPath(import.meta.url));
const DIST = path.resolve(HERE, "../dist");
const OUT = path.resolve(HERE, "screenshots");
const MARGIN = 48;

// [slide number, click state, label]
const SHOTS = [
  [1, 0, "slide1-opening"],
  [3, 1, "slide3-checkin"],
  [5, 2, "slide5-checkin"],
  [6, 2, "slide6-libraries"],
  [7, 0, "slide7-svg-on-white"],
  [7, 2, "slide7-svg-on-dark"],
  [8, 0, "slide8-closing"],
];

const TYPES = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".svg": "image/svg+xml", ".png": "image/png", ".woff2": "font/woff2" };

function serve() {
  const server = http.createServer((req, res) => {
    let file = path.join(DIST, decodeURIComponent(new URL(req.url, "http://x").pathname));
    if (!file.startsWith(DIST) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) {
      file = path.join(DIST, "index.html"); // SPA fallback for /<slide> routes
    }
    res.setHeader("content-type", TYPES[path.extname(file)] ?? "application/octet-stream");
    fs.createReadStream(file).pipe(res);
  });
  return new Promise((resolve) => server.listen(0, () => resolve(server)));
}

await (async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const server = await serve();
  const base = `http://127.0.0.1:${server.address().port}`;
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });
  for (const [slide, clicks, label] of SHOTS) {
    await page.goto(`${base}/${slide}?clicks=${clicks}`);
    await page.waitForTimeout(1500); // slide transition and the SVG stage's colour transition
    const els = await page.locator(".slidev-page:visible [data-qr-test]").all();
    let i = 0;
    for (const el of els) {
      const b = await el.boundingBox();
      if (!b) continue;
      i += 1;
      const clip = { x: b.x - MARGIN, y: b.y - MARGIN, width: b.width + 2 * MARGIN, height: b.height + 2 * MARGIN };
      await page.screenshot({ path: path.join(OUT, `${label}-${i}.png`), clip });
    }
    console.log(`${label}: ${i} QR code(s)`);
  }
  await browser.close();
  server.close();
})();
