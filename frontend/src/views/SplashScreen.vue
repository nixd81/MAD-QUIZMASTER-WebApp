<template>
  <transition name="fade-scale">
    <div v-if="showSplash" class="splash-screen">
      <img src="/elephant.png" alt="Quizmit Logo" class="logo" />
      <h1>Quizmit</h1>
      <p>Unlock Knowledge, One Quiz at a Time!</p>
    </div>
  </transition>
</template>

<script>
export default {
  data() {
    return {
      showSplash: true 
    };
  },
  mounted() {
    setTimeout(() => {
      this.showSplash = false; 
    }, 1800); //after 1.8s the screen will fade out 

    setTimeout(() => {
      this.$router.push('/select-role'); 
    }, 2200);//after 2.2s the screen will be redirected to RoleSelection.vue
  }
};
</script>

<style scoped>
.splash-screen {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 100vh;
  background-color:#79D7BE;
}


.fade-scale-enter-active, .fade-scale-leave-active {
  transition: opacity 1.2s ease-out, transform 1.2s ease-out;
}
.fade-scale-enter, .fade-scale-leave-to {
  opacity: 0;
  transform: scale(1.05);
}
.logo {
  width: 300px; 
  height: auto; 
}

</style>
