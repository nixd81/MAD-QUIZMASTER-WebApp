<template>
  <div class="signup-bg">
    <img src="/elephant.png" alt="Quizmit Logo" class="logo" />
    <div class="signup-card">
      <h2>Sign Up</h2>
      <form @submit.prevent="register">
        <div class="form-row">
          <div class="form-group">
            <input v-model="user.f_name" id="f_name" required />
            <label for="f_name">First Name</label>
          </div>
          <div class="form-group">
            <input v-model="user.l_name" id="l_name" required />
            <label for="l_name">Last Name</label>
          </div>
        </div>

        <div class="form-row">
          <div class="form-group">
            <input v-model="user.p_no" id="p_no" required />
            <label for="p_no">Phone Number</label>
          </div>
          <div class="form-group">
            <input type="email" v-model="user.email" id="email" required />
            <label for="email">Email</label>
          </div>
        </div>

        <div class="form-row">
          <div class="form-group">
            <input type="date" v-model="user.dob" id="dob" required />
            <label for="dob">Date of Birth</label>
          </div>
          <div class="form-group">
            <input v-model="user.qualifications" id="qualifications" required />
            <label for="qualifications">Qualification</label>
          </div>
        </div>

        <div class="form-group full-width">
          <input v-model="user.address" id="address" required />
          <label for="address">Address</label>
        </div>

        <div class="form-row">
          <div class="form-group">
            <input v-model="user.username" id="username" required />
            <label for="username">Username</label>
          </div>
          <div class="form-group">
            <input type="password" v-model="user.password" id="password" required />
            <label for="password">Password</label>
          </div>
        </div>

        <button class="register-btn" type="submit">Register</button>
      </form>
    </div>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  data() {
    return {
      user: {
        f_name: '',
        l_name: '',
        p_no: '',
        email: '',
        dob: '',
        address: '',
        qualifications: '',
        username: '',
        password: '',
        role: 'student'
      }
    };
  },
  methods: {
    async register() {
      try {
        const response = await axios.post('http://localhost:5000/registerr', this.user, {
          headers: { 'Content-Type': 'application/json' }
        });
        localStorage.setItem('role', response.data.role);
        localStorage.setItem('user_id', response.data.user_id);
        alert("Registration Successful! Redirecting to login...");
        this.$router.push('/login');
      } catch (error) {
        alert("Error: " + (error.response?.data?.message || "Unknown error"));
      }
    }
  }
};
</script>

<style>
.signup-bg {
  min-height: 100vh;
  background: #79D7BE;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 24px;
}

.logo {
  width: 150px;
  margin-bottom: 16px;
}

.signup-card {
  background: #fff;
  border-radius: 24px;
  padding: 40px 30px;
  box-shadow: 0 10px 28px rgba(0, 0, 0, 0.15);
  width: 100%;
  max-width: 440px;
  transition: transform 0.3s ease;
}

.signup-card:hover {
  transform: scale(1.01);
}

h2 {
  margin-bottom: 20px;
  color: #183153;
  font-size: 1.8rem;
  font-weight: 700;
  text-align: center;
}

.form-row {
  display: flex;
  gap: 14px;
  margin-bottom: 16px;
  width: 100%;
}

input {
  flex: 1;
  padding: 12px 14px;
  border: 1px solid #cbd5e1;
  border-radius: 8px;
  background: #f9fafb;
  font-size: 1rem;
  transition: border-color 0.2s, box-shadow 0.2s;
}

input:focus {
  border-color: #2563eb;
  box-shadow: 0 0 0 2px rgba(37, 99, 235, 0.25);
  outline: none;
}

.full-width {
  width: 100%;
  margin-bottom: 16px;
}

.register-btn {
  width: 100%;
  padding: 13px 0;
  margin-top: 20px;
  border: none;
  border-radius: 25px;
  background: #2563eb;
  color: #fff;
  font-size: 1.05rem;
  font-weight: 600;
  cursor: pointer;
  transition: background-color 0.2s ease;
}

.register-btn:hover {
  background-color: #1e40af;
}

@media (max-width: 600px) {
  .signup-card {
    padding: 28px 20px;
    box-shadow: none;
    border-radius: 16px;
  }
  .form-row {
    flex-direction: column;
    gap: 8px;
  }
  .logo {
    width: 70px;
  }
}

.form-group {
  position: relative;
  flex: 1;
  margin-bottom: 24px;
}

.form-group input {
  width: 100%;
  padding: 16px 12px 6px 12px;
  border: 1px solid #cbd5e1;
  border-radius: 8px;
  background: #f9fafb;
  font-size: 1rem;
  transition: border-color 0.2s, box-shadow 0.2s;
}

.form-group input:focus {
  border-color: #2563eb;
  box-shadow: 0 0 0 2px rgba(37, 99, 235, 0.25);
  outline: none;
}

.form-group label {
  position: absolute;
  left: 12px;
  top: 14px;
  background: #fff;
  padding: 0 4px;
  font-size: 1rem;
  color: #6b7280;
  pointer-events: none;
  transition: all 0.2s ease;
}

.form-group input:focus + label,
.form-group input:not(:placeholder-shown) + label,
.form-group input[type="date"]:valid + label {
  top: -9px;
  font-size: 0.75rem;
  color: #2563eb;
}

input[type="date"] {
  color: #374151;
}
</style>
