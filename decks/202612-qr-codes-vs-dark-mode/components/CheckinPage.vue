<!--
A reproduction of an event ticket page with a check-in QR code, in light mode
or with a forced dark mode. Its layout loosely follows connpass's ticket page
(a "QR code" heading, the code, a link to the guide), in English and without
any branding. Not a screenshot of any real site, and the `margin` version only
illustrates a fixed state: it does not claim how connpass fixed it.
-->
<script setup lang="ts">
const props = defineProps<{ dark?: boolean; margin?: boolean }>();
// The image paths stay static `/qr/...` strings in the template, so the build
// rewrites them for the deploy base (Slidev's rule for files in `public/`).
</script>

<template>
  <div :class="['page', { dark: props.dark }]">
    <div class="bar">
      <span class="dot" /><span class="dot" /><span class="dot" />
    </div>
    <div class="body">
      <div class="heading">QR code <span class="sub">Check in at the venue</span></div>
      <div class="qr-wrap">
        <!-- 29 modules (+ 8 with the margin), drawn at 5 px per module. The 4-module margin (20 px) is pulled back with a negative margin, so the symbol does not move. -->
        <img v-if="props.margin" src="/qr/checkin-with-margin.svg" class="qr with-margin" alt="Check-in QR code (reproduction)" data-qr-test>
        <img v-else src="/qr/checkin-no-margin.svg" class="qr" alt="Check-in QR code (reproduction)" data-qr-test>
      </div>
      <div class="guide">Guide ›</div>
    </div>
  </div>
</template>

<style scoped>
.page {
  --bg: #ffffff;
  --fg: #1f2937;
  --bar: #e5e7eb;
  --rule: #d1d5db;
  --link: #2563eb;
  background: var(--bg);
  color: var(--fg);
  border-radius: 10px;
  overflow: hidden;
  width: 300px;
  box-shadow: 0 0 0 1px #4b5563;
}
.page.dark {
  /* DARK_PAGE_BG in qr/config.py */
  --bg: #181a1b;
  --fg: #e5e7eb;
  --bar: #2a2d2f;
  --rule: #3f4448;
  --link: #93c5fd;
}
.bar {
  background: var(--bar);
  padding: 6px 10px;
  display: flex;
  gap: 6px;
}
.dot {
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background: #9ca3af;
}
.body {
  height: 270px;
  padding: 12px 18px 10px;
  display: flex;
  flex-direction: column;
}
.heading {
  font-size: 1.1rem;
  font-weight: 700;
  padding-bottom: 4px;
  border-bottom: 2px solid var(--rule);
}
.sub {
  margin-left: 0.5em;
  font-size: 0.7rem;
  font-weight: 400;
  opacity: 0.6;
}
.qr-wrap {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
}
.qr {
  width: 145px;
  height: 145px;
  image-rendering: pixelated;
}
.qr.with-margin {
  width: 185px;
  height: 185px;
  margin: -20px;
}
.guide {
  align-self: flex-end;
  font-size: 0.75rem;
  color: var(--link);
}
</style>
