<script setup>
import { computed, ref } from 'vue'

import DataTable from 'primevue/datatable'
import Column from 'primevue/column'

const createEmptyForm = () => ({
  username: '',
  gender: '',
  password: '',
  confirmPassword: '',
  isAustralian: false,
  reason: '',
  suburb: 'Clayton'
})

const formData = ref(createEmptyForm())

const submittedUsers = ref([])

const errors = ref({
  username: '',
  password: '',
  confirmPassword: ''
})

const reasonHasFriend = computed(() => {
  return /\bfriend\b/i.test(formData.value.reason)
})

const validateUsername = (showError = true) => {
  const username = formData.value.username.trim()
  const isValid = username.length >= 3

  if (!isValid) {
    if (showError || errors.value.username) {
      errors.value.username =
        'Name must be at least 3 characters'
    }

    return false
  }

  errors.value.username = ''
  return true
}

const validateConfirmPassword = (showError = true) => {
  const confirmPassword =
    formData.value.confirmPassword

  if (!confirmPassword) {
    if (showError || errors.value.confirmPassword) {
      errors.value.confirmPassword =
        'Please confirm your password.'
    }

    return false
  }

  if (
    confirmPassword !==
    formData.value.password
  ) {
    if (showError || errors.value.confirmPassword) {
      errors.value.confirmPassword =
        'Passwords do not match.'
    }

    return false
  }

  errors.value.confirmPassword = ''
  return true
}

const validatePassword = (showError = true) => {
  const password = formData.value.password
  const minLength = 8

  const hasUppercase = /[A-Z]/.test(password)
  const hasLowercase = /[a-z]/.test(password)
  const hasNumber = /\d/.test(password)
  const hasSpecialCharacter =
    /[!@#$%^&*(),.?":{}|<>]/.test(password)

  let errorMessage = ''

  if (password.length < minLength) {
    errorMessage =
      `Password must be at least ${minLength} characters long.`
  } else if (!hasUppercase) {
    errorMessage =
      'Password must contain at least one uppercase letter.'
  } else if (!hasLowercase) {
    errorMessage =
      'Password must contain at least one lowercase letter.'
  } else if (!hasNumber) {
    errorMessage =
      'Password must contain at least one number.'
  } else if (!hasSpecialCharacter) {
    errorMessage =
      'Password must contain at least one special character.'
  }

  if (errorMessage) {
    if (showError || errors.value.password) {
      errors.value.password = errorMessage
    }

    return false
  }

  errors.value.password = ''

  if (formData.value.confirmPassword) {
    validateConfirmPassword(showError)
  }

  return true
}

const submitForm = () => {
  const isUsernameValid =
    validateUsername(true)

  const isPasswordValid =
    validatePassword(true)

  const isConfirmPasswordValid =
    validateConfirmPassword(true)

  if (
    !isUsernameValid ||
    !isPasswordValid ||
    !isConfirmPasswordValid
  ) {
    return
  }

  submittedUsers.value.push({
    username: formData.value.username.trim(),
    password: formData.value.password,
    isAustralian:
      formData.value.isAustralian,
    gender:
      formData.value.gender ||
      'Not specified',
    reason: formData.value.reason,
    suburb: formData.value.suburb
  })

  clearForm()
}

const clearForm = () => {
  formData.value = createEmptyForm()

  errors.value = {
    username: '',
    password: '',
    confirmPassword: ''
  }
}
</script>

<template>
  <section class="home-view">
    <div class="row">
      <div class="col-12 col-lg-8 mx-auto">
        <h1 class="page-title text-center mb-2">
          🗄️ W5. Library Registration Form
        </h1>

        <p class="text-center mb-4">
          Let's build some more advanced features
          into our form.
        </p>

        <form
          novalidate
          @submit.prevent="submitForm"
        >
          <!-- Username and Gender -->
          <div class="row g-4 mb-3">
            <div class="col-sm-6">
              <label
                for="username"
                class="form-label"
              >
                Username
              </label>

              <input
                id="username"
                v-model="formData.username"
                type="text"
                class="form-control"
                :class="{
                  'is-invalid': errors.username
                }"
                autocomplete="username"
                @blur="validateUsername(true)"
                @input="validateUsername(false)"
              />

              <div
                v-if="errors.username"
                class="invalid-feedback d-block"
              >
                {{ errors.username }}
              </div>
            </div>

            <div class="col-sm-6">
              <label
                for="gender"
                class="form-label"
              >
                Gender
              </label>

              <select
                id="gender"
                v-model="formData.gender"
                class="form-select"
              >
                <option value=""></option>
                <option value="Male">
                  Male
                </option>
                <option value="Female">
                  Female
                </option>
                <option value="Other">
                  Other
                </option>
                <option value="Prefer not to say">
                  Prefer not to say
                </option>
              </select>
            </div>
          </div>

          <!-- Password and Confirm password -->
          <div class="row g-4 mb-3">
            <div class="col-sm-6">
              <label
                for="password"
                class="form-label"
              >
                Password
              </label>

              <input
                id="password"
                v-model="formData.password"
                type="password"
                class="form-control"
                :class="{
                  'is-invalid': errors.password
                }"
                autocomplete="new-password"
                @blur="validatePassword(true)"
                @input="validatePassword(false)"
              />

              <div
                v-if="errors.password"
                class="invalid-feedback d-block"
              >
                {{ errors.password }}
              </div>
            </div>

            <div class="col-sm-6">
              <label
                for="confirmPassword"
                class="form-label"
              >
                Confirm password
              </label>

              <input
                id="confirmPassword"
                v-model="formData.confirmPassword"
                type="password"
                class="form-control"
                :class="{
                  'is-invalid':
                    errors.confirmPassword
                }"
                autocomplete="new-password"
                @blur="
                  validateConfirmPassword(true)
                "
                @input="
                  validateConfirmPassword(false)
                "
              />

              <div
                v-if="errors.confirmPassword"
                class="invalid-feedback d-block"
              >
                {{ errors.confirmPassword }}
              </div>
            </div>
          </div>

          <!-- Australian Resident -->
          <div class="form-check mb-4">
            <input
              id="isAustralian"
              v-model="formData.isAustralian"
              type="checkbox"
              class="form-check-input"
            />

            <label
              for="isAustralian"
              class="form-check-label"
            >
              Australian Resident?
            </label>
          </div>

          <!-- Reason for joining -->
          <div class="mb-3">
            <label
              for="reason"
              class="form-label"
            >
              Reason for joining
            </label>

            <textarea
              id="reason"
              v-model="formData.reason"
              class="form-control"
              rows="4"
            ></textarea>

            <div
              v-if="reasonHasFriend"
              class="text-success validation-message"
              role="status"
              aria-live="polite"
            >
              Great to have a friend
            </div>
          </div>

          <!-- Suburb -->
          <div class="mb-3">
            <label
              for="suburb"
              class="form-label"
            >
              Suburb
            </label>

            <input
              id="suburb"
              v-model="formData.suburb"
              type="text"
              class="form-control"
            />
          </div>

          <!-- Buttons -->
          <div class="text-center">
            <button
              type="submit"
              class="btn btn-primary me-2"
            >
              Submit
            </button>

            <button
              type="button"
              class="btn btn-secondary"
              @click="clearForm"
            >
              Clear
            </button>
          </div>
        </form>
      </div>
    </div>

    <!-- PrimeVue DataTable -->
    <section class="mt-5">
      <h4 class="mb-3">
        This is a Primevue Datatable.
      </h4>

      <div class="table-responsive">
        <DataTable
          :value="submittedUsers"
          table-style="min-width: 50rem"
        >
          <Column
            field="username"
            header="Username"
          />

          <Column
            field="password"
            header="Password"
          />

          <Column
            header="Australian Resident"
          >
            <template #body="{ data }">
              {{
                data.isAustralian
                  ? 'Yes'
                  : 'No'
              }}
            </template>
          </Column>

          <Column
            field="gender"
            header="Gender"
          />

          <Column
            field="reason"
            header="Reason"
          />
        </DataTable>
      </div>
    </section>
  </section>
</template>

<style scoped>
.home-view {
  width: 100%;
}

.page-title {
  color: #212529;
  font-size: clamp(2rem, 4vw, 2.7rem);
  font-weight: 400;
  line-height: 1.2;
}

.form-label {
  margin-bottom: 0.5rem;
}

.form-control,
.form-select {
  min-height: 46px;
}

textarea.form-control {
  min-height: 100px;
  resize: vertical;
}

.validation-message {
  margin-top: 4px;
  font-size: 1rem;
}

@media (max-width: 575.98px) {
  .page-title {
    font-size: 1.8rem;
  }
}
</style>