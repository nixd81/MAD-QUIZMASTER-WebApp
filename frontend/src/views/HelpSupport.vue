<template>
  <div class="dashboard-bg" :class="{ 'dark-bg': isDarkMode }">
    <!-- Sidebar -->
    <aside class="sidebar-card" id="sidebar-wrapper">
      <img src="/ele.png" alt="Quizmit Logo" class="sidebar-logo" />
      <h4 class="sidebar-title">Quizmit</h4>
      <ul class="nav flex-column w-100 mt-3">
        <li class="nav-item">
          <a class="nav-link" @click="goToDashboard">
            <i class="bi bi-grid-fill me-2"></i>Dashboard
          </a>
        </li>
        <li class="nav-item">
          <a class="nav-link" @click="goToSummary">
            <i class="bi bi-graph-up-arrow me-2"></i>Quiz Summary
          </a>
        </li>
        <li class="nav-item">
          <a class="nav-link" @click="goToProfile">
            <i class="bi bi-person-circle me-2"></i>Profile
          </a>
        </li>
        <li class="nav-item">
          <a class="nav-link" @click="goToBookmarks">
            <i class="bi bi-bookmark-heart me-2"></i>Bookmarked Questions
          </a>
        </li>
      
        <li class="nav-item">
          <a class="nav-link" @click="goToNotifications">
            <i class="bi bi-bell-fill me-2"></i>Notifications
          </a>
        </li>
        <li class="nav-item">
          <a class="nav-link" @click="goToHelp">
            <i class="bi bi-question-circle me-2"></i>Help & Support
          </a>
        </li>
        <li class="nav-item">
          <a class="nav-link" @click="toggleDarkMode">
            <i class="bi bi-moon-stars-fill me-2"></i>Toggle Dark Mode
          </a>
        </li>
        <li class="nav-item mt-4">
          <button class="logout-btn" @click="logout">
            <i class="bi bi-box-arrow-right me-2"></i>Logout
          </button>
        </li>
      </ul>
    </aside>

    <!-- Main Content -->
    <main class="content-wrapper">
      <div class="container py-4">
        <h2 class="page-title mb-4">Help & Support</h2>
        <div class="card support-card mb-4">
          <div class="card-body">
            <form @submit.prevent="submitSupportRequest">
              <div class="mb-3">
                <label class="form-label">Subject</label>
                <input
                  class="form-control"
                  v-model="form.subject"
                  required
                  placeholder="Enter subject"
                />
              </div>
              <div class="mb-3">
                <label class="form-label">Description</label>
                <textarea
                  class="form-control"
                  v-model="form.description"
                  rows="5"
                  required
                  placeholder="Describe your issue or question"
                ></textarea>
              </div>
              <button type="submit" class="submit-btn">Submit</button>
            </form>
          </div>
        </div>
        <div v-if="message" :class="{'alert alert-success': success, 'alert alert-danger': !success}" role="alert">
          {{ message }}
        </div>
      </div>
    </main>
  </div>
</template>

<script>
export default {
  data() {
    return {
      form: {
        subject: '',
        description: ''
      },
      message: '',
      success: false,
      isDarkMode: false
    };
  },
  methods: {
    async submitSupportRequest() {
      this.message = '';
      this.success = false;
      try {
        const response = await this.$axios.post('http://localhost:5000/api/support', this.form, { withCredentials: true });
        this.message = response.data.message || 'Support request submitted successfully.';
        this.success = true;
        this.form.subject = '';
        this.form.description = '';
      } catch (error) {
        this.message = error.response?.data?.message || 'Failed to submit support request.';
        this.success = false;
      }
    },
    goToDashboard() { this.$router.push({ name: 'student-dashboard' }); },
    goToSummary() { this.$router.push({ name: 'summary' }); },
    goToProfile() { this.$router.push({ name: 'profile' }); },
    goToBookmarks() { this.$router.push({ name: 'bookmarks' }); },
    goToNotifications() { this.$router.push({ name: 'notifications' }); },
    goToHelp() { this.$router.push({ name: 'help' }); },
    toggleDarkMode() {
      this.isDarkMode = !this.isDarkMode;
      document.body.classList.toggle('dark-mode');
    },
    logout() { this.$router.push({ name: 'login' }); }
  },
  mounted() {
    this.isDarkMode = document.body.classList.contains('dark-mode');
  }
};
</script>

<style scoped>
.dashboard-bg {
  min-height: 100vh;
  background: linear-gradient(135deg, #79D7BE 0%, #b6e2f5 100%);
  display: flex;
  transition: background 0.3s;
}
.dark-bg {
  background: linear-gradient(135deg, #1d3c3a 0%, #233c4e 100%) !important;
}
.sidebar-card {
  background: #fff;
  border-radius: 22px;
  box-shadow: 0 8px 32px rgba(0,0,0,0.13), 0 1.5px 6px rgba(121,215,190,0.12);
  padding: 32px 18px 24px 18px;
  width: 250px;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  align-items: center;
  transition: background 0.3s, color 0.3s;
}
.sidebar-logo {
  width: 150px;
  margin-bottom: 12px;
  transition: filter 0.3s;
}
.sidebar-title {
  font-size: 1.3rem;
  font-weight: 700;
  color: #2346a6;
  margin-bottom: 22px;
  letter-spacing: 1px;
  transition: color 0.3s;
}
.nav-link {
  color: #2346a6;
  font-size: 1.07rem;
  font-weight: 500;
  border-radius: 12px;
  padding: 10px 18px;
  margin-bottom: 6px;
  transition: background 0.17s, color 0.17s;
  cursor: pointer;
  display: flex;
  align-items: center;
}
.nav-link:hover,
.nav-link:focus {
  background: #eaf6fb;
  color: #18306d;
  outline: none;
}
.logout-btn {
  width: 100%;
  padding: 11px 0;
  border: none;
  border-radius: 18px;
  background: #2346a6;
  color: #fff;
  font-size: 1.05rem;
  font-weight: 500;
  margin-top: 18px;
  cursor: pointer;
  transition: background 0.2s, transform 0.1s;
}
.logout-btn:hover {
  background: #18306d;
  transform: translateY(-1px) scale(1.01);
}
.page-title {
  font-weight: 700;
  color: #2346a6;
}
.support-card {
  border-radius: 16px;
  box-shadow: 0 4px 18px rgba(35,70,166,0.08);
  margin-bottom: 24px;
  background: #fff;
  transition: box-shadow 0.18s, transform 0.18s;
}
.support-card:hover {
  box-shadow: 0 8px 24px rgba(35,70,166,0.13);
  transform: translateY(-2px) scale(1.01);
}
.form-label {
  font-weight: 500;
  color: #2346a6;
}
.submit-btn {
  background: #2346a6;
  color: #fff;
  padding: 11px 40px;
  border-radius: 18px;
  font-size: 1.1rem;
  font-weight: 500;
  border: none;
  margin-top: 12px;
  transition: background 0.2s, transform 0.1s;
}
.submit-btn:hover {
  background: #18306d;
  transform: translateY(-1px) scale(1.01);
}
@media (max-width: 900px) {
  .sidebar-card {
    width: 180px;
    padding: 18px 4px 18px 4px;
  }
}
@media (max-width: 700px) {
  .dashboard-bg { flex-direction: column; }
  .sidebar-card {
    flex-direction: row;
    width: 100vw;
    min-height: unset;
    border-radius: 0 0 22px 22px;
    padding: 12px 4vw;
    justify-content: flex-start;
    align-items: center;
  }
  .sidebar-logo { width: 50px; margin-bottom: 0; margin-right: 10px; }
  .sidebar-title { margin-bottom: 0; }
}
.content-wrapper {
  flex: 1;
  margin-left: 20px;
  background: transparent;
  min-height: 100vh;
  padding-top: 10px;
}
.container {
  padding-left: 0;
  padding-right: 0;
}
</style>
