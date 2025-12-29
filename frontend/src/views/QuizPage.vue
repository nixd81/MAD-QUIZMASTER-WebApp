<template>
  <div class="dashboard-bg">
  

    <!-- Main Content -->
    <main class="content-wrapper" id="page-content-wrapper">
      <div class="container py-4">
        <div class="d-flex justify-content-between align-items-center mb-4">
          <h2 class="quiz-title">{{ quizName }}</h2>
          <span class="badge bg-danger fs-5 timer-badge">Time Left: {{ formattedTime }}</span>
        </div>

        <div v-if="questions.length === 0" class="text-center">
          <div class="spinner-border text-primary" role="status">
            <span class="visually-hidden">Loading...</span>
          </div>
        </div>

        <div v-if="questions.length > 0">
          <div 
            v-for="(question, index) in questions" 
            :key="question.id" 
            class="card mb-4 shadow-sm subject-card"
          >
            <div class="card-body">
              <div class="d-flex justify-content-between align-items-center mb-2">
                <h5 class="card-title mb-0">Q{{ index + 1 }}: {{ question.statement }}</h5>
                <button 
                  class="btn btn-link text-decoration-none p-0"
                  @click="toggleBookmark(question.id)"
                >
                  <i 
                    :class="bookmarkedQuestions.includes(question.id) ? 
                      'bi bi-bookmark-star-fill text-warning' : 
                      'bi bi-bookmark'"
                    style="font-size: 1.5rem;"
                  ></i>
                </button>
              </div>
              <p class="text-muted mb-2"><strong>Difficulty:</strong> {{ question.difficulty }}</p>
              <div class="mt-3">
                <div 
                  class="form-check mb-2"
                  v-for="option in ['op1', 'op2', 'op3', 'op4']" 
                  :key="option"
                >
                  <input 
                    class="form-check-input" 
                    type="radio" 
                    :name="'question_' + question.id" 
                    :value="question[option]" 
                    v-model="answers[question.id]"
                    :id="`q${question.id}_${option}`"
                  />
                  <label class="form-check-label" :for="`q${question.id}_${option}`">
                    {{ question[option] }}
                  </label>
                </div>
              </div>
            </div>
          </div>
        </div>

        <div class="text-center">
          <button class="logout-btn submit-btn" @click="submitQuiz">Submit Quiz</button>
        </div>

        <div v-if="errorMessage" class="alert alert-danger mt-4 text-center">
          {{ errorMessage }}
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
      quizId: null,
      quizName: '',
      questions: [],
      answers: {},
      errorMessage: null,
      timeLeft: 0,
      timer: null,
      bookmarkedQuestions: []
    };
  },
  computed: {
    formattedTime() {
      const minutes = Math.floor(this.timeLeft / 60);
      const seconds = this.timeLeft % 60;
      return `${minutes}:${seconds < 10 ? '0' : ''}${seconds}`;
    }
  },
  methods: {
    async fetchQuestions() {
      this.quizId = this.$route.params.quizId;
      try {
        const response = await axios.get(`http://localhost:5000/api/quizzes/${this.quizId}/question`);
        this.questions = response.data.questions;
        const bookmarksResponse = await axios.get('http://localhost:5000/api/bookmarks', {
          withCredentials: true
        });
        this.bookmarkedQuestions = bookmarksResponse.data.map(b => b.question_id);
        this.quizName = response.data.quiz_name;
        this.timeLeft = response.data.duration * 60;
        this.startTimer();
      } catch (error) {
        console.error("Error fetching questions:", error);
        this.errorMessage = 'Failed to load questions. Please try again later.';
      }
    },
    async toggleBookmark(questionId) {
      try {
        const response = await axios.post('http://localhost:5000/api/bookmark', {
          question_id: questionId
        }, {
          withCredentials: true
        });

        if (response.data.action === 'bookmarked') {
          this.bookmarkedQuestions.push(questionId);
          this.$toast?.success('Question bookmarked');
        } else {
          this.bookmarkedQuestions = this.bookmarkedQuestions.filter(id => id !== questionId);
          this.$toast?.info('Bookmark removed');
        }
      } catch (error) {
        this.$toast?.error('Failed to update bookmark');
      }
    },
    startTimer() {
      this.timer = setInterval(() => {
        if (this.timeLeft > 0) {
          this.timeLeft--;
        } else {
          clearInterval(this.timer);
          alert("Time's up! Submitting quiz...");
          this.submitQuiz();
        }
      }, 1000);
    },
    async submitQuiz() {
      clearInterval(this.timer);

      const userId = localStorage.getItem('user_id');
      if (!userId) {
        this.errorMessage = "User ID is missing. Please log in again.";
        return;
      }

      try {
        const response = await axios.post(`http://localhost:5000/api/quizzes/${this.quizId}/submit`, {
          user_id: userId,
          answers: this.answers
        });

        this.$router.push({ name: 'Analyse', params: { scoreId: response.data.score_id } });
      } catch (error) {
        console.error("Error submitting quiz:", error);
        this.errorMessage = 'Failed to submit quiz. Please try again.';
      }
    }
  },
  created() {
    this.fetchQuestions();
  },
  beforeUnmount() {
    clearInterval(this.timer);
  }
};
</script>

<style scoped>
.dashboard-bg {
  min-height: 100vh;
  background: linear-gradient(135deg, #79D7BE 0%, #b6e2f5 100%);
  display: flex;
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
}
.sidebar-title {
  font-size: 1.3rem;
  font-weight: 700;
  color: #2346a6;
  margin-bottom: 22px;
  letter-spacing: 1px;
}
.content-wrapper {
  flex: 1;
  margin-left: 20px;
  background: transparent;
  min-height: 100vh;
  padding-top: 10px;
}
.quiz-title {
  font-weight: 700;
  color: #2346a6;
}
.timer-badge {
  border-radius: 20px;
  padding: 10px 18px;
  font-weight: 500;
  font-size: 1.1rem;
}
.subject-card {
  border-radius: 16px;
  transition: box-shadow 0.18s, transform 0.18s;
}
.subject-card:hover {
  box-shadow: 0 4px 18px rgba(35,70,166,0.15);
  transform: translateY(-2px) scale(1.01);
}
.submit-btn {
  width: auto;
  padding: 11px 40px;
  border-radius: 18px;
  background: #2346a6;
  color: #fff;
  font-size: 1.1rem;
  font-weight: 500;
  margin-top: 18px;
  cursor: pointer;
  border: none;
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
</style>
<style>
body.dark-mode {
  background-color: #121212 !important;
  color: #e0e0e0 !important;
}
body.dark-mode .sidebar-card {
  background: #23272b !important;
  color: #e0e0e0 !important;
}
body.dark-mode .subject-card {
  background: #23272b !important;
  color: #e0e0e0 !important;
}
body.dark-mode .card-title {
  color: #79D7BE !important;
}
body.dark-mode .submit-btn {
  background: #79d7be !important;
  color: #23272b !important;
}
body.dark-mode .form-check-label {
  color: #e0e0e0 !important;
}
</style>
