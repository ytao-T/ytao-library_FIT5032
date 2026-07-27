<template>
    <div>
        <ul class="nav nav-tabs mb-3">
            <li class="nav-item">
                <button class="nav-link" :class="{ active: activeTab === 'add' }" @click="activeTab = 'add'">Add Book</button>
            </li>
            <li class="nav-item">
                <button class="nav-link" :class="{ active: activeTab === 'query' }" @click="activeTab = 'query'">Dynamic Query</button>
            </li>
            <li class="nav-item">
                <button class="nav-link" :class="{ active: activeTab === 'manage' }" @click="activeTab = 'manage'">Manage All</button>
            </li>
        </ul>

        <div v-if="activeTab === 'add'">
            <h1>Add Book</h1>
            <form @submit.prevent="addBook">
                <div>
                    <label for="isbn">ISBN:</label>
                    <input type="text" v-model="isbn" id="isbn" required />
                </div>
                <div>
                    <label for="name">Name:</label>
                    <input type="text" v-model="name" id="name" required />
                </div>
                <button type="submit">Add Book</button>
            </form>
        </div>

        <div v-if="activeTab === 'query'">
            <BookList />
        </div>

        <div v-if="activeTab === 'manage'">
            <BookManager :key="manageKey" />
        </div>
    </div>
</template>

<script>
import { ref } from 'vue';
import db from '../firebase/init.js'
import { collection, addDoc } from 'firebase/firestore';

import BookList from '../components/BookList.vue';
import BookManager from '../components/BookManager.vue';

export default {
    setup() {
        const activeTab = ref('add');
        const isbn = ref('');
        const name = ref('');
        const manageKey = ref(0);

        const addBook = async () => {
            try {
                const isbnNumber = Number(isbn.value);
                if (isNaN(isbnNumber)) {
                    alert('ISBN must be a valid number');
                    return;
                }

                await addDoc(collection(db, 'books'), {
                    isbn: isbnNumber,
                    name: name.value
                });
                isbn.value = '';
                name.value = '';
                alert('Book added successfully!');
                manageKey.value++;
            } catch (error) {
                console.error('Error adding book: ', error);
            }
        };

        return {
            activeTab,
            isbn,
            name,
            manageKey,
            addBook
        };
    },
    components: {
        BookList,
        BookManager
    }
};
</script>
