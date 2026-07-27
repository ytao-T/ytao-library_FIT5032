<template>
    <div>
        <h1>Manage All Books</h1>
        <ul>
            <li v-for="book in books" :key="book.id">
                {{ book.name }} - ISBN: {{ book.isbn }}
                <RouterLink :to="'/editbook/' + book.id" class="btn btn-warning btn-sm ms-2">Edit</RouterLink>
                <button class="btn btn-danger btn-sm ms-1" @click="deleteBook(book.id)">Delete</button>
            </li>
        </ul>
    </div>
</template>

<script>
import { ref, onMounted } from 'vue';
import db from '../firebase/init.js'
import { collection, getDocs, doc, deleteDoc } from 'firebase/firestore';

export default {
    setup() {
        const books = ref([]);

        const fetchBooks = async () => {
            try {
                const querySnapshot = await getDocs(collection(db, 'books'));
                const booksArray = [];
                querySnapshot.forEach((docSnap) => {
                    booksArray.push({ id: docSnap.id, ...docSnap.data() });
                });
                books.value = booksArray;
            } catch (error) {
                console.error('Error fetching books: ', error);
            }
        };

        const deleteBook = async (id) => {
            try {
                await deleteDoc(doc(db, 'books', id));
                fetchBooks();
            } catch (error) {
                console.error('Error deleting book: ', error);
            }
        };

        onMounted(() => {
            fetchBooks();
        });

        return {
            books,
            deleteBook
        };
    }
};
</script>
