<template>
    <div class="login-container">
      <h2>Admin Login</h2>
      <form @submit.prevent="login">
        <input v-model="user.email" type="email" placeholder="Email" required />
        <input type="password" v-model="user.password" placeholder="Password" required />
        <button type="submit">Login</button>
      </form>
    </div>
  </template>
  
  <script>
  import axios from 'axios';
  
  export default {
    data() {
      return {
        user: {
          email: '',
          password: ''
        }
      };
    },
    methods: {
      async login() {
        try {
          console.log("Sending login data:", this.user);
  
        const response = await axios.post(
  'http://localhost:5000/loginn',
  this.user,
  {
    headers: { "Content-Type": "application/json" },
    withCredentials: true  // <-- THIS IS CRITICAL
  }
);

  
          localStorage.setItem('role', response.data.role);
          localStorage.setItem('user_id', response.data.user_id);
  
          alert("Login Successful! Redirecting...");
          this.$router.push('/admin-dashboard');
  
        } catch (error) {
          console.error("Login failed:", error.response?.data || error.message);
          alert("Login Failed: " + (error.response?.data?.message || "Server Error"));
        }
      }
    }
  };
  </script>
  
  <style scoped>
  .login-container {
    max-width: 400px;
    margin: auto;
    padding: 20px;
    background-color: white;
    box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
    border-radius: 10px;
    text-align: center;
  }
  
  input {
    width: 100%;
    padding: 10px;
    margin: 10px 0;
    border: 1px solid #ccc;
    border-radius: 5px;
  }
  
  button {
    background-color: #1e3a5f;
    color: white;
    padding: 10px;
    border: none;
    cursor: pointer;
    width: 100%;
    font-size: 16px;
    font-weight: bold;
    border-radius: 5px;
  }
  
  button:hover {
    background-color: #162d4f;
  }
  </style>
  