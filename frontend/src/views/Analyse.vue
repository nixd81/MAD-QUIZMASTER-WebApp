<template>
  <div class="dashboard-bg">
    
    <!-- Main Content -->
    <main class="content-wrapper">
      <div class="container py-4">
        <h2 class="quiz-title mb-4">Quiz Analysis</h2>

        <div v-if="loading" class="text-center">
          <div class="spinner-border text-primary" role="status">
            <span class="visually-hidden">Loading...</span>
          </div>
        </div>
        <div v-else-if="error" class="alert alert-danger text-center">{{ error }}</div>
        <div v-else>
          <h3 class="quiz-title">Quiz: {{ quizName }}</h3>
          <div class="score-summary mb-4">
            <p><strong>Total Questions:</strong> {{ scoreData.total_questions }}</p>
            <p><strong>Correct Answers:</strong> {{ scoreData.correct_answers }}</p>
            <p><strong>Score:</strong> {{ scoreData.score }}%</p>
          </div>

          <h4 class="mt-4">Question Difficulty Breakdown</h4>
          <ul class="text-start mb-4">
            <li
              v-for="(count, difficulty) in scoreData.difficulty_distribution"
              :key="difficulty"
            >
              <strong>{{ difficulty }}:</strong> {{ count }} questions
            </li>
          </ul>

          <h4 class="mt-5">Your Answers:</h4>
          <div
            v-for="(question, index) in scoreData.questions"
            :key="question.id"
            class="card mb-4 shadow-sm analysis-card"
          >
            <div class="card-body">
              <h5 class="card-title mb-2">Q{{ index + 1 }}: {{ question.statement }}</h5>
              <p class="mb-2"><strong>Difficulty:</strong> {{ question.difficulty }}</p>
              <div class="answer-blocks">
                <p>
                  <span>Correct Answer:</span>
                  <strong class="correct">{{ question.correct_answer }}</strong>
                </p>
                <p>
                  <span>Your Answer:</span>
                  <strong
                    :class="{
                      correct: question.user_answer === question.correct_answer,
                      wrong: question.user_answer !== question.correct_answer
                    }"
                  >
                    {{ question.user_answer || 'Not Answered' }}
                  </strong>
                </p>
              </div>
            </div>
          </div>

          <div class="text-center">
            <button @click="goBack" class="logout-btn submit-btn">Back to Home</button>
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
      scoreData: {},
      quizName: '',
      loading: true,
      error: null
    };
  },
  methods: {
    async fetchScoreData() {
      const scoreId = this.$route.params.scoreId;
      try {
        const response = await axios.get(`http://localhost:5000/api/scores/${scoreId}`);
        this.scoreData = response.data;
        this.quizName = response.data.quiz_name;
      } catch (error) {
        console.error('Error fetching score details:', error);
        this.error = 'Failed to load score details.';
      } finally {
        this.loading = false;
      }
    },
    goBack() {
      this.$router.push('/student-dashboard');
    }
  },
  created() {
    this.fetchScoreData();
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
.score-summary {
  background: #f8fafc;
  border-radius: 12px;
  padding: 16px;
  margin-bottom: 18px;
  box-shadow: 0 2px 8px rgba(35,70,166,0.08);
}
.analysis-card {
  border-radius: 16px;
  transition: box-shadow 0.18s, transform 0.18s;
}
.analysis-card:hover {
  box-shadow: 0 4px 18px rgba(35,70,166,0.15);
  transform: translateY(-2px) scale(1.01);
}
.answer-blocks p {
  margin: 5px 0;
}
.correct {
  color: #059669;
}
.wrong {
  color: #e11d48;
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
body.dark-mode .analysis-card,
body.dark-mode .score-summary {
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
</style>