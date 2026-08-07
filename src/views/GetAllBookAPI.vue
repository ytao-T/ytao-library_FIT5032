<template>
    <div v-if="apiResponse" class="api-response">
      <pre>{{ JSON.stringify(apiResponse, null, 2) }}</pre>
    </div>
    <div v-else-if="loading" class="text-center py-5">
      <p>Loading books...</p>
    </div>
    <div v-else-if="error" class="alert alert-danger">
      {{ error }}
    </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import db from '../firebase/init.js'
import { collection, getDocs } from 'firebase/firestore'

const loading = ref(false)
const error = ref(null)
const apiResponse = ref(null)

const books = ref([])
const totalBooks = ref(0)

const getApiData = async () => {
  loading.value = true
  error.value = null

  try {
    const querySnapshot = await getDocs(collection(db, 'books'))
    const booksArray = []
    querySnapshot.forEach((docSnap) => {
      booksArray.push({ id: docSnap.id, ...docSnap.data() })
    })
    books.value = booksArray
    totalBooks.value = booksArray.length
    apiResponse.value = {
      success: true,
      data: {
        totalBooks: totalBooks.value,
        books: books.value.map(book => ({
          id: book.id,
          isbn: book.isbn,
          name: book.name
        }))
      },
      timestamp: new Date().toISOString()
    }
  } catch (err) {
    error.value = `Error loading books data: ${err.message}`
    console.error('Error loading books data:', err)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  getApiData()
})

defineExpose({
  getApiData
})
</script>
