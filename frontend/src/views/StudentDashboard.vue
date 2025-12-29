<template>
  <div class="dashboard-bg" :class="{ 'dark-bg': isDarkMode }"> <!--dynamically adds a dark background if dark mode is turned on-->
    <!-- Sidebar -->
    <aside class="sidebar-card" id="sidebar-wrapper"> <!--left-side navigation panel-->
      <img src="/ele.png" alt="Quizmit Logo" class="sidebar-logo" />
      <h4 class="sidebar-title">Quizmit</h4>
      <ul class="nav flex-column w-100 mt-3">
        <li class="nav-item" v-for="item in navItems" :key="item.label"><!-- Loop over navItems to render links -->
          <a class="nav-link" @click="item.action"><!--Each nav bar item becomes clickable -->
            <i :class="item.icon + ' me-2'"></i>{{ item.label }}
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
    <main class="content-wrapper" id="page-content-wrapper">
      <div class="container py-4">
        <!-- Search -->
        <div class="input-group mb-4">
          <input 
            type="text" 
            class="form-control search-input" 
            v-model="searchQuery" 
            :placeholder="searchPlaceholder"
            :class="{ 'dark-input': isDarkMode }"
          />
          <button class="btn btn-outline-secondary" @click="clearSearch" v-if="searchQuery">Clear</button><!-- Show Clear button only if there's input -->
        </div>

        <!-- Error -->
        <div v-if="errorMessage" class="alert alert-danger">{{ errorMessage }}</div>

        <!-- Loading -->
        <div v-if="loading" class="text-center">
          <div class="spinner-border text-primary" role="status">
            <span class="visually-hidden">Loading...</span>
          </div>
        </div>

        <!-- Subjects -->
        <div v-if="!loading && filteredSubjects.length > 0" class="row row-cols-1 row-cols-md-2 row-cols-lg-3 g-4">
          <div class="col" v-for="subject in filteredSubjects" :key="subject.id">
            <div class="card h-100 shadow-sm subject-card" @click="goToChapters(subject.id)" style="cursor: pointer;">
              <div class="card-body">
                <h5 class="card-title text-primary">
                  <i class="bi bi-journal-text me-2"></i>{{ subject.name }}
                </h5>
                <p class="card-text">Tap to view available quizzes.</p>
              </div>
            </div>
          </div>
        </div>

        <!-- No Results -->
        <div v-if="!loading && filteredSubjects.length === 0" class="text-muted text-center mt-4">
          No subjects found.
        </div>
      </div>
    </main>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  data() {
    return {
      subjects: [],
      searchQuery: '',
      errorMessage: null,
      loading: true,
      userName: '',
      isDarkMode: false,
      searchPlaceholder: 'Search subjects...',
      navItems: [
        { label: "Dashboard", icon: "bi bi-grid-fill", action: null },
        { label: "Quiz Summary", icon: "bi bi-graph-up-arrow", action: null },
        { label: "Profile", icon: "bi bi-person-circle", action: null },
        { label: "Bookmarked Questions", icon: "bi bi-bookmark-heart", action: null },
        { label: "Notifications", icon: "bi bi-bell-fill", action: null },
        { label: "Help & Support", icon: "bi bi-question-circle", action: null },
        { label: "Toggle Dark Mode", icon: "bi bi-moon-stars-fill", action: null }
      ]
    };
  },
  computed: {
    filteredSubjects() {
      return this.subjects.filter(subject =>
        subject.name.toLowerCase().includes(this.searchQuery.toLowerCase())
      );
    }
  },
  methods: {
    async fetchSubjects() {
      try {
        const response = await axios.get('http://localhost:5000/api/subjects');
        this.subjects = response.data;
      } catch (error) {
        console.error("Error fetching subjects:", error);
        this.errorMessage = 'Failed to load subjects.';
      } finally {
        this.loading = false;
      }
    },
    clearSearch() {
      this.searchQuery = '';
    },
    goToChapters(subjectId) {
      this.$router.push({ name: 'chapters', params: { subjectId } });
    },
    goToProfile() {
      this.$router.push({ name: 'profile' });
    },
    goToSummary() {
      this.$router.push({ name: 'summary' });
    },
    goToDashboard() {
      this.$router.push({ name: 'student-dashboard' });
    },
    goToBookmarks() {
      this.$router.push({ name: 'bookmarks' });
    },
    goToQuizHistory() {
      this.$router.push({ name: 'quiz-history' });
    },
    goToNotifications() {
      this.$router.push({ name: 'notifications' });
    },
    goToHelp() {
      this.$router.push({ name: 'help' });
    },
    toggleDarkMode() {
      this.isDarkMode = !this.isDarkMode;
      if (this.isDarkMode) {
        document.body.classList.add('dark-mode');
        this.searchPlaceholder = 'Search subjects...';
      } else {
        document.body.classList.remove('dark-mode');
        this.searchPlaceholder = 'Search subjects...';
      }
    },
    logout() {
      localStorage.clear();
      this.$router.push('/login');
    },
    loadUserInfo() {
      this.userName = localStorage.getItem("username") || "Student";
    }
  },
  created() {
    this.navItems[0].action = this.goToDashboard;
    this.navItems[1].action = this.goToSummary;
    this.navItems[2].action = this.goToProfile;
    this.navItems[3].action = this.goToBookmarks;
    this.navItems[4].action = this.goToNotifications;
    this.navItems[5].action = this.goToHelp;
    this.navItems[6].action = this.toggleDarkMode;

    this.fetchSubjects();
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
.subject-card {
  border-radius: 16px;
  transition: box-shadow 0.18s, transform 0.18s;
}
.subject-card:hover {
  box-shadow: 0 4px 18px rgba(35,70,166,0.15);
  transform: translateY(-2px) scale(1.01);
}
.profile-btn {
  border-radius: 23px;
  background: #f8fafc;
  color: #2346a6;
  font-weight: 500;
  border: 1px solid #bfc9d1;
  padding: 8px 20px;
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
.input-group {
  margin-bottom: 1rem;
  max-width: 400px;
}
.row-cols-1.row-cols-md-2.row-cols-lg-3.g-4 {
  margin-left: 0;
  margin-right: 0;
  gap: 1rem;
}
/* Dark mode specific styles */
.dashboard-bg.dark-bg .sidebar-card {
  background: #23272b !important;
  color: #e0e0e0 !important;
}
.dashboard-bg.dark-bg .sidebar-title,
.dashboard-bg.dark-bg .nav-link,
.dashboard-bg.dark-bg .logout-btn {
  color: #e0e0e0 !important;
}
.dashboard-bg.dark-bg .subject-card {
  background: #23272b !important;
  color: #e0e0e0 !important;
}
.dashboard-bg.dark-bg .card-title {
  color: #79D7BE !important;
}
.search-input.dark-input {
  background: #23272b !important;
  color: #e0e0e0 !important;
  border-color: #444 !important;
}
.search-input.dark-input::placeholder {
  color: #b0d6ce !important;
  opacity: 1;
}
</style>
