<script setup>
defineProps({ compact: { type: Boolean, default: false } });
</script>

<template>
  <span class="brand-lockup" :class="{ 'brand-compact': compact }">
    <svg class="brand-symbol" viewBox="0 0 48 48" role="img" aria-label="نشان Smart Paper Analyzer">
      <defs>
        <linearGradient id="spa-mark" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stop-color="#6da8ff" />
          <stop offset="1" stop-color="#315fba" />
        </linearGradient>
      </defs>
      <rect x="2" y="2" width="44" height="44" rx="14" fill="url(#spa-mark)" />
      <path d="M10.5 14.5c5.1-2.2 9.5-1.8 13.5.6v21c-4-2.4-8.4-2.8-13.5-.6v-21Z" fill="#fff" />
      <path d="M37.5 14.5c-5.1-2.2-9.5-1.8-13.5.6v21c4-2.4 8.4-2.8 13.5-.6v-21Z" fill="#e5efff" />
      <path d="M24 15v21" stroke="#315fba" stroke-width="1.5" />
      <path d="M14.5 20.5c2.6-.7 5-.4 7 0M14.5 25c2.6-.7 5-.4 7 0M26.5 20.5c2.6-.7 5-.4 7 0M26.5 25c2.6-.7 5-.4 7 0" stroke="#4777c4" stroke-width="1.3" stroke-linecap="round" />
      <path d="M35.5 8.5v7M32 12h7" stroke="#e5efff" stroke-width="2" stroke-linecap="round" />
    </svg>
    <span class="brand-wordmark"><strong>Smart Paper</strong><small>AI RESEARCH ANALYZER</small></span>
  </span>
</template>
