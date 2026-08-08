<script setup>
import { computed } from 'vue'

import {
  RouterLink,
  useRouter
} from 'vue-router'

import { useAuth } from '../auth'

const router = useRouter()

const {
  isAuthenticated,
  currentUser,
  currentRole,
  logout
} = useAuth()

const isAdmin = computed(
  () => currentRole.value === 'admin'
)

const handleLogout = async () => {
  logout()
  await router.push('/login')
}
</script>

<template>
  <header>
    <nav
      class="navbar navbar-expand-md bg-white border-bottom py-3"
    >
      <div class="container">
        <RouterLink
          to="/"
          class="navbar-brand fw-semibold"
        >
          NoMash Library
        </RouterLink>

        <button
          class="navbar-toggler"
          type="button"
          data-bs-toggle="collapse"
          data-bs-target="#mainNavigation"
          aria-controls="mainNavigation"
          aria-expanded="false"
          aria-label="Toggle navigation"
        >
          <span class="navbar-toggler-icon"></span>
        </button>

        <div
          id="mainNavigation"
          class="collapse navbar-collapse"
        >
          <ul
            class="navbar-nav ms-auto align-items-md-center gap-md-1"
          >
            <li class="nav-item">
              <RouterLink
                to="/"
                class="nav-link"
                exact-active-class="active"
              >
                Home
              </RouterLink>
            </li>

            <li class="nav-item">
              <RouterLink
                to="/WeatherCheck"
                class="nav-link"
                active-class="active"
              >
                Get Weather
              </RouterLink>
            </li>

            <li class="nav-item">
              <RouterLink
                to="/CountBookAPI"
                class="nav-link"
                active-class="active"
              >
                Count Book API
              </RouterLink>
            </li>

            <li class="nav-item">
              <RouterLink
                to="/GetAllBookAPI"
                class="nav-link"
                active-class="active"
              >
                Get All Book API
              </RouterLink>
            </li>

            <template v-if="isAuthenticated">
              <li class="nav-item">
                <RouterLink
                  to="/about"
                  class="nav-link"
                  active-class="active"
                >
                  Members Area
                </RouterLink>
              </li>

              <li class="nav-item">
                <RouterLink
                  to="/addbook"
                  class="nav-link"
                  active-class="active"
                >
                  Add Book
                </RouterLink>
              </li>

              <li class="nav-item">
                <RouterLink
                  to="/GetBookCount"
                  class="nav-link"
                  active-class="active"
                >
                  Get Book Count
                </RouterLink>
              </li>

              <li class="nav-item">
                <RouterLink
                  to="/BookShop"
                  class="nav-link"
                  active-class="active"
                >
                  Book Shop
                </RouterLink>
              </li>

              <li class="nav-item">
                <RouterLink
                  to="/Firelogin"
                  class="nav-link"
                  active-class="active"
                >
                  Firebase Login
                </RouterLink>
              </li>

              <li class="nav-item">
                <RouterLink
                  to="/FireRegister"
                  class="nav-link"
                  active-class="active"
                >
                  Firebase Register
                </RouterLink>
              </li>

              <li class="nav-item">
                <span
                  class="navbar-text px-md-2"
                >
                  Signed in as
                  <strong>
                    {{ currentUser }}
                  </strong>

                  <span
                    v-if="isAdmin"
                    class="badge bg-danger ms-1"
                  >
                    Admin
                  </span>
                </span>
              </li>

              <li class="nav-item">
                <button
                  type="button"
                  class="btn btn-outline-danger btn-sm"
                  @click="handleLogout"
                >
                  Logout
                </button>
              </li>
            </template>

            <li
              v-else
              class="nav-item"
            >
              <RouterLink
                to="/login"
                class="btn btn-primary btn-sm"
              >
                Login
              </RouterLink>
            </li>
          </ul>
        </div>
      </div>
    </nav>
  </header>
</template>

<style scoped>
.nav-link.active {
  color: #0d6efd;
  font-weight: 600;
}
</style>