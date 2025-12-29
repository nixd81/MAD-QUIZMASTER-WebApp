<template>
  <div class="login-bg">
    <img src="/elephant.png" alt="Quizmit Logo" class="logo" />
    <div class="login-card">
      <h2>Student Login</h2>
      <form @submit.prevent="login"><!--When you press the Login button, it runs the login() method without refreshing the page.-->


        <div class="input-group">
          <label>Email:</label>
          <input v-model="user.email" type="email" placeholder="Enter email" required /><!--binds the users's input to user.email-->
        </div>
        <div class="input-group">
          <label>Password :</label>
          <input v-model="user.password" type="password" placeholder="Enter password" required />
        </div>
        <button class="login-btn" type="submit">Login</button>
      </form>
      <button class="signup-btn" @click="$router.push('/register')">Sign up?</button>
    </div>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  data() {   //Keeps track of the login info typed by the user.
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
        const response = await axios.post(
          'http://localhost:5000/loginn',
          this.user,
          {
            headers: { "Content-Type": "application/json" },
            withCredentials: true
          }
        );
        localStorage.setItem('role', response.data.role);
        localStorage.setItem('user_id', response.data.user_id);
        alert("Login Successful! Redirecting...");
        this.$router.push('/student-dashboard');
      } catch (error) {
        alert("Login Failed: " + (error.response?.data?.message || "Server Error"));
      }
    }
  }
};
</script>

<style scoped>
.login-bg {
  min-height: 100vh;
  background: #79D7BE;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
}
.logo {
  width: 200px;
  margin-bottom: 18px;
}
.login-card {
  background: #fff;
  border-radius: 18px;
  padding: 36px 32px 28px 32px;
  box-shadow: 0 8px 32px rgba(0,0,0,0.13);
  display: flex;
  flex-direction: column;
  align-items: center;
  min-width: 340px;
}
h2 {
  margin-bottom: 20px;
  color: #1e3a5f;
  font-weight: 700;
}
.input-group {
  display: flex;
  align-items: center;
  margin-bottom: 18px;
  width: 260px;
}
.input-group label {
  flex: 0 0 90px;
  text-align: left;
  font-size: 1.1rem;
  color: #222;
  margin-right: 8px;
}
.input-group input {
  flex: 1;
  padding: 9px 12px;
  border: 1px solid #bfc9d1;
  border-radius: 6px;
  background: #e9ecef;
  font-size: 1rem;
}
.login-btn {
  width: 100%;
  padding: 12px 0;
  margin-top: 10px;
  border: none;
  border-radius: 23px;
  background: #2346a6;
  color: #fff;
  font-size: 1.1rem;
  font-weight: 500;
  cursor: pointer;
  transition: background 0.2s;
  box-shadow: 0 2px 8px rgba(35,70,166,0.09);
}
.login-btn:hover {
  background: #18306d;
}
.signup-btn {
  width: 100%;
  margin-top: 18px;
  padding: 11px 0;
  border: none;
  border-radius: 23px;
  background: #2d415c;
  color: #fff;
  font-size: 1.05rem;
  font-weight: 500;
  cursor: pointer;
  transition: background 0.2s;
}
.signup-btn:hover {
  background: #1c2d5a;
}
</style>
