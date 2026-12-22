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
      <path d="M13 13.5h11.5c4.2 0 7 2.4 7 6.1 0 2.4-1.3 4.2-3.5 5.2 3.2.7 5 2.8 5 5.8 0 4.1-3.2 6.9-8.1 6.9H13V13.5Zm7 5.7v3.8h4.2c1.5 0 2.3-.7 2.3-1.9s-.8-1.9-2.3-1.9H20Zm0 9.1v4.1h5.1c1.7 0 2.6-.7 2.6-2s-.9-2.1-2.6-2.1H20Z" fill="#fff" />
      <path d="M35.5 11.5v8M31.5 15.5h8" stroke="#dceaff" stroke-width="2.2" stroke-linecap="round" />
    </svg>
    <span class="brand-wordmark"><strong>Smart Paper</strong><small>AI RESEARCH ANALYZER</small></span>
  </span>
</template>
