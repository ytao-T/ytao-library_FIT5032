<template>
  <div class="app-container">
    <header class="py-3 mb-5 border-bottom">
      <nav
        class="nav nav-pills justify-content-center align-items-center gap-2"
        aria-label="Main navigation"
      >
        <RouterLink
          to="/"
          class="nav-link"
          exact-active-class="active"
        >
          Home (Week 5)
        </RouterLink>

        <RouterLink
          v-if="isAuthenticated"
          to="/about"
          class="nav-link"
          active-class="active"
        >
          About
        </RouterLink>

        <RouterLink
          v-if="!isAuthenticated"
          to="/login"
          class="nav-link"
          active-class="active"
        >
          Login
        </RouterLink>

        <div
          v-else
          class="d-flex align-items-center gap-2"
        >
          <span class="text-secondary">
            Signed in as {{ currentUser }}
          </span>

          <button
            type="button"
            class="btn btn-outline-danger"
            @click="handleLogout"
          >
            Logout
          </button>
        </div>
      </nav>
    </header>

    <main class="container pb-5">
      <RouterView />
    </main>
  </div>
</template>

<script setup>
import {
  RouterLink,
  RouterView,
  useRouter
} from 'vue-router'

import {
  isAuthenticated,
  currentUser,
  logout
} from './auth'

const router = useRouter()

const handleLogout = () => {
  logout()
  router.push('/login')
}
</script>

<style scoped>
.app-container {
  min-height: 100vh;
}
</style>