<script setup>
import { RouterView } from 'vue-router'
import BHeader from './components/BHeader.vue'
</script>

<template>
  <div class="app-shell">
    <BHeader />

    <main class="container app-container">
      <RouterView />
    </main>
  </div>
</template>

<style>
html,
body,
#app {
  width: 100%;
  min-height: 100%;
  margin: 0;
}

body {
  color: #212529;
  background-color: #ffffff;
  font-family:
    'Segoe UI',
    Tahoma,
    Geneva,
    Verdana,
    sans-serif;
}

.app-shell {
  width: 100%;
  min-height: 100vh;
}

.app-container {
  width: 100%;
  max-width: 1200px;
  margin: 0 auto;
  padding-top: 48px;
  padding-bottom: 48px;
}

@media (max-width: 767.98px) {
  .app-container {
    padding-top: 30px;
    padding-right: 16px;
    padding-bottom: 30px;
    padding-left: 16px;
  }
}
</style>