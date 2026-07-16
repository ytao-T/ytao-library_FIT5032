<template>
  <div class="row justify-content-center">
    <div class="col-md-8 col-lg-6 text-center">
      <div class="alert alert-danger">
        <h1 class="h3">Access Denied</h1>

        <p class="mb-3">
          You must be logged in to access this page.
        </p>

        <RouterLink to="/login" class="btn btn-primary">
          Go to Login
        </RouterLink>
      </div>
    </div>
  </div>
</template>

<script setup>
import { RouterLink } from 'vue-router'
</script>