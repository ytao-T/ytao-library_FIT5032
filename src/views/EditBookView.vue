<template>
    <div>
        <h1>Edit Book</h1>
        <form @submit.prevent="updateBook">
            <div>
                <label for="isbn">ISBN:</label>
                <input type="text" v-model="isbn" id="isbn" required />
            </div>
            <div>
                <label for="name">Name:</label>
                <input type="text" v-model="name" id="name" required />
            </div>
            <button type="submit">Update Book</button>
        </form>
    </div>
</template>

<script>
import { ref, onMounted } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import db from '../firebase/init.js'
import { doc, getDoc, updateDoc } from 'firebase/firestore';

export default {
    setup() {
        const route = useRoute();
        const router = useRouter();
        const bookId = route.params.id;

        const isbn = ref('');
        const name = ref('');

        const fetchBook = async () => {
            try {
                const docSnap = await getDoc(doc(db, 'books', bookId));
                if (docSnap.exists()) {
                    const data = docSnap.data();
                    isbn.value = data.isbn;
                    name.value = data.name;
                }
            } catch (error) {
                console.error('Error fetching book: ', error);
            }
        };

        const updateBook = async () => {
            try {
                const isbnNumber = Number(isbn.value);
                if (isNaN(isbnNumber)) {
                    alert('ISBN must be a valid number');
                    return;
                }

                await updateDoc(doc(db, 'books', bookId), {
                    isbn: isbnNumber,
                    name: name.value
                });
                alert('Book updated successfully!');
                router.push('/addbook');
            } catch (error) {
                console.error('Error updating book: ', error);
            }
        };

        onMounted(() => {
            fetchBook();
        });

        return {
            isbn,
            name,
            updateBook
        };
    }
};
</script>
