<script setup>
import { useAuth } from '../auth'

const { currentUser } = useAuth()
</script>

<template>
  <section class="about-view">
    <div class="row justify-content-center">
      <div class="col-12 col-lg-9">
        <div
          class="alert alert-success"
          role="status"
        >
          Welcome,
          <strong>{{ currentUser }}</strong>.
          You are logged in.
        </div>

        <div class="card shadow-sm">
          <div class="card-body p-4">
            <h1 class="h2 card-title mb-3">
              Secure Members Area
            </h1>

            <p class="card-text">
              This page is protected by a Vue
              Router navigation guard.
            </p>

            <p class="card-text">
              Users who are not authenticated
              cannot open this page directly.
            </p>

            <hr />

            <h2 class="h4">
              NoMash Library Membership
            </h2>

            <p class="mb-0">
              Members can access protected
              library information, services and
              account features from this area.
            </p>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
.about-view {
  width: 100%;
}
</style>