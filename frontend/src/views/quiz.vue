<template>
  <div class="dashboard-bg" :class="{ 'dark-bg': isDarkMode }">
    <!-- Sidebar -->
    <aside class="sidebar-card">
      <img :src="logoSrc" alt="Quizmit Logo" class="sidebar-logo" />
      <h4 class="sidebar-title">Quiz Master</h4>
      <ul class="nav flex-column w-100 mt-3">
        <li class="nav-item" v-for="item in navItems" :key="item.label">
          <a class="nav-link" @click="item.action">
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
    <main class="content-wrapper">
      <div class="container py-4">
        <!-- Search -->
        <div class="input-group mb-4">
          <input 
            type="text" 
            class="form-control search-input" 
            v-model="searchQuery" 
            placeholder="Search quizzes..."
            :class="{ 'dark-input': isDarkMode }"
          />
          <button class="btn btn-outline-secondary" @click="clearSearch" v-if="searchQuery">Clear</button>
        </div>

        <!-- Loading -->
        <div v-if="quizzes.length === 0" class="text-center">
          <div class="spinner-border text-primary" role="status">
            <span class="visually-hidden">Loading...</span>
          </div>
        </div>

        <!-- Quizzes -->
        <div v-if="quizzes.length > 0" class="row row-cols-1 row-cols-md-2 row-cols-lg-3 g-4">
          <div class="col" v-for="quiz in filteredQuizzes" :key="quiz.id">
            <div class="card h-100 shadow-sm quiz-card" @click="startQuiz(quiz.id)">
              <div class="card-body">
                <h5 class="card-title text-primary">
                  <i class="bi bi-journal-text me-2"></i>{{ quiz.name }}
                </h5>
                <p class="card-text">Duration: {{ quiz.duration }} minutes</p>
              </div>
            </div>
          </div>
        </div>

        <!-- Error -->
        <div v-if="errorMessage" class="alert alert-danger mt-3">{{ errorMessage }}</div>
      </div>
    </main>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  data() {
    return {
      quizzes: [],
      searchQuery: '',
      errorMessage: null,
      isDarkMode: false,
      logoSrc: '/w_elephant.png',
      navItems: [
        { label: "Dashboard", icon: "bi bi-grid-fill", action: () => this.$router.push({ name: 'student-dashboard' }) },
        { label: "Quiz Summary", icon: "bi bi-graph-up-arrow", action: () => this.$router.push({ name: 'summary' }) },
        { label: "Profile", icon: "bi bi-person-circle", action: () => this.$router.push({ name: 'profile' }) },
        { label: "Bookmarks", icon: "bi bi-bookmark-heart", action: () => this.$router.push({ name: 'bookmarks' }) },
        { label: "Notifications", icon: "bi bi-bell-fill", action: () => this.$router.push({ name: 'notifications' }) },
        { label: "Help", icon: "bi bi-question-circle", action: () => this.$router.push({ name: 'help' }) },
        { label: "Dark Mode", icon: "bi bi-moon-stars-fill", action: this.toggleDarkMode }
      ]
    };
  },
  computed: {
    filteredQuizzes() {
      return this.quizzes.filter(quiz => 
        quiz.name.toLowerCase().includes(this.searchQuery.toLowerCase())
      );
    }
  },
  methods: {
    async fetchQuizzes() {
      const chapterId = this.$route.params.chapterId;
      try {
        const response = await axios.get(`http://localhost:5000/api/chapters/${chapterId}/quizzes`);
        this.quizzes = response.data;
      } catch (error) {
        console.error("Error fetching quizzes:", error);
        this.errorMessage = 'Failed to load quizzes.';
      }
    },
    startQuiz(quizId) {
      this.$router.push({ name: 'QuizPage', params: { quizId } });
    },
    clearSearch() {
      this.searchQuery = '';
    },
    toggleDarkMode() {
      this.isDarkMode = !this.isDarkMode;
      document.body.classList.toggle('dark-mode');
      this.logoSrc = this.isDarkMode ? '/b_elephant.png' : '/w_elephant.png';
      localStorage.setItem('darkMode', this.isDarkMode);
    },
    logout() {
      localStorage.clear();
      this.$router.push('/login');
    }
  },
  created() {
    this.fetchQuizzes();
    this.isDarkMode = localStorage.getItem('darkMode') === 'true';
    if (this.isDarkMode) {
      document.body.classList.add('dark-mode');
      this.logoSrc = '/b_elephant.png';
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
.nav-link:hover {
  background: #eaf6fb;
  color: #18306d;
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
.quiz-card {
  border-radius: 16px;
  transition: box-shadow 0.18s, transform 0.18s;
  cursor: pointer;
}
.quiz-card:hover {
  box-shadow: 0 4px 18px rgba(35,70,166,0.15);
  transform: translateY(-2px) scale(1.01);
}
.content-wrapper {
  flex: 1;
  margin-left: 20px;
  padding-top: 10px;
}
@media (max-width: 700px) {
  .dashboard-bg { flex-direction: column; }
  .sidebar-card {
    width: 100vw;
    border-radius: 0 0 22px 22px;
    padding: 12px 4vw;
    flex-direction: row;
    align-items: center;
  }
  .sidebar-logo { width: 50px; margin-right: 10px; }
  .sidebar-title { margin-bottom: 0; }
}

/* Dark mode styles */
.dark-bg .sidebar-card {
  background: #23272b !important;
}
.dark-bg .nav-link,
.dark-bg .sidebar-title,
.dark-bg .logout-btn {
  color: #e0e0e0 !important;
}
.dark-bg .quiz-card {
  background: #23272b !important;
  color: #e0e0e0 !important;
}
.dark-bg .card-title {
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
