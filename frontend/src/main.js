import './assets/main.css';
import 'bootstrap/dist/css/bootstrap.min.css';
import 'bootstrap/dist/js/bootstrap.bundle.min.js'; // ✅ add this line!

import { createApp } from 'vue';
import { createPinia } from 'pinia';
import { createBootstrap } from 'bootstrap-vue-next';
import 'bootstrap-vue-next/dist/bootstrap-vue-next.css';

import App from './App.vue';
import router from './router';
import 'vue-toast-notification/dist/theme-bootstrap.css';
import VueToast from 'vue-toast-notification';

const app = createApp(App);

app.use(createPinia());
app.use(router);
app.use(createBootstrap());
app.use(VueToast);

app.mount('#app');
