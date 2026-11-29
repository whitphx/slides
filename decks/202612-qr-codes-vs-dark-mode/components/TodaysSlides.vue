<!--
The opening and closing slide. Both render this one component, so the text,
the layout, the QR code's size and its position are identical by construction.
The only difference is the image: the same 41 x 41 module SVG (33 modules of
symbol + a 4-module quiet zone on each side), with the quiet zone painted in
the slide's own background colour (`fixed` false) or in white (`fixed` true).
See qr/generate.py.
-->
<script setup lang="ts">
// The image paths stay static `/qr/...` strings in the template, so the build
// rewrites them for the deploy base (Slidev's rule for files in `public/`).
defineProps<{ fixed?: boolean }>();
</script>

<template>
  <div class="todays-slides">
    <img v-if="fixed" src="/qr/slides-quiet-zone.svg" class="qr" alt="QR code linking to these slides" data-qr-test>
    <img v-else src="/qr/slides-no-quiet-zone.svg" class="qr" alt="QR code linking to these slides" data-qr-test>
    <div class="text">
      <div class="heading">Today's slides</div>
      <div class="cta">Scan me! 📱</div>
    </div>
  </div>
</template>

<style scoped>
.todays-slides {
  position: absolute;
  inset: 0;
  /* Must equal SLIDE_BG in qr/config.py: the opening QR code's edge disappears into it. */
  background: #121212;
  color: #f5f5f5;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 56px;
}
.qr {
  /* 41 modules x 11 px. */
  width: 451px;
  height: 451px;
  image-rendering: pixelated;
}
.heading {
  font-size: 3.5rem;
  font-weight: 700;
  line-height: 1.1;
}
.cta {
  margin-top: 1.5rem;
  font-size: 2.5rem;
  color: #fbbf24;
}
</style>
