<script setup>
defineProps({
  name: {
    type: String,
    required: true,
  },
})
</script>

<template>
  <p class="my-name">Welcome, {{ name }}!</p>
</template>

<style scoped>
.my-name {
  width: 100%;
  margin-top: 0.75rem;
  font-size: 1.25rem;
  font-weight: 600;
  color: var(--color-heading);
}
</style>