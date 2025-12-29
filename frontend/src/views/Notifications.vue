<template>
  <div class="dashboard-bg" :class="{ 'dark-bg': isDarkMode }">
    <!-- Sidebar -->
    <aside class="sidebar-card" id="sidebar-wrapper">
      <img src="/ele.png" alt="Quizmit Logo" class="sidebar-logo" />
      <h4 class="sidebar-title">Quizmit</h4>
      <ul class="nav flex-column w-100 mt-3">
        <li class="nav-item">
          <a class="nav-link" @click="$router.push({ name: 'student-dashboard' })">
            <i class="bi bi-grid-fill me-2"></i>Dashboard
          </a>
        </li>
        <li class="nav-item">
          <a class="nav-link" @click="$router.push({ name: 'summary' })">
            <i class="bi bi-graph-up-arrow me-2"></i>Quiz Summary
          </a>
        </li>
        <li class="nav-item">
          <a class="nav-link" @click="$router.push({ name: 'profile' })">
            <i class="bi bi-person-circle me-2"></i>Profile
          </a>
        </li>
        <li class="nav-item">
          <a class="nav-link" @click="$router.push({ name: 'bookmarks' })">
            <i class="bi bi-bookmark-heart me-2"></i>Bookmarked Questions
          </a>
        </li>
        
        <li class="nav-item">
          <a class="nav-link" @click="$router.push({ name: 'notifications' })">
            <i class="bi bi-bell-fill me-2"></i>Notifications
          </a>
        </li>
        <li class="nav-item">
          <a class="nav-link" @click="$router.push({ name: 'help' })">
            <i class="bi bi-question-circle me-2"></i>Help & Support
          </a>
        </li>
        <li class="nav-item">
          <a class="nav-link" @click="toggleDarkMode">
            <i class="bi bi-moon-stars-fill me-2"></i>Toggle Dark Mode
          </a>
        </li>
        <li class="nav-item mt-4">
          <button class="logout-btn" @click="$router.push({ name: 'login' })">
            <i class="bi bi-box-arrow-right me-2"></i>Logout
          </button>
        </li>
      </ul>
    </aside>

    <!-- Main Content -->
    <main class="content-wrapper">
      <div class="container py-4" style="max-width: 700px;">
        <h2 class="page-title mb-4">Notifications</h2>
        <div v-if="loading" class="alert alert-info">Loading notifications...</div>
        <div v-else-if="notifications.length === 0" class="alert alert-secondary">No notifications yet.</div>
        <div v-else>
          <div v-for="n in notifications" :key="n.id" class="card mb-3 shadow-sm notification-card">
            <div class="card-body">
              <h5 class="card-title">{{ n.subject }}</h5>
              <p class="card-text">{{ n.message }}</p>
              <div class="d-flex justify-content-between align-items-center">
                <small class="text-muted">From: {{ n.sender }}</small>
                <small class="text-muted">{{ n.sent_at }}</small>
              </div>
            </div>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script>
// Your script block remains exactly as you posted it!
import axios from "axios";
export default {
  data() {
    return {
      notifications: [],
      loading: true,
      isDarkMode: false
    };
  },
  methods: {
    toggleDarkMode() {
      this.isDarkMode = !this.isDarkMode;
      document.body.classList.toggle('dark-mode');
    }
  },
  async mounted() {
    try {
      const { data } = await axios.get("http://localhost:5000/api/student/notifications", {
        withCredentials: true
      });
      this.notifications = data;
    } catch (err) {
      this.notifications = [];
    } finally {
      this.loading = false;
      this.isDarkMode = document.body.classList.contains('dark-mode');
    }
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
.notification-card {
  border-radius: 14px;
  box-shadow: 0 2px 8px rgba(35,70,166,0.07);
  background: #f8fafc;
  transition: box-shadow 0.18s, transform 0.18s, background 0.18s;
}
.notification-card:hover {
  box-shadow: 0 4px 18px rgba(35,70,166,0.11);
  transform: translateY(-2px) scale(1.01);
  background: #eaf6fb;
}
.card-title {
  font-size: 1.2rem;
  font-weight: bold;
}
.card-text {
  font-size: 1rem;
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
