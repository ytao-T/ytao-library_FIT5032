<template>
  <div class="book-shop">
    <div class="shop-header">
      <h1 class="shop-title">The Literary Vault</h1>
      <p class="shop-subtitle">Unlock rare manuscripts from the vault</p>
    </div>

    <div v-if="loading" class="loading-vault">
      <span class="vault-spinner">&#x1F512;</span>
      <p>Opening the vault...</p>
    </div>

    <div v-else-if="books.length === 0" class="empty-vault">
      <span class="empty-icon">&#x1F4E6;</span>
      <p>The vault is empty. Add books to the collection first.</p>
    </div>

    <div v-else class="vault-grid">
      <div
        v-for="book in books"
        :key="book.id"
        class="vault-card"
        :class="{ sold: book.sold }"
      >
        <div class="card-seal">&#x1F4DC;</div>
        <h3 class="card-title">{{ book.name }}</h3>
        <p class="card-isbn">ISBN: {{ book.isbn }}</p>
        <div class="card-price">
          <span class="price-label">Unlock Price</span>
          <span class="price-value">{{ book.displayPrice }}</span>
        </div>
        <button
          class="btn-purchase"
          :disabled="book.selling || book.sold"
          @click="purchaseBook(book)"
        >
          <span v-if="book.selling">Processing...</span>
          <span v-else-if="book.sold">&#x2714; Sold</span>
          <span v-else>&#x1F514; Purchase</span>
        </button>
      </div>
    </div>

    <div v-if="showReceipt" class="receipt-overlay" @click.self="closeReceipt">
      <div class="receipt-paper">
        <div class="receipt-stamp" v-if="receiptShowStamp">&mdash; SOLD &mdash;</div>
        <div class="receipt-header">
          <span class="receipt-logo">&#x1F3DB;</span>
          <h2>The Literary Vault</h2>
          <p>Official Receipt of Sale</p>
          <hr />
        </div>
        <div class="receipt-body">
          <div class="receipt-row" v-for="(line, i) in receiptLines" :key="i">
            <span class="receipt-key">{{ line.key }}</span>
            <span class="receipt-val">{{ line.val }}</span>
          </div>
        </div>
        <div class="receipt-footer" v-if="receiptDone">
          <hr />
          <p class="receipt-note">{{ receiptData.message }}</p>
          <p class="receipt-id">TX# {{ receiptData.transactionId?.slice(0, 8).toUpperCase() }}</p>
        </div>
        <button class="btn-close-receipt" v-if="receiptDone" @click="closeReceipt">
          Close Receipt
        </button>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue';
import db from '../firebase/init.js';
import { collection, getDocs } from 'firebase/firestore';
import axios from 'axios';

const SELL_URL = 'https://us-central1-fit5032-library-8af95.cloudfunctions.net/sellBook';

export default {
  setup() {
    const books = ref([]);
    const loading = ref(true);
    const showReceipt = ref(false);
    const receiptLines = ref([]);
    const receiptDone = ref(false);
    const receiptShowStamp = ref(false);
    const receiptData = ref({});

    const fetchBooks = async () => {
      loading.value = true;
      try {
        const snapshot = await getDocs(collection(db, 'books'));
        const list = [];
        snapshot.forEach((doc) => {
          const data = doc.data();
          list.push({
            id: doc.id,
            name: data.name,
            isbn: data.isbn,
            displayPrice: '$' + (Math.random() * 45 + 5).toFixed(2),
            selling: false,
            sold: false,
          });
        });
        books.value = list;
      } catch (e) {
        console.error('Failed to load books:', e);
      }
      loading.value = false;
    };

    const purchaseBook = async (book) => {
      book.selling = true;
      try {
        const res = await axios.post(SELL_URL, { bookId: book.id });
        const data = res.data;
        if (data.success) {
          book.sold = true;
          book.selling = false;
          receiptData.value = data;
          typeReceipt(data.receipt);
        }
      } catch (e) {
        console.error('Purchase failed:', e);
        book.selling = false;
        alert('Purchase failed: ' + (e.response?.data?.error || e.message));
      }
    };

    const typeReceipt = (receipt) => {
      showReceipt.value = true;
      receiptLines.value = [];
      receiptDone.value = false;
      receiptShowStamp.value = false;

      const lines = [
        { key: 'ITEM', val: receipt.book.name },
        { key: 'ISBN', val: receipt.book.isbn },
        { key: 'PRICE', val: '$' + receipt.price },
        { key: 'DATE', val: new Date(receipt.timestamp).toLocaleString() },
      ];

      let i = 0;
      const typeLine = () => {
        if (i >= lines.length) {
          receiptDone.value = true;
          setTimeout(() => { receiptShowStamp.value = true; }, 400);
          return;
        }
        receiptLines.value.push(lines[i]);
        i++;
        setTimeout(typeLine, 550);
      };
      setTimeout(typeLine, 300);
    };

    const closeReceipt = () => {
      showReceipt.value = false;
    };

    onMounted(fetchBooks);

    return {
      books,
      loading,
      showReceipt,
      receiptLines,
      receiptDone,
      receiptShowStamp,
      receiptData,
      purchaseBook,
      closeReceipt,
    };
  },
};
</script>

<style scoped>
.book-shop {
  max-width: 960px;
  margin: 0 auto;
}

.shop-header {
  text-align: center;
  margin-bottom: 40px;
  padding-top: 20px;
}

.shop-title {
  font-size: 2.4rem;
  font-weight: 700;
  letter-spacing: 2px;
  color: #1a1a2e;
}

.shop-subtitle {
  color: #6c757d;
  font-size: 1.05rem;
  margin-top: 6px;
}

.loading-vault,
.empty-vault {
  text-align: center;
  padding: 80px 0;
  color: #6c757d;
  font-size: 1.1rem;
}

.vault-spinner {
  font-size: 2.5rem;
  display: block;
  margin-bottom: 12px;
  animation: pulse 1.4s infinite;
}

@keyframes pulse {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.35; }
}

.empty-icon {
  font-size: 3rem;
  display: block;
  margin-bottom: 10px;
}

/* ---- vault cards ---- */
.vault-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(240px, 1fr));
  gap: 24px;
}

.vault-card {
  background: linear-gradient(145deg, #1e1e2f, #2a2a40);
  border: 1px solid #3a3a55;
  border-radius: 16px;
  padding: 28px 20px 24px;
  text-align: center;
  color: #e0e0e0;
  transition: transform 0.2s, box-shadow 0.2s;
  position: relative;
  overflow: hidden;
}

.vault-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 12px 32px rgba(0, 0, 0, 0.5);
}

.vault-card.sold {
  opacity: 0.55;
  pointer-events: none;
  filter: grayscale(0.6);
}

.card-seal {
  font-size: 2.2rem;
  margin-bottom: 10px;
}

.card-title {
  font-size: 1.15rem;
  font-weight: 600;
  margin: 0 0 4px;
  color: #ffffff;
}

.card-isbn {
  font-size: 0.8rem;
  color: #888;
  margin-bottom: 14px;
}

.card-price {
  margin-bottom: 16px;
}

.price-label {
  display: block;
  font-size: 0.7rem;
  text-transform: uppercase;
  letter-spacing: 1px;
  color: #a0a0b0;
}

.price-value {
  font-size: 1.5rem;
  font-weight: 700;
  color: #ffc107;
}

.btn-purchase {
  background: #c79a3e;
  color: #1a1a2e;
  border: none;
  border-radius: 8px;
  padding: 10px 28px;
  font-weight: 700;
  font-size: 0.9rem;
  cursor: pointer;
  transition: background 0.2s, transform 0.15s;
}

.btn-purchase:hover:not(:disabled) {
  background: #e0b04a;
  transform: scale(1.04);
}

.btn-purchase:disabled {
  background: #555;
  color: #999;
  cursor: not-allowed;
}

/* ---- receipt overlay ---- */
.receipt-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.7);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  animation: fadeIn 0.25s ease;
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

.receipt-paper {
  background: #fdf8ed;
  color: #2c2c2c;
  border-radius: 6px;
  width: 400px;
  max-width: 92vw;
  padding: 32px 28px 24px;
  font-family: 'Courier New', Courier, monospace;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.6);
  position: relative;
  animation: slideUp 0.4s ease;
}

@keyframes slideUp {
  from { transform: translateY(60px); opacity: 0; }
  to { transform: translateY(0); opacity: 1; }
}

.receipt-stamp {
  position: absolute;
  top: 28px;
  right: 20px;
  transform: rotate(18deg);
  border: 3px solid #c0392b;
  border-radius: 6px;
  color: #c0392b;
  font-size: 1.2rem;
  font-weight: 900;
  padding: 4px 12px;
  letter-spacing: 1px;
  animation: stampHit 0.4s ease;
  font-family: 'Georgia', serif;
}

@keyframes stampHit {
  0% { transform: rotate(18deg) scale(2.5); opacity: 0; }
  60% { transform: rotate(18deg) scale(0.9); opacity: 1; }
  80% { transform: rotate(18deg) scale(1.08); }
  100% { transform: rotate(18deg) scale(1); }
}

.receipt-header {
  text-align: center;
  margin-bottom: 16px;
}

.receipt-logo {
  font-size: 2rem;
}

.receipt-header h2 {
  font-size: 1.1rem;
  font-weight: 700;
  margin: 6px 0 2px;
  letter-spacing: 1px;
}

.receipt-header p {
  font-size: 0.75rem;
  color: #666;
  margin: 0;
}

.receipt-header hr,
.receipt-footer hr {
  border: none;
  border-top: 1px dashed #bbb;
  margin: 14px 0;
}

.receipt-body {
  font-size: 0.85rem;
}

.receipt-row {
  display: flex;
  justify-content: space-between;
  margin-bottom: 8px;
  animation: typeIn 0.3s ease;
}

@keyframes typeIn {
  from { opacity: 0; transform: translateX(-6px); }
  to { opacity: 1; transform: translateX(0); }
}

.receipt-key {
  color: #888;
  text-transform: uppercase;
  font-size: 0.72rem;
  letter-spacing: 0.5px;
}

.receipt-val {
  font-weight: 600;
  text-align: right;
}

.receipt-footer {
  text-align: center;
}

.receipt-note {
  font-style: italic;
  color: #555;
  font-size: 0.82rem;
  margin-bottom: 6px;
}

.receipt-id {
  font-size: 0.72rem;
  color: #999;
  margin: 0;
}

.btn-close-receipt {
  display: block;
  margin: 18px auto 0;
  background: #2c2c2c;
  color: #fdf8ed;
  border: none;
  border-radius: 4px;
  padding: 8px 24px;
  font-family: 'Courier New', monospace;
  cursor: pointer;
  transition: background 0.2s;
}

.btn-close-receipt:hover {
  background: #444;
}
</style>
