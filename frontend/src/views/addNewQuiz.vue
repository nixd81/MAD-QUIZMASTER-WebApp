<template>
  <div class="container mt-5">
    <h2 class="text-center mb-4">🏆 Add New Quiz</h2>

    <div class="card shadow-lg p-4">
      <form @submit.prevent="submitQuiz">
        <!-- Quiz Details Section -->
        <h5 class="mb-3">📌 Quiz Details</h5>
        <div class="mb-3">
          <label class="form-label">Quiz Title</label>
          <input type="text" class="form-control" v-model="quiz.name" required>
        </div>
        <div class="mb-3">
          <label class="form-label">Subject</label>
          <input type="text" class="form-control" v-model="quiz.subject" required>
        </div>
        <div class="mb-3">
          <label class="form-label">📖 Chapter Name</label>
          <input type="text" class="form-control" v-model="quiz.chapter" required>
        </div>
        <div class="mb-3">
          <label class="form-label">📝 Chapter Description</label>
          <textarea class="form-control" v-model="quiz.description" required></textarea>
        </div>
        <div class="mb-3">
          <label class="form-label">⏳ Quiz Duration (minutes)</label>
          <input type="number" class="form-control" v-model="quiz.duration" required>
        </div>

        <!-- Questions Section -->
        <h5 class="mb-3 mt-4">📝 Questions & Answers</h5>
        <div v-for="(question, index) in quiz.questions" :key="index" class="card p-3 mt-3">
          <h5>Question {{ index + 1 }}</h5>
          <input type="text" class="form-control mb-2" v-model="question.statement" required>
          <div class="row">
           <div v-for="(option, i) in question.options" :key="i" class="col-md-6">
  <div class="form-check">
    <input 
      class="form-check-input" 
      type="radio" 
      :name="'correct' + index" 
      :value="'op' + (i+1)"  
      v-model="question.correct"
    >
    <input 
      type="text" 
      class="form-control mt-1" 
      v-model="question.options[i]" 
      required
    >
  </div>
</div>

          </div>
          <div class="mb-2 mt-3">
            <label class="form-label">⚡ Difficulty Level</label>
            <select class="form-select" v-model="question.difficulty" required>
              <option value="Easy">Easy</option>
              <option value="Medium">Medium</option>
              <option value="Hard">Hard</option>
            </select>
          </div>
        </div>
        <button type="button" class="btn btn-success mt-3" @click="addQuestion">➕ Add Question</button>

        <div class="d-flex justify-content-between mt-4">
          <button type="submit" class="btn btn-primary">✅ Save Quiz</button>
          <button type="button" class="btn btn-secondary">❌ Cancel</button>
        </div>
      </form>
    </div>
  </div>
</template>

<script>
import axios from 'axios';
export default {
  data() {
    return {
      quiz: {
        name: '',
        subject: '',
        chapter: '',
        description: '',
        duration: '',
        questions: []
      }
    };
  },
  methods: {
    addQuestion() {
      console.log(this.quiz.questions)
      this.quiz.questions.push({
        statement: '',
        options: ['', '', '', ''],
        correct: '',
        difficulty: 'Easy'
      });
    },
    async submitQuiz() {
      try {
        await axios.post('http://localhost:5000/add-new-quiz', this.quiz, { withCredentials: true });

        alert('Quiz added successfully!');
      } catch (error) {
        alert('Error adding quiz');
      }
    }
  }
};
</script>

<style>
.container {
  max-width: 800px;
}
</style>
