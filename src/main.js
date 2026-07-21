import 'bootstrap/dist/css/bootstrap.min.css'
import 'bootstrap/dist/js/bootstrap.bundle.min.js'

import { createApp } from 'vue'
import App from './App.vue'
import router from './router'

import PrimeVue from 'primevue/config'
import Aura from '@primevue/themes/aura'

const app = createApp(App)

app.use(PrimeVue, {
  theme: {
    preset: Aura
  }
})

app.use(router)

app.mount('#app')

// Import the functions you need from the SDKs you need
import { initializeApp } from "firebase/app";
// TODO: Add SDKs for Firebase products that you want to use
// https://firebase.google.com/docs/web/setup#available-libraries

// Your web app's Firebase configuration
const firebaseConfig = {
  apiKey: "AIzaSyAapSD6DiIFtg4gk4Q5siCQzByqA_oMb6s",
  authDomain: "yitongtao-36970018.firebaseapp.com",
  projectId: "yitongtao-36970018",
  storageBucket: "yitongtao-36970018.firebasestorage.app",
  messagingSenderId: "3221418609",
  appId: "1:3221418609:web:486f7ec0600f96acb6a1d0"
};

// Initialize Firebase
initializeApp(firebaseConfig);