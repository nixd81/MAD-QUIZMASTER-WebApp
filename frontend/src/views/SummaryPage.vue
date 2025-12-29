<template>
  <div class="dashboard-bg" :class="{ 'dark-bg': isDarkMode }">
    <!-- Sidebar -->
    <aside class="sidebar-card" id="sidebar-wrapper">
      <img src="/ele.png" alt="Quizmit Logo" class="sidebar-logo" />
      <h4 class="sidebar-title">Quiz Master</h4>
      <ul class="nav flex-column w-100 mt-3">
        <li class="nav-item">
          <a class="nav-link" @click="goToDashboard">
            <i class="bi bi-grid-fill me-2"></i>Dashboard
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
        <h2 class="fixed-black">Welcome, {{ username }}</h2>
        <h4 class="fixed-black">Your Quiz Summary</h4>

        <!-- Search Bar -->
        <div class="input-group mb-4" style="max-width:400px;">
          <input 
            type="text" 
            class="form-control search-input" 
            v-model="searchQuery" 
            placeholder="Search subjects..."
            :class="{ 'dark-input': isDarkMode }"
          />
        </div>

        <!-- Average Scores Chart -->
        <div class="mb-5">
          <h5 class="fixed-black">Subject Average Scores</h5>
          <canvas ref="chart" style="max-height: 300px"></canvas>
        </div>

        <!-- Summary Content -->
        <div v-if="loading" class="text-center">
          <div class="spinner-border text-primary" role="status">
            <span class="visually-hidden">Loading...</span>
          </div>
        </div>
        <div v-else>
          <div v-for="subj in filteredSummary" :key="subj.id" class="mb-4">
            <div class="card subject-card">
              <div class="card-body">
                <h5 @click="subj.expanded = !subj.expanded" style="cursor: pointer">
                  ▶ {{ subj.name }}
                </h5>
                <b-collapse v-model="subj.expanded">
                  <div v-for="ch in subj.chapters" :key="ch.id" class="ml-3">
                    <h6 @click="ch.expanded = !ch.expanded" style="cursor: pointer">
                      ➤ {{ ch.name }}
                    </h6>
                    <b-collapse v-model="ch.expanded">
                      <b-table small :items="ch.quizzes" :fields="quizFields" rounded hover>
                        <template #cell(attempts)="data">
                          {{ data.item.attempts.length }} attempts
                        </template>
                      </b-table>
                    </b-collapse>
                  </div>
                </b-collapse>
              </div>
            </div>
          </div>
        </div>
      </div>
    </main>
  </div>
</template> 
<script>
import axios from 'axios';
import Chart from 'chart.js/auto';
import { BCollapse, BTable } from 'bootstrap-vue-next'
export default {
  data() {
    return {
      username: '',
      summary: [],
      searchQuery: '',
      loading: true,
      isDarkMode: false,
      chartInstance: null,
      quizFields: [
        { key: 'name', label: 'Quiz' },
        { key: 'best_score', label: 'Best Score' },
        { key: 'last_score', label: 'Last Score' },
        { key: 'attempts', label: 'Attempts' }
      ]
    };
  },
  components: {
    BCollapse,
    BTable
  },
  computed: {
    filteredSummary() {
      if (!this.searchQuery) return this.summary;
      const query = this.searchQuery.toLowerCase();
      return this.summary.filter(subj => 
        subj.name.toLowerCase().includes(query)
      );
    },
    subjectAverages() {
      const averages = {};
      this.summary.forEach(subj => {
        const scores = [];
        subj.chapters.forEach(ch => {
          ch.quizzes.forEach(qz => {
            qz.attempts.forEach(att => scores.push(att.score));
          });
        });
        averages[subj.name] = scores.length 
          ? scores.reduce((a, b) => a + b, 0) / scores.length
          : 0;
      });
      return averages;
    }
  },
  methods: {
    async load() {
      try {
        const { data } = await axios.get("http://localhost:5000/api/quiz_summary", {
          withCredentials: true
        });
        this.username = data.user;
        this.summary = data.summary.map(subj => ({ 
          ...subj, 
          expanded: false, 
          chapters: subj.chapters.map(ch => ({ ...ch, expanded: false })) 
        }));
        this.initChart();
      } catch(err) {
        console.error(err);
      } finally {
        this.loading = false;
      }
    },
    initChart() {
      if (this.chartInstance) this.chartInstance.destroy();
      
      const ctx = this.$refs.chart.getContext('2d');
      this.chartInstance = new Chart(ctx, {
        type: 'bar',
        data: {
          labels: Object.keys(this.subjectAverages),
          datasets: [{
            label: 'Average Score (%)',
            data: Object.values(this.subjectAverages),
            backgroundColor: 'rgba(54, 162, 235, 0.5)',
            borderColor: 'rgba(54, 162, 235, 1)',
            borderWidth: 1
          }]
        },
        options: {
          responsive: true,
          scales: {
            y: {
              beginAtZero: true,
              max: 100
            }
          }
        }
      });
    },
    // Navigation methods
    goToDashboard() {
      this.$router.push({ name: 'student-dashboard' });
    }, 
    
    goToBookmarks() {
  this.$router.push({ name: 'bookmarks' });
},

goToNotifications() {
  this.$router.push({ name: 'notifications' });
},
goToHelp() {
  this.$router.push({ name: 'help' });
},
toggleDarkMode() {
  this.isDarkMode = !this.isDarkMode;
  document.body.classList.toggle('dark-mode');
},

    goToProfile() {
      this.$router.push({ name: 'profile' });
    },

   
    logout() {
      this.$router.push({ name: 'login' });
    },
    // Add other navigation methods as needed
  },
  mounted() {
    this.load();
  },
  beforeUnmount() {
    if (this.chartInstance) this.chartInstance.destroy();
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
  margin-bottom: 18px;
}
.subject-card:hover {
  box-shadow: 0 4px 18px rgba(35,70,166,0.15);
  transform: translateY(-2px) scale(1.01);
}
.input-group {
  margin-bottom: 1rem;
  max-width: 400px;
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
.fixed-black
{
  color:black;
}

</style>