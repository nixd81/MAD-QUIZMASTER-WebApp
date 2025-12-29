<template>
  <div class="container py-4">
    <h2 class="mb-4 text-danger">
      <i class="bi bi-trash3-fill me-2"></i>
      Delete Subjects, Chapters, Quizzes, and Questions
    </h2>
    <div class="input-group mb-4">
      <span class="input-group-text bg-danger text-white"><i class="bi bi-search"></i></span>
      <input
        v-model="searchQuery"
        class="form-control"
        placeholder="Search Subject"
      />
    </div>

    <div v-if="filteredSubjects.length === 0" class="alert alert-secondary text-center">
      <i class="bi bi-info-circle"></i> No subjects found.
    </div>

    <div v-for="subject in filteredSubjects" :key="subject.id" class="mb-3">
      <!-- Subject Card -->
      <div class="card shadow-sm border-danger">
        <div class="card-header d-flex align-items-center justify-content-between bg-danger text-white">
          <div class="d-flex align-items-center">
            <button
              class="btn btn-link btn-sm text-white p-0 me-2"
              @click="toggleSubject(subject.id)"
              :aria-label="expandedSubjectId === subject.id ? 'Collapse' : 'Expand'"
              :title="expandedSubjectId === subject.id ? 'Hide Chapters' : 'Show Chapters'"
            >
              <i :class="expandedSubjectId === subject.id ? 'bi bi-caret-down-fill' : 'bi bi-caret-right-fill'"></i>
            </button>
            <span class="fw-bold">{{ subject.name }}</span>
          </div>
          <button
            class="btn btn-outline-light btn-sm"
            @click="confirmDelete('subjects', subject.id, subject.name)"
            title="Delete Subject"
          >
            <i class="bi bi-trash"></i>
          </button>
        </div>
        <div v-if="expandedSubjectId === subject.id" class="card-body bg-light-subtle">
          <!-- Chapters -->
          <div v-if="subject.chapters && subject.chapters.length" class="ps-3">
            <div v-for="chapter in subject.chapters" :key="chapter.id" class="mb-2">
              <div class="d-flex align-items-center justify-content-between">
                <div>
                  <button
                    class="btn btn-link btn-sm text-danger p-0 me-2"
                    @click="toggleChapter(chapter.id)"
                    :aria-label="expandedChapterId === chapter.id ? 'Collapse' : 'Expand'"
                    :title="expandedChapterId === chapter.id ? 'Hide Quizzes' : 'Show Quizzes'"
                  >
                    <i :class="expandedChapterId === chapter.id ? 'bi bi-caret-down-fill' : 'bi bi-caret-right-fill'"></i>
                  </button>
                  <span>{{ chapter.name }}</span>
                </div>
                <button
                  class="btn btn-outline-danger btn-sm"
                  @click="confirmDelete('chapters', chapter.id, chapter.name)"
                  title="Delete Chapter"
                >
                  <i class="bi bi-trash"></i>
                </button>
              </div>
              <!-- Quizzes -->
              <div v-if="expandedChapterId === chapter.id && chapter.quizzes && chapter.quizzes.length" class="ps-4 mt-2">
                <div v-for="quiz in chapter.quizzes" :key="quiz.id" class="mb-2">
                  <div class="d-flex align-items-center justify-content-between">
                    <div>
                      <button
                        class="btn btn-link btn-sm text-danger p-0 me-2"
                        @click="toggleQuiz(quiz.id)"
                        :aria-label="expandedQuizId === quiz.id ? 'Collapse' : 'Expand'"
                        :title="expandedQuizId === quiz.id ? 'Hide Questions' : 'Show Questions'"
                      >
                        <i :class="expandedQuizId === quiz.id ? 'bi bi-caret-down-fill' : 'bi bi-caret-right-fill'"></i>
                      </button>
                      <span>{{ quiz.name }}</span>
                    </div>
                    <button
                      class="btn btn-outline-danger btn-sm"
                      @click="confirmDelete('quizzes', quiz.id, quiz.name)"
                      title="Delete Quiz"
                    >
                      <i class="bi bi-trash"></i>
                    </button>
                  </div>
                  <!-- Questions -->
                  <div v-if="expandedQuizId === quiz.id && quiz.questions && quiz.questions.length" class="ps-4 mt-2">
                    <div
                      v-for="question in quiz.questions"
                      :key="question.id"
                      class="d-flex align-items-center justify-content-between mb-1"
                    >
                      <span class="text-truncate" :title="question.statement">
                        <i class="bi bi-question-circle me-1 text-danger"></i>
                        {{ question.statement.length > 50 ? question.statement.slice(0, 50) + '...' : question.statement }}
                      </span>
                      <button
                        class="btn btn-outline-danger btn-sm"
                        @click="confirmDelete('questions', question.id, question.statement)"
                        title="Delete Question"
                      >
                        <i class="bi bi-trash"></i>
                      </button>
                    </div>
                  </div>
                  <!-- No Questions -->
                  <div v-else-if="expandedQuizId === quiz.id" class="ps-4 text-muted small">
                    <i class="bi bi-exclamation-circle"></i> No questions in this quiz.
                  </div>
                </div>
              </div>
              <!-- No Quizzes -->
              <div v-else-if="expandedChapterId === chapter.id" class="ps-4 text-muted small">
                <i class="bi bi-exclamation-circle"></i> No quizzes in this chapter.
              </div>
            </div>
          </div>
          <!-- No Chapters -->
          <div v-else class="ps-3 text-muted small">
            <i class="bi bi-exclamation-circle"></i> No chapters in this subject.
          </div>
        </div>
      </div>
    </div>

    <!-- Delete Confirmation Modal -->
    <div class="modal fade" tabindex="-1" ref="deleteModal" aria-labelledby="deleteModalLabel">

      <div class="modal-dialog modal-dialog-centered">
        <div class="modal-content border-danger">
          <div class="modal-header bg-danger text-white">
            <h5 class="modal-title" id="deleteModalLabel">
              <i class="bi bi-exclamation-triangle-fill me-2"></i>
              Confirm Deletion
            </h5>
            <button type="button" class="btn-close" @click="closeModal"></button>
          </div>
          <div class="modal-body">
            Are you sure you want to <b>delete</b> this <b>{{ deleteInfo.typeLabel }}</b>?
            <div v-if="deleteInfo.name" class="mt-2">
              <span class="text-danger">{{ deleteInfo.name }}</span>
            </div>
            <div class="alert alert-danger mt-3 mb-0 p-2 small">
              This action cannot be undone!
            </div>
          </div>
          <div class="modal-footer">
            <button type="button" class="btn btn-secondary" @click="closeModal">Cancel</button>
            <button type="button" class="btn btn-danger" @click="deleteItemConfirmed">Delete</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import axios from "axios";

export default {
  data() {
    return {
      subjects: [],
      expandedSubjectId: null,
      expandedChapterId: null,
      expandedQuizId: null,
      searchQuery: "",
      deleteInfo: {
        type: "",
        id: null,
        name: "",
        typeLabel: ""
      }
    };
  },
  computed: {
    filteredSubjects() {
      return this.subjects.filter((subject) =>
        subject.name.toLowerCase().includes(this.searchQuery.toLowerCase())
      );
    },
  },
  methods: {
    // Expand/collapse logic
    toggleSubject(subjectId) {
      if (this.expandedSubjectId === subjectId) {
        this.expandedSubjectId = null;
        this.expandedChapterId = null;
        this.expandedQuizId = null;
      } else {
        this.expandedSubjectId = subjectId;
        this.expandedChapterId = null;
        this.expandedQuizId = null;
        this.fetchChapters(subjectId);
      }
    },
    toggleChapter(chapterId) {
      if (this.expandedChapterId === chapterId) {
        this.expandedChapterId = null;
        this.expandedQuizId = null;
      } else {
        this.expandedChapterId = chapterId;
        this.expandedQuizId = null;
        this.fetchQuizzes(chapterId);
      }
    },
    toggleQuiz(quizId) {
      if (this.expandedQuizId === quizId) {
        this.expandedQuizId = null;
      } else {
        this.expandedQuizId = quizId;
        this.fetchQuestions(quizId);
      }
    },
    // Data fetching
    async fetchSubjects() {
      try {
        const response = await axios.get("http://localhost:5000/api/subjects");
        this.subjects = response.data;
      } catch (error) {
        this.subjects = [];
      }
    },
    async fetchChapters(subjectId) {
      try {
        const response = await axios.get(`http://localhost:5000/api/subjects/${subjectId}/chapters`);
        const subject = this.subjects.find((s) => s.id === subjectId);
        if (subject) subject.chapters = response.data;
      } catch (error) {}
    },
    async fetchQuizzes(chapterId) {
      try {
        const response = await axios.get(`http://localhost:5000/api/chapters/${chapterId}/quizzes`);
        const chapter = this.subjects.flatMap((s) => s.chapters || []).find((c) => c.id === chapterId);
        if (chapter) chapter.quizzes = response.data;
      } catch (error) {}
    },
    async fetchQuestions(quizId) {
      try {
        const response = await axios.get(`http://localhost:5000/api/quizzes/${quizId}/questions`);
        const quiz = this.subjects
          .flatMap((s) => s.chapters || [])
          .flatMap((c) => c.quizzes || [])
          .find((q) => q.id === quizId);
        if (quiz) quiz.questions = response.data;
      } catch (error) {}
    },
    // Delete logic with modal
    confirmDelete(type, id, name) {
      const typeLabels = {
        subjects: "Subject",
        chapters: "Chapter",
        quizzes: "Quiz",
        questions: "Question"
      };
      this.deleteInfo = { type, id, name, typeLabel: typeLabels[type] || type };
      this.openModal();
    },
    async deleteItemConfirmed() {
      try {
        console.log("Deleting", this.deleteInfo);
        await axios.delete(`http://localhost:5000/api/${this.deleteInfo.type}/${this.deleteInfo.id}`,{ withCredentials: true});
        this.closeModal();
        this.fetchSubjects();
      } catch (error) {
        alert("Error deleting " + this.deleteInfo.typeLabel);
        this.closeModal();
      }
    },
    openModal() {
      const modal = this.$refs.deleteModal;
      if (modal) {
        // Bootstrap 5 modal show
        const bsModal = window.bootstrap ? window.bootstrap.Modal.getOrCreateInstance(modal) : null;
        if (bsModal) bsModal.show();
        else modal.style.display = "block";
      }
    },
    closeModal() {
      const modal = this.$refs.deleteModal;
      if (modal) {
        const bsModal = window.bootstrap ? window.bootstrap.Modal.getOrCreateInstance(modal) : null;
        if (bsModal) bsModal.hide();
        else modal.style.display = "none";
      }
      this.deleteInfo = { type: "", id: null, name: "", typeLabel: "" };
    }
  },
  mounted() {
    this.fetchSubjects();
  },
};
</script>

<style scoped>
.card {
  border-width: 2px;
}
.bg-light-subtle {
  background-color: #f8f9fa;
}
.btn-link {
  text-decoration: none;
}
.text-truncate {
  max-width: 350px;
  overflow: hidden;
  text-overflow: ellipsis;
  display: inline-block;
  vertical-align: middle;
}
</style>
