import { ref } from 'vue'

const AUTHENTICATION_KEY = 'library-is-authenticated'
const USERNAME_KEY = 'library-current-user'

export const isAuthenticated = ref(
  sessionStorage.getItem(AUTHENTICATION_KEY) === 'true'
)

export const currentUser = ref(
  sessionStorage.getItem(USERNAME_KEY) || ''
)

export const login = (username, password) => {
  const validUsername = 'admin'
  const validPassword = 'library123'

  if (username === validUsername && password === validPassword) {
    isAuthenticated.value = true
    currentUser.value = username

    sessionStorage.setItem(AUTHENTICATION_KEY, 'true')
    sessionStorage.setItem(USERNAME_KEY, username)

    return true
  }

  return false
}

export const logout = () => {
  isAuthenticated.value = false
  currentUser.value = ''

  sessionStorage.removeItem(AUTHENTICATION_KEY)
  sessionStorage.removeItem(USERNAME_KEY)
}