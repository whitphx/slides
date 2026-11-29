<!--
A reproduction of an event ticket page with a check-in QR code, in light mode
or with a forced dark mode. Not a screenshot of any real site, and the
`margin` version only illustrates a fixed state: it is not how connpass fixed it.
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
      <div class="label">🎫 Check-in</div>
      <!-- 29 modules (+ 8 with the margin), drawn at 6 px per module. The 4-module margin (24 px) is pulled back with a negative margin, so the symbol does not move. -->
      <img v-if="props.margin" src="/qr/checkin-with-margin.svg" class="qr with-margin" alt="Check-in QR code (reproduction)" data-qr-test>
      <img v-else src="/qr/checkin-no-margin.svg" class="qr" alt="Check-in QR code (reproduction)" data-qr-test>
    </div>
  </div>
</template>

<style scoped>
.page {
  --bg: #ffffff;
  --fg: #1f2937;
  --bar: #e5e7eb;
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
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 38px;
}
.label {
  font-size: 1.25rem;
  font-weight: 600;
}
.qr {
  width: 174px;
  height: 174px;
  image-rendering: pixelated;
}
.qr.with-margin {
  width: 222px;
  height: 222px;
  margin: -24px;
}
</style>
