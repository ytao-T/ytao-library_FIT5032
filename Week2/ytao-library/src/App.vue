<template>
  <div class="app-container">
    <header class="py-3 mb-5">
      <ul class="nav nav-pills justify-content-center">
        <li class="nav-item">
          <RouterLink
            to="/"
            class="nav-link"
            active-class="active"
            exact-active-class="active"
          >
            Home (Week 5)
          </RouterLink>
        </li>

        <li class="nav-item">
          <RouterLink
            to="/about"
            class="nav-link"
            active-class="active"
          >
            About
          </RouterLink>
        </li>
      </ul>
    </header>

    <main class="container">
      <RouterView />
    </main>
  </div>
</template>

<script setup>
import { RouterLink, RouterView } from 'vue-router'
</script>

<style scoped>
.app-container {
  min-height: 100vh;
}
</style>