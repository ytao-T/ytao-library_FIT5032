import { ref } from 'vue'

const isAuthenticated = ref(
  localStorage.getItem('isAuthenticated') === 'true'
)

const currentUser = ref(
  localStorage.getItem('currentUser') || ''
)

const login = (username, password) => {
  const validUsername = 'admin'
  const validPassword = 'library123'

  if (
    username === validUsername &&
    password === validPassword
  ) {
    isAuthenticated.value = true
    currentUser.value = username

    localStorage.setItem(
      'isAuthenticated',
      'true'
    )

    localStorage.setItem(
      'currentUser',
      username
    )

    return true
  }

  return false
}

const logout = () => {
  isAuthenticated.value = false
  currentUser.value = ''

  localStorage.removeItem('isAuthenticated')
  localStorage.removeItem('currentUser')
}

export const useAuth = () => {
  return {
    isAuthenticated,
    currentUser,
    login,
    logout
  }
}