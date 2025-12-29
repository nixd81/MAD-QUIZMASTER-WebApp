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
        <h2 class="page-title mb-4">Bookmarked Questions</h2>
        <div v-if="loading" class="alert alert-info">Loading bookmarks...</div>
        <div v-else>
          <div v-if="bookmarks.length === 0" class="alert alert-warning">No bookmarks found.</div>
          <div v-else>
            <div v-for="subject in bookmarks" :key="subject.subject_id" class="mb-3">
              <div class="card subject-card" @click="toggleSubject(subject.subject_id)">
                <div class="card-body d-flex align-items-center">
                  <h4 class="mb-0 subject-title">
                    <i :class="subject.expanded ? 'bi bi-caret-down-fill' : 'bi bi-caret-right-fill'"></i>
                    {{ subject.subject_name }}
                  </h4>
                </div>
              </div>
              <div v-if="subject.expanded" class="ml-3 mt-2">
                <div v-for="chapter in subject.chapters" :key="chapter.chapter_id" class="mb-2">
                  <div class="card chapter-card" @click.stop="toggleChapter(subject.subject_id, chapter.chapter_id)">
                    <div class="card-body d-flex align-items-center">
                      <h5 class="mb-0 chapter-title">
                        <i :class="chapter.expanded ? 'bi bi-caret-down-fill' : 'bi bi-caret-right-fill'"></i>
                        {{ chapter.chapter_name }}
                      </h5>
                    </div>
                  </div>
                  <div v-if="chapter.expanded" class="ml-3 mt-1">
                    <div v-for="quiz in chapter.quizzes" :key="quiz.quiz_id" class="mb-1">
                      <div class="card quiz-card" @click.stop="toggleQuiz(subject.subject_id, chapter.chapter_id, quiz.quiz_id)">
                        <div class="card-body d-flex align-items-center">
                          <h6 class="mb-0 quiz-title">
                            <i :class="quiz.expanded ? 'bi bi-caret-down-fill' : 'bi bi-caret-right-fill'"></i>
                            {{ quiz.quiz_name }}
                          </h6>
                        </div>
                      </div>
                      <div v-if="quiz.expanded" class="ml-3 mt-1">
                        <ul class="list-group">
                          <li v-for="q in quiz.questions" :key="q.question_id" class="list-group-item">
                            {{ q.statement }}
                          </li>
                        </ul>
                      </div>
                    </div>
                  </div>
                </div>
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

export default {
  data() {
    return {
      bookmarks: [],
      loading: true,
      isDarkMode: false
    };
  },
  methods: {
    async fetchBookmarks() {
      try {
        const { data } = await axios.get('http://localhost:5000/api/bookmarks/structured', {
          withCredentials: true
        });
        // Initialize expanded state for subjects, chapters, quizzes
        this.bookmarks = data.map(subject => ({
          ...subject,
          expanded: false,
          chapters: subject.chapters.map(chapter => ({
            ...chapter,
            expanded: false,
            quizzes: chapter.quizzes.map(quiz => ({
              ...quiz,
              expanded: false
            }))
          }))
        }));
      } catch (error) {
        this.$toast?.error('Failed to load bookmarks');
      } finally {
        this.loading = false;
      }
    },
    toggleSubject(subjectId) {
      const subject = this.bookmarks.find(s => s.subject_id === subjectId);
      if (subject) subject.expanded = !subject.expanded;
    },
    toggleChapter(subjectId, chapterId) {
      const subject = this.bookmarks.find(s => s.subject_id === subjectId);
      if (!subject) return;
      const chapter = subject.chapters.find(c => c.chapter_id === chapterId);
      if (chapter) chapter.expanded = !chapter.expanded;
    },
    toggleQuiz(subjectId, chapterId, quizId) {
      const subject = this.bookmarks.find(s => s.subject_id === subjectId);
      if (!subject) return;
      const chapter = subject.chapters.find(c => c.chapter_id === chapterId);
      if (!chapter) return;
      const quiz = chapter.quizzes.find(q => q.quiz_id === quizId);
      if (quiz) quiz.expanded = !quiz.expanded;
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
}
,    logout() { this.$router.push({ name: 'login' }); }
  },
  mounted() {
    this.fetchBookmarks();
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
.subject-card, .chapter-card, .quiz-card {
  border-radius: 14px;
  box-shadow: 0 2px 8px rgba(35,70,166,0.07);
  margin-bottom: 10px;
  background: #f8fafc;
  cursor: pointer;
  transition: box-shadow 0.18s, transform 0.18s, background 0.18s;
}
.subject-card:hover, .chapter-card:hover, .quiz-card:hover {
  box-shadow: 0 4px 18px rgba(35,70,166,0.11);
  transform: translateY(-2px) scale(1.01);
  background: #eaf6fb;
}
.subject-title, .chapter-title, .quiz-title {
  font-weight: 600;
  margin-bottom: 0;
}
.list-group-item {
  background: #fff3cd;
  border-left: 3px solid #ffc107;
  font-size: 1.05rem;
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
