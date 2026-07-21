<script setup>
import { computed } from 'vue'
import {
  useRoute,
  useRouter
} from 'vue-router'

const route = useRoute()
const router = useRouter()

const redirectPath = computed(() => {
  return typeof route.query.redirect === 'string'
    ? route.query.redirect
    : '/about'
})

const goToLogin = () => {
  router.push({
    name: 'login',
    query: {
      redirect: redirectPath.value,
      denied: 'true'
    }
  })
}
</script>

<template>
  <section class="access-denied-view">
    <div class="row justify-content-center">
      <div class="col-12 col-md-8 col-lg-6">
        <div
          class="card border-warning shadow-sm"
        >
          <div class="card-body p-4 text-center">
            <div
              class="access-icon mb-3"
              aria-hidden="true"
            >
              🔒
            </div>

            <h1 class="h2">
              Access Denied
            </h1>

            <p class="text-muted">
              You must be logged in to access
              this page.
            </p>

            <div
              class="d-flex justify-content-center gap-2"
            >
              <button
                type="button"
                class="btn btn-primary"
                @click="goToLogin"
              >
                Go to Login
              </button>

              <RouterLink
                to="/"
                class="btn btn-outline-secondary"
              >
                Return Home
              </RouterLink>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
.access-denied-view {
  width: 100%;
}

.access-icon {
  font-size: 3rem;
}
</style>