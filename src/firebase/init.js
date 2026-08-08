// Import the functions you need from the SDKs you need
import { initializeApp } from "firebase/app";
// TODO: Add SDKs for Firebase products that you want to use
// https://firebase.google.com/docs/web/setup#available-libraries
import { getFirestore } from "firebase/firestore";

// Your web app's Firebase configuration
const firebaseConfig = {
  apiKey: "AIzaSyABUdgiJUIDTgWH6bNg0otItEITJvwUhjI",
  authDomain: "fit5032-library-8af95.firebaseapp.com",
  projectId: "fit5032-library-8af95",
  storageBucket: "fit5032-library-8af95.firebasestorage.app",
  messagingSenderId: "5550613129",
  appId: "1:5550613129:web:3b2504b7b0d8996324dc58"
};

// Initialize Firebase
initializeApp(firebaseConfig);
const db = getFirestore()
export default db