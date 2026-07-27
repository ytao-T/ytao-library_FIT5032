<template>
    <div>
        <h1>Dynamic Query</h1>

        <div class="row mb-3">
            <div class="col-md-2">
                <label class="form-label">Field</label>
                <select v-model="whereField" class="form-select">
                    <option value="">-- none --</option>
                    <option value="isbn">isbn</option>
                    <option value="name">name</option>
                </select>
            </div>
            <div class="col-md-2">
                <label class="form-label">Operator</label>
                <select v-model="whereOp" class="form-select">
                    <option value="">-- none --</option>
                    <option value="<">&lt;</option>
                    <option value="<=">&lt;=</option>
                    <option value="==">==</option>
                    <option value=">">&gt;</option>
                    <option value=">=">&gt;=</option>
                    <option value="!=">!=</option>
                </select>
            </div>
            <div class="col-md-3">
                <label class="form-label">Value</label>
                <input v-model="whereValue" class="form-control" placeholder="e.g. 1000" />
            </div>
            <div class="col-md-2">
                <label class="form-label">Order By</label>
                <select v-model="orderField" class="form-select">
                    <option value="">-- none --</option>
                    <option value="isbn">isbn</option>
                    <option value="name">name</option>
                </select>
            </div>
            <div class="col-md-2">
                <label class="form-label">Direction</label>
                <select v-model="orderDir" class="form-select">
                    <option value="asc">asc</option>
                    <option value="desc">desc</option>
                </select>
            </div>
            <div class="col-md-1">
                <label class="form-label">Limit</label>
                <input v-model.number="limitCount" type="number" class="form-control" placeholder="all" min="1" />
            </div>
        </div>

        <button class="btn btn-primary mb-3" @click="runQuery">Search</button>

        <ul>
            <li v-for="book in books" :key="book.id">
                {{ book.name }} - ISBN: {{ book.isbn }}
            </li>
        </ul>
    </div>
</template>

<script>
import { ref } from 'vue';
import db from '../firebase/init.js'
import { collection, query, where, orderBy, limit, getDocs } from 'firebase/firestore';

export default {
    setup() {
        const books = ref([]);

        const whereField = ref('');
        const whereOp = ref('');
        const whereValue = ref('');
        const orderField = ref('');
        const orderDir = ref('asc');
        const limitCount = ref(null);

        const runQuery = async () => {
            try {
                const constraints = [];

                if (whereField.value && whereOp.value && whereValue.value !== '') {
                    let val = whereValue.value;
                    if (whereField.value === 'isbn') {
                        val = Number(val);
                    }
                    constraints.push(where(whereField.value, whereOp.value, val));
                }

                if (orderField.value) {
                    constraints.push(orderBy(orderField.value, orderDir.value));
                }

                if (limitCount.value) {
                    constraints.push(limit(limitCount.value));
                }

                const q = query(collection(db, 'books'), ...constraints);
                const querySnapshot = await getDocs(q);
                const booksArray = [];
                querySnapshot.forEach((docSnap) => {
                    booksArray.push({ id: docSnap.id, ...docSnap.data() });
                });
                books.value = booksArray;
            } catch (error) {
                console.error('Error querying books: ', error);
                alert('Query error: ' + error.message);
            }
        };

        return {
            books,
            whereField,
            whereOp,
            whereValue,
            orderField,
            orderDir,
            limitCount,
            runQuery
        };
    }
};
</script>
