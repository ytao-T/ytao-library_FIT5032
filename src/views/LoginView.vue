<script setup>
import { ref } from 'vue'
import {
  useRoute,
  useRouter
} from 'vue-router'

import { useAuth } from '../auth'

const route = useRoute()
const router = useRouter()

const { login } = useAuth()

const username = ref('')
const password = ref('')
const errorMessage = ref('')
const isSubmitting = ref(false)

const handleLogin = async () => {
  errorMessage.value = ''

  if (
    !username.value.trim() ||
    !password.value
  ) {
    errorMessage.value =
      'Please enter your username and password.'

    return
  }

  isSubmitting.value = true

  const loginSuccessful = login(
    username.value.trim(),
    password.value
  )

  if (!loginSuccessful) {
    errorMessage.value =
      'Incorrect username or password.'

    isSubmitting.value = false
    return
  }

  const redirectPath =
    typeof route.query.redirect === 'string'
      ? route.query.redirect
      : '/about'

  await router.push(redirectPath)

  isSubmitting.value = false
}
</script>

<template>
  <section class="login-view">
    <div class="row justify-content-center">
      <div class="col-12 col-md-8 col-lg-5">
        <div class="card shadow-sm">
          <div class="card-body p-4">
            <h1 class="h2 text-center mb-2">
              Member Login
            </h1>

            <p class="text-muted text-center mb-4">
              Sign in to access the secure
              members area.
            </p>

            <div
              v-if="route.query.denied"
              class="alert alert-warning"
              role="alert"
            >
              Please log in before opening that
              page.
            </div>

            <div
              v-if="errorMessage"
              class="alert alert-danger"
              role="alert"
              aria-live="polite"
            >
              {{ errorMessage }}
            </div>

            <form
              novalidate
              @submit.prevent="handleLogin"
            >
              <div class="mb-3">
                <label
                  for="loginUsername"
                  class="form-label"
                >
                  Username
                </label>

                <input
                  id="loginUsername"
                  v-model="username"
                  type="text"
                  class="form-control"
                  autocomplete="username"
                  placeholder="Enter username"
                />
              </div>

              <div class="mb-4">
                <label
                  for="loginPassword"
                  class="form-label"
                >
                  Password
                </label>

                <input
                  id="loginPassword"
                  v-model="password"
                  type="password"
                  class="form-control"
                  autocomplete="current-password"
                  placeholder="Enter password"
                />
              </div>

              <button
                type="submit"
                class="btn btn-primary w-100"
                :disabled="isSubmitting"
              >
                {{
                  isSubmitting
                    ? 'Signing in...'
                    : 'Login'
                }}
              </button>
            </form>

            <div
              class="alert alert-info mt-4 mb-0"
            >
              <strong>Demo accounts</strong>

              <div class="mt-2">
                <span class="badge bg-danger me-1">Admin</span>
                admin / library123
              </div>

              <div>
                <span class="badge bg-secondary me-1">User</span>
                user / user1234
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
.login-view {
  width: 100%;
}

.form-control {
  min-height: 46px;
}
</style>