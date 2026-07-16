<template>
  <div class="row justify-content-center">
    <div class="col-md-6 col-lg-4">
      <h1 class="text-center mb-4">Member Login</h1>

      <div
        v-if="route.query.denied === 'true'"
        class="alert alert-warning"
        role="alert"
      >
        Access denied. Please log in to view the requested page.
      </div>

      <form @submit.prevent="handleLogin">
        <div class="mb-3">
          <label for="loginUsername" class="form-label">
            Username
          </label>

          <input
            id="loginUsername"
            v-model.trim="username"
            type="text"
            class="form-control"
            autocomplete="username"
          >
        </div>

        <div class="mb-3">
          <label for="loginPassword" class="form-label">
            Password
          </label>

          <input
            id="loginPassword"
            v-model="password"
            type="password"
            class="form-control"
            autocomplete="current-password"
          >
        </div>

        <div
          v-if="errorMessage"
          class="alert alert-danger"
          role="alert"
        >
          {{ errorMessage }}
        </div>

        <button type="submit" class="btn btn-primary w-100">
          Login
        </button>
      </form>

      <div class="alert alert-info mt-4">
        <strong>Demonstration credentials</strong><br>
        Username: admin<br>
        Password: library123
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { login } from '../auth'

const route = useRoute()
const router = useRouter()

const username = ref('')
const password = ref('')
const errorMessage = ref('')

const handleLogin = () => {
  errorMessage.value = ''

  if (!username.value || !password.value) {
    errorMessage.value = 'Please enter your username and password.'
    return
  }

  const loginSuccessful = login(username.value, password.value)

  if (!loginSuccessful) {
    errorMessage.value = 'Incorrect username or password.'
    return
  }

  const requestedRoute =
    typeof route.query.redirect === 'string' &&
    route.query.redirect.startsWith('/')
      ? route.query.redirect
      : '/about'

  router.push(requestedRoute)
}
</script>