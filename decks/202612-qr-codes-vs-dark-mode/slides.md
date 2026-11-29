---
theme: ../../themes/triangle
title: "QR Codes vs. Dark Mode"
colorSchema: dark
drawings:
  persist: false
mdc: true
themeConfig:
  primary: '#fbbf24'
defaults:
  transition: slide-left
transition: fade-out
addons:
  - fancy-arrow
  - slidev-addon-review-annotations
layout: default
plainBackground: true
---

<TodaysSlides />

<!--
You can find today's slides here. Please take out your phone and scan this QR code.

[Wait a few seconds.]

Is it working?

For most of you, probably not. And that's right: this QR code should NOT scan properly.
If your phone could read it, your phone is very forgiving.

That's what my talk is about.
-->

---
layout: cover
---

<h1 text-6xl leading-18>
QR Codes vs. Dark Mode
</h1>

<div text-3xl op80 italic>
A little adventure into QR code generation
</div>

<div mt-12 text-xl op70>
Yuichi (@whitphx)
</div>

<!--
Today, I want to give a quick talk about a problem you may run into when you work with QR codes and dark mode.
-->

---
plainBackground: true
---

# Dark mode broke my QR code.

<div flex justify-center items-start gap-16 mt-4>

<div flex="~ col" items-center gap-3>
<CheckinPage />
<div text-5>☀️ <b>Light mode</b></div>
</div>

<div v-click="1" flex="~ col" items-center gap-3 data-id="dark-page">
<CheckinPage dark />
<div text-5>🌙 <b>Dark mode</b> <span op70>(Chrome Auto Dark Mode)</span></div>
</div>

</div>

<div v-click="1">
<div data-id="edge-note" absolute top-9 right-8 px-3 py-1 rounded-lg border="~ red-400/70" bg-black text-5 text-red-300>
The edges blend into the page
</div>
<FancyArrow from="[data-id=edge-note] @ bottom" to="[data-id=dark-page] img @ (100%, 8%)" color="#f87171" arc="0.25" />
</div>

<div v-click="2" absolute bottom-15 inset-x-0 text-center text-6>
connpass has no dark mode. <b text-amber-400>The browser</b> turned it on.
</div>

<div absolute bottom-5 inset-x-14 flex justify-between items-end>
<div text-5><b>connpass</b> <span op70>· an event management platform in Japan</span></div>
<div text-4 op50>Reproduction, not a screenshot</div>
</div>

<!--
When I signed up for an event on connpass, a famous event registration platform in Japan, I got a QR code like this for the check-in.

[click]
I use Chrome's Auto Dark Mode. It is an experimental flag that forces every website into dark mode. One day, I noticed that the QR code for event check-in was no longer readable.

The black squares at the edge of the code blend into the dark page.
The image has no white border of its own. In light mode, the white page did that job.

[click]
Note that the platform itself has no dark mode. The browser turned it on.
On the web, the browser can do this even when the site does not support dark mode.

Why does the background color matter?
-->

---
plainBackground: true
---

<div grid="~ cols-[auto_1fr]" gap-10 items-center h-full>

<div relative w-115 h-115>
<img src="/qr/quiet-zone-diagram.svg" w-full h-full alt="A QR code with its 4-module quiet zone highlighted">
<div class="ruler-label" style="left: 18.4%; top: 5.3%">4</div>
<div class="ruler-label" style="left: 5.3%; top: 18.4%">4</div>
</div>

<div>

# The Quiet Zone

<div text-7 font-bold leading-normal mt-6>
At least <span text-amber-400>4 modules</span><br>
on all four sides.
</div>

<div mt-8 text-5 flex="~ col" gap-2>
<div><span class="swatch module" /> = 1 module</div>
<div><span class="swatch zone" /> = quiet zone <span op70>(light)</span></div>
</div>

<div mt-10 text-4 op70 leading-relaxed>
📖 ISO/IEC 18004 (QR Code specification)<br>
🔗 DENSO WAVE: <a href="https://www.qrcode.com/en/howto/code.html">qrcode.com/en/howto/code.html</a>
</div>

</div>

</div>

<style>
.ruler-label {
  position: absolute;
  transform: translate(-50%, -50%);
  font-size: 24px;
  font-weight: 700;
  line-height: 1;
  color: #fbbf24;
}
.swatch {
  display: inline-block;
  width: 1em;
  height: 1em;
  vertical-align: -0.15em;
  margin-right: 0.3em;
}
.swatch.module {
  border: 3px solid #ef4444;
}
.swatch.zone {
  background: #f8d9a0;
  border: 1px solid #b45309;
}
</style>

<!--
It turned out that the QR code specification requires an empty margin around the code, and it's called the quiet zone.

Look at the red square. That's one module, the smallest black or white square of the code.

According to the specification, a regular QR code needs a quiet zone of at least four modules on every side.
And it has to be light, like the white modules. A scanner uses this light frame to find where the code starts and ends.

The specification is ISO/IEC 18004, and DENSO WAVE, the company that invented QR codes, explains it on their website too.

The empty space is not just decoration. It's part of the specification!
-->

---
plainBackground: true
---

# Bug reported. Bug fixed.

<div flex justify-center items-center gap-5>

<div flex="~ col" items-center gap-3>
<CheckinPage dark />
<div text-5>❌ <b>Before</b></div>
</div>

<div w-50 flex="~ col" items-center gap-2 -mt-10>
<div text-4 op80>📨 My request:</div>
<div class="request" font-mono text-4>color-scheme:<br>only light</div>
<div text-5xl op60>→</div>
</div>

<div v-click flex="~ col" items-center gap-3>
<CheckinPage dark margin />
<div text-5>✅ <b>After</b></div>
</div>

</div>

<div v-click absolute bottom-6 inset-x-0 text-center text-8 font-bold>
Thanks, connpass! 🙏
</div>

<div absolute top-12 right-14 text-4 op50>Reproduction, not a screenshot</div>

<style>
.request {
  padding: 8px 12px;
  border-radius: 8px;
  border: 1px solid #fbbf24;
  color: #fde68a;
  line-height: 1.4;
}
</style>

<!--
So I reported this to the platform through their contact form.
I asked them to set one CSS property on the QR code: `color-scheme: only light`.
It tells Chrome's Auto Dark Mode to leave that element in light mode.
Because the browser can turn on dark mode by itself, a site needs to protect its QR codes like this.

[click]
They confirmed the problem, and about three weeks later, they fixed it!
Today, their QR code has a white quiet zone, four modules wide.

[click]
End of story.

Well... since we're at a Python event, I had another question.
-->

---
plainBackground: true
---

# What about Python?

<div text-6 op80 -mt-2>Do Python libraries follow the specification?</div>

<div grid="~ cols-3" gap-8 mt-5 text-center>

<div flex="~ col" items-center gap-2>
<div text-6 font-bold font-mono>qrcode</div>
<img src="/qr/lib-qrcode.png" class="lib-qr" alt="QR code generated by qrcode with its default settings" data-qr-test>
<code text-4>qrcode.make(url)</code>
<div v-click="1" text-6 mt-1>Quiet zone: <b text-amber-400>4</b> ✅</div>
</div>

<div flex="~ col" items-center gap-2>
<div text-6 font-bold font-mono>segno</div>
<img src="/qr/lib-segno.png" class="lib-qr" alt="QR code generated by segno with its default settings" data-qr-test>
<code text-4>segno.make_qr(url)</code>
<div v-click="1" text-6 mt-1>Quiet zone: <b text-amber-400>4</b> ✅</div>
</div>

<div flex="~ col" items-center gap-2>
<div text-6 font-bold font-mono>PyQRCode</div>
<img src="/qr/lib-pyqrcode.png" class="lib-qr" alt="QR code generated by PyQRCode with its default settings" data-qr-test>
<code text-4>pyqrcode.create(url)</code>
<div v-click="1" text-6 mt-1>Quiet zone: <b text-amber-400>4</b> ✅</div>
</div>

</div>

<div v-click="2" absolute bottom-3 inset-x-0 text-center text-10 font-bold>
All good! 🎉
</div>

<style>
.lib-qr {
  width: 168px;
  height: 168px;
  image-rendering: pixelated;
}
</style>

<!--
I checked three Python libraries for generating QR codes: `qrcode`, `segno` and `PyQRCode`.
These are all generated with the default settings.

[click]
And... they all get it right by default. Four modules on every side.

[click]
Great! Now I have nothing to talk about.

Or do I?
-->

---
plainBackground: true
---

# One more thing: SVG

<div grid="~ cols-[auto_1fr]" gap-8 items-center mt-2>

<div class="svg-code">

```python
import qrcode
from qrcode.image.svg import (
    SvgPathImage,
    SvgPathFillImage,
)

qrcode.make(
    url, image_factory=SvgPathImage
)

qrcode.make(
    url, image_factory=SvgPathFillImage
)
```

</div>

<div>
<div :class="['stage', { dark: $clicks >= 1 }]">
<div flex="~ col" items-center gap-2>
<img src="/qr/svg-path-image.svg" class="svg-qr" alt="SVG QR code from SvgPathImage" data-qr-test>
<code text-4>SvgPathImage</code>
<div text-4>Transparent background</div>
</div>
<div flex="~ col" items-center gap-2>
<img src="/qr/svg-path-fill-image.svg" class="svg-qr" alt="SVG QR code from SvgPathFillImage" data-qr-test>
<code text-4>SvgPathFillImage</code>
<div text-4>White background</div>
</div>
</div>
<div v-click="1" text-5 mt-3 text-center class="see-through">
⚠️ See-through: quiet zone <b>and</b> light modules
</div>
</div>

</div>

<div v-click="2" absolute bottom-5 inset-x-0 text-center text-8 font-bold>
A quiet zone needs more than just space.
</div>

<style>
.svg-code {
  --slidev-code-font-size: 16px;
}
.stage {
  display: flex;
  gap: 28px;
  justify-content: center;
  padding: 24px 20px 18px;
  border-radius: 12px;
  background: #ffffff;
  color: #1f2937;
  transition: background 0.8s ease, color 0.8s ease;
}
.stage.dark {
  /* SLIDE_BG in qr/config.py */
  background: #121212;
  color: #e5e7eb;
  box-shadow: 0 0 0 1px #4b5563;
}
.stage code {
  background: transparent !important;
  color: inherit;
}
.svg-qr {
  width: 164px;
  height: 164px;
}
.stage > div {
  width: 200px;
}
.see-through {
  color: #fca5a5;
}
</style>

<!--
There's still a small trap when generating SVG images.
In `qrcode`, you choose the output format with the `image_factory` argument. For SVG, there are two options like these.

Both of these have a four-module quiet zone. But the first one has a transparent background.

[click]
Put it on a dark background, and we're back to a similar problem: the quiet zone disappears into the dark background, just like on the check-in page.
And it's not only the quiet zone. The light modules inside the code are transparent, too. So we only have black squares on a dark background, with very low contrast.

[click]
So, a quiet zone needs more than just space. It must be light.

Fortunately, the library also provides an image factory that fills the background with white: `SvgPathFillImage`.
-->

---
layout: default
plainBackground: true
---

<TodaysSlides fixed />

<!--
This is the same QR code as the first slide. The only change: the quiet zone is now white.

So, shall we try that again?

[Wait for the audience to scan the QR code.]

Thank you!
-->
