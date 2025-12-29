<template>
  <div class="container py-4">
    <!-- Search & Header -->
    <div class="d-flex justify-content-between align-items-center mb-4">
      <h2 class="mb-0">📚 Learning Content Manager</h2>
      <div class="w-50">
        <div class="input-group">
          <span class="input-group-text"><i class="bi bi-search"></i></span>
          <input 
            v-model="searchQuery" 
            placeholder="Search subjects..." 
            class="form-control"
          >
        </div>
      </div>
    </div>

    <!-- Subjects Section -->
    <div class="card border-0 shadow-sm mb-4">
      <div class="card-header bg-primary text-white">
        <h5 class="mb-0">Subjects</h5>
      </div>
      <div class="card-body">
        <div v-if="filteredSubjects.length === 0" class="text-center py-4 text-muted">
          <i class="bi bi-journal-x fs-1"></i>
          <p class="mt-2">No subjects found</p>
        </div>
        
        <div v-for="subject in filteredSubjects" :key="subject.id" class="mb-3">
          <!-- Subject Card -->
          <div class="card card-hover">
            <div class="card-body">
              <div class="d-flex align-items-start">
                <div class="subject-icon me-3">
                  <i class="bi bi-journal-bookmark fs-3 text-primary"></i>
                </div>
                <div class="flex-grow-1">
                  <input 
                    v-model="subject.name" 
                    class="form-control form-control-lg border-0 bg-light mb-2"
                    placeholder="Subject name"
                  >
                  <div class="d-flex gap-2">
                    <button @click="updateSubject(subject)" class="btn btn-sm btn-success">
                      <i class="bi bi-save me-1"></i> Save
                    </button>
                    <button @click="toggleSubject(subject.id)" class="btn btn-sm btn-outline-primary">
                      <i class="bi bi-list-check me-1"></i> 
                      {{ selectedSubject === subject.id ? 'Hide' : 'View' }} Chapters
                    </button>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <!-- Chapters Section (Collapsible) -->
          <div v-if="selectedSubject === subject.id" class="mt-3 ps-4 border-start border-2 border-light">
            <div class="mb-3">
              <h6 class="mb-0 text-muted">Chapters</h6>
            </div>

            <div v-if="chaptersLoading" class="text-center py-3">
              <div class="spinner-border spinner-border-sm text-primary" role="status"></div>
            </div>
            
            <div v-for="chapter in chapters" :key="chapter.id" class="mb-3">
              <!-- Chapter Card -->
              <div class="card card-hover bg-light">
                <div class="card-body">
                  <div class="d-flex align-items-start">
                    <div class="chapter-icon me-3">
                      <i class="bi bi-journal-text fs-4 text-warning"></i>
                    </div>
                    <div class="flex-grow-1">
                      <input 
                        v-model="chapter.name" 
                        class="form-control border-0 bg-white mb-2" 
                        placeholder="Chapter name"
                      >
                      <textarea 
                        v-model="chapter.desc" 
                        class="form-control border-0 bg-white mb-2" 
                        placeholder="Chapter description"
                        rows="2"
                      ></textarea>
                      <div class="d-flex gap-2">
                        <button @click="updateChapter(chapter)" class="btn btn-sm btn-success">
                          <i class="bi bi-save me-1"></i> Save
                        </button>
                        <button @click="toggleChapter(chapter.id)" class="btn btn-sm btn-outline-warning">
                          <i class="bi bi-collection me-1"></i> 
                          {{ selectedChapter === chapter.id ? 'Hide' : 'View' }} Quizzes
                        </button>
                      </div>
                    </div>
                  </div>
                </div>
              </div>

              <!-- Quizzes Section (Collapsible) -->
              <div v-if="selectedChapter === chapter.id" class="mt-3 ps-4 border-start border-2 border-light">
                <div class="mb-3">
                  <h6 class="mb-0 text-muted">Quizzes</h6>
                </div>

                <div v-if="quizzesLoading" class="text-center py-3">
                  <div class="spinner-border spinner-border-sm text-primary" role="status"></div>
                </div>
                
                <div v-for="quiz in quizzes" :key="quiz.id" class="mb-3">
                  <!-- Quiz Card -->
                  <div class="card card-hover bg-light">
                    <div class="card-body">
                      <div class="d-flex align-items-start">
                        <div class="quiz-icon me-3">
                          <i class="bi bi-question-square fs-4 text-success"></i>
                        </div>
                        <div class="flex-grow-1">
                          <input 
                            v-model="quiz.name" 
                            class="form-control border-0 bg-white mb-2" 
                            placeholder="Quiz name"
                          >
                          <div class="mb-2">
                            <label class="form-label small text-muted mb-0">Duration (minutes)</label>
                            <input 
                              v-model.number="quiz.duration" 
                              type="number" 
                              class="form-control border-0 bg-white" 
                              min="1"
                             
                            >
                          </div>
                          <div class="d-flex gap-2">
                            <button @click="updateQuiz(quiz)" class="btn btn-sm btn-success">
                              <i class="bi bi-save me-1"></i> Save
                            </button>
                            <button @click="toggleQuiz(quiz.id)" class="btn btn-sm btn-outline-success">
                              <i class="bi bi-question-circle me-1"></i> 
                              {{ selectedQuiz === quiz.id ? 'Hide' : 'View' }} Questions
                            </button>
                          </div>
                        </div>
                      </div>
                    </div>
                  </div>

                  <!-- Questions Section (Collapsible) -->
                  <div v-if="selectedQuiz === quiz.id" class="mt-3 ps-4 border-start border-2 border-light">
                    <div class="mb-3">
                      <h6 class="mb-0 text-muted">Questions</h6>
                    </div>

                    <div v-if="questionsLoading" class="text-center py-3">
                      <div class="spinner-border spinner-border-sm text-primary" role="status"></div>
                    </div>
                    
                    <div v-for="(question, qIndex) in questions" :key="question.id" class="mb-3">
                      <!-- Question Card -->
                      <div class="card card-hover bg-light">
                        <div class="card-body">
                          <div class="d-flex align-items-start">
                            <div class="question-icon me-3">
                              <span class="badge bg-dark rounded-circle p-2">Q{{ qIndex+1 }}</span>
                            </div>
                            <div class="flex-grow-1">
                              <textarea 
                                v-model="question.statement" 
                                class="form-control border-0 bg-white mb-2" 
                                placeholder="Question statement"
                                rows="2"
                              ></textarea>
                              
                              <div class="row g-2 mb-3">
                                <div v-for="(_, optIndex) in 4" :key="optIndex" class="col-md-6">
                                  <label class="form-label small text-muted mb-0">
                                    Option {{ optIndex+1 }}
                                    <span v-if="question.correct === 'op'+(optIndex+1)" class="badge bg-success ms-2">
                                      Correct
                                    </span>
                                  </label>
                                  <div class="input-group">
                                    <span class="input-group-text">
                                      <input 
                                        type="radio" 
                                        :value="'op'+(optIndex+1)" 
                                        v-model="question.correct"
                                        class="form-check-input"
                                      >
                                    </span>
                                    <input 
                                      v-model="question['op'+(optIndex+1)]" 
                                      class="form-control border-0 bg-white" 
                                      :placeholder="'Option ' + (optIndex+1)"
                                    >
                                  </div>
                                </div>
                              </div>
                              
                              <div class="d-flex justify-content-between align-items-end">
                                <div class="w-50 me-2">
                                  <label class="form-label small text-muted mb-0">Difficulty</label>
                                  <select v-model="question.difficulty" class="form-select border-0 bg-white">
                                    <option value="easy">Easy</option>
                                    <option value="medium">Medium</option>
                                    <option value="hard">Hard</option>
                                  </select>
                                </div>
                                <button @click="updateQuestion(question)" class="btn btn-sm btn-success">
                                  <i class="bi bi-save me-1"></i> Save
                                </button>
                              </div>
                            </div>
                          </div>
                        </div>
                      </div>
                    </div>
                  </div> <!-- End Questions -->
                </div> <!-- End Quizzes -->
              </div> <!-- End Chapters -->
            </div> <!-- End Subjects -->
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  data() {
    return {
      searchQuery: '',
      subjects: [],
      chapters: [],
      quizzes: [],
      questions: [],
      selectedSubject: null,
      selectedChapter: null,
      selectedQuiz: null,
      chaptersLoading: false,
      quizzesLoading: false,
      questionsLoading: false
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
    toggleSubject(id) {
      if (this.selectedSubject === id) {
        this.selectedSubject = null;
        this.selectedChapter = null;
        this.selectedQuiz = null;
      } else {
        this.selectedSubject = id;
        this.fetchChapters(id);
      }
    },
    toggleChapter(id) {
      if (this.selectedChapter === id) {
        this.selectedChapter = null;
        this.selectedQuiz = null;
      } else {
        this.selectedChapter = id;
        this.fetchQuizzes(id);
      }
    },
    toggleQuiz(id) {
      if (this.selectedQuiz === id) {
        this.selectedQuiz = null;
      } else {
        this.selectedQuiz = id;
        this.fetchQuestions(id);
      }
    },
    async fetchSubjects() {
      try {
        const response = await axios.get("http://localhost:5000/api/subjects");
        this.subjects = response.data;
      } catch (error) {
        console.error("Failed to fetch subjects:", error);
        alert("Error loading subjects");
      }
    },
    async fetchChapters(subjectId) {
      try {
        this.chaptersLoading = true;
        const response = await axios.get(`http://localhost:5000/api/subjects/${subjectId}/chapters`);
        this.chapters = response.data;
      } catch (error) {
        console.error("Failed to fetch chapters:", error);
        alert("Error loading chapters");
      } finally {
        this.chaptersLoading = false;
      }
    },
    async fetchQuizzes(chapterId) {
      try {
        this.quizzesLoading = true;
        const response = await axios.get(`http://localhost:5000/api/chapters/${chapterId}/quizzes`);
        this.quizzes = response.data;
      } catch (error) {
        console.error("Failed to fetch quizzes:", error);
        alert("Error loading quizzes");
      } finally {
        this.quizzesLoading = false;
      }
    },
    async fetchQuestions(quizId) {
      try {
        this.questionsLoading = true;
        const response = await axios.get(`http://localhost:5000/api/quizzes/${quizId}/questions`);
        this.questions = response.data;
      } catch (error) {
        console.error("Failed to fetch questions:", error);
        alert("Error loading questions");
      } finally {
        this.questionsLoading = false;
      }
    },
    async updateSubject(subject) {
      try {
        await axios.put(`http://localhost:5000/api/subjects/${subject.id}`, 
          { name: subject.name },
          { headers: { "Content-Type": "application/json" } }
        );
        alert("Subject updated successfully!");
      } catch (error) {
        console.error("Update failed:", error);
        alert("Error updating subject");
      }
    },
    async updateChapter(chapter) {
      try {
        await axios.put(`http://localhost:5000/api/chapters/${chapter.id}`, chapter);
        alert("Chapter updated successfully!");
      } catch (error) {
        console.error("Update failed:", error);
        alert("Error updating chapter");
      }
    },
    async updateQuiz(quiz) {
      try {
        // Send only editable fields (name, duration is disabled but sent anyway)
        await axios.put(`http://localhost:5000/api/quizzes/${quiz.id}`, {
          name: quiz.name,
          duration: quiz.duration
        });
        alert("Quiz updated successfully!");
      } catch (error) {
        console.error("Update failed:", error);
        alert("Error updating quiz");
      }
    },
    async updateQuestion(question) {
      try {
        await axios.put(`http://localhost:5000/api/questions/${question.id}`, question);
        alert("Question updated successfully!");
      } catch (error) {
        console.error("Update failed:", error);
        alert("Error updating question");
      }
    }
  },
  mounted() {
    this.fetchSubjects();
  }
};
</script>

<style>
.container {
  max-width: 1200px;
}
.card-hover:hover {
  transform: translateY(-2px);
  transition: transform 0.2s;
  box-shadow: 0 0.5rem 1rem rgba(0,0,0,0.05);
}
.subject-icon, .chapter-icon, .quiz-icon, .question-icon {
  min-width: 40px;
}
.bg-light-custom {
  background-color: #f8f9fa;
}
.border-light {
  border-color: #e9ecef !important;
}
</style>
