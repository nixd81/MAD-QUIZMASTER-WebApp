<template>
  <transition name="fade-in">
    <div v-if="showRoleSelection" class="role-selection">
      <img src="/ele.png" alt="Quizmit Logo" class="logo" />
      <button @click="navigate('student')">Student</button>
      <button @click="navigate('admin')">Admin</button>
    </div>
  </transition>
</template>

<script>
export default {
  data() {
    return {
      showRoleSelection: false
    };
  },
  mounted() {
    setTimeout(() => {
      this.showRoleSelection = true;
    }, 500);//after 0.5s showRoleSelection becomes true so that content like the elephant button and 2 buttons are displayed on screen 
  },
  methods: {
    navigate(role) {
      localStorage.setItem('selectedRole', role); //the app remembers the role choice in local storage 
      if (role === 'student') {
        this.$router.push('/login'); 
      } else {
        this.$router.push('/admin-login'); 
      }
    }
  }
};
</script>


<style scoped>
.role-selection {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 100vh;
  background-color: #79D7BE; 
}

.logo {
  width: 300px;
  margin-bottom: 30px;
}

/* Stylish buttons */
button {
  background-color: #1e3a5f;
  color: white;
  padding: 14px 30px;
  margin: 10px;
  border: none;
  cursor: pointer;
  border-radius: 30px;
  font-size: 18px;
  font-weight: bold;
  width: 200px;
  transition: all 0.3s ease-in-out;
}

button:hover {
  background-color: #162d4f;
  transform: scale(1.05);
}


.fade-in-enter-active {
  transition: opacity 1s ease-out;
}
.fade-in-enter {
  opacity: 0;
}
</style>
