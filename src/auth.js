import { ref } from 'vue'

const users = [
  {
    username: 'admin',
    password: 'library123',
    role: 'admin'
  },
  {
    username: 'user',
    password: 'user1234',
    role: 'user'
  }
]

const isAuthenticated = ref(
  localStorage.getItem('isAuthenticated') === 'true'
)

const currentUser = ref(
  localStorage.getItem('currentUser') || ''
)

const currentRole = ref(
  localStorage.getItem('currentRole') || ''
)

const login = (username, password) => {
  const matched = users.find(
    (u) =>
      u.username === username &&
      u.password === password
  )

  if (!matched) return false

  isAuthenticated.value = true
  currentUser.value = matched.username
  currentRole.value = matched.role

  localStorage.setItem('isAuthenticated', 'true')
  localStorage.setItem('currentUser', matched.username)
  localStorage.setItem('currentRole', matched.role)

  return true
}

const logout = () => {
  isAuthenticated.value = false
  currentUser.value = ''
  currentRole.value = ''

  localStorage.removeItem('isAuthenticated')
  localStorage.removeItem('currentUser')
  localStorage.removeItem('currentRole')
}

export const useAuth = () => {
  return {
    isAuthenticated,
    currentUser,
    currentRole,
    login,
    logout
  }
}