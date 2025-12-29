<template>
  <div class="admin-dashboard">
    <div class="sidebar">
      <img src="/elephant.png" alt="Quizmit Logo" class="logo" />
      <button @click="addNewQuiz" class="menu-button">Add New Quiz</button>
      <button @click="updatePage" class="menu-button">Update Quiz</button>
      <button @click="deletePage" class="menu-button">Deletion Page</button>
      <button @click="Notification" class="menu-button">Notification Page</button>
      <button @click="exportCSV" class="menu-button">Export as CSV</button>


      <button @click="logout" class="menu-button logout">Log out</button>
    </div>
    <div class="main-content">
      <!-- --- DASHBOARD STATS AND GRAPHS --- -->
      <div class="stats-container row mb-4">
        <div class="col-md-3 mb-3">
          <div class="stat-card bg-primary">
            <h5>Total Students</h5>
            <h2>{{ stats.total_students }}</h2>
          </div>
        </div>
        <div class="col-md-3 mb-3">
          <div class="stat-card bg-success">
            <h5>Avg Score</h5>
            <h2>{{ stats.avg_score }}%</h2>
          </div>
        </div>
        <div class="col-md-3 mb-3">
          <div class="stat-card bg-warning">
            <h5>Active Quizzes</h5>
            <h2>{{ stats.active_quizzes }}</h2>
          </div>
        </div>
        <div class="col-md-3 mb-3">
          <div class="stat-card bg-danger">
            <h5>Inactive Students</h5>
            <h2>{{ stats.inactive_students }}</h2>
          </div>
        </div>
      </div>
      <div class="row mb-4">
        <div class="col-md-6 mb-4">
          <div class="chart-card">
            <h4>Monthly Performance Trend</h4>
            <canvas ref="lineChart"></canvas>
          </div>
        </div>
        <div class="col-md-6 mb-4">
          <div class="chart-card">
            <h4>Subject-wise Performance</h4>
            <canvas ref="barChart"></canvas>
          </div>
        </div>
      </div>
      <div class="row mb-4">
        <div class="col-md-6 mb-4">
          <div class="chart-card">
            <h4>Student Activity</h4>
            <canvas ref="pieChart"></canvas>
          </div>
        </div>
        <div class="col-md-6 mb-4">
          <div class="chart-card">
            <h4>Quiz Attempts</h4>
            <canvas ref="doughnutChart"></canvas>
          </div>
        </div>
      </div>
      <!-- --- END DASHBOARD STATS AND GRAPHS --- -->

      <!-- --- STUDENT MANAGEMENT TABLE --- -->
      <h2>Student Management</h2>
      <div class="mb-3">
        <input
          v-model="search"
          class="form-control"
          style="max-width: 300px"
          placeholder="Search by name, email, or phone"
        />
      </div>
      <table class="table table-striped table-hover">
        <thead>
          <tr>
            <th>Name</th><th>Email</th><th>Phone</th><th>DOB</th><th>Qualification</th><th>Status</th><th>Action</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="student in filteredStudents" :key="student.id">
            <td>{{ student.name }}</td>
            <td>{{ student.email }}</td>
            <td>{{ student.phone }}</td>
            <td>{{ student.dob }}</td>
            <td>{{ student.qualification }}</td>
            <td>
              <span :class="student.active ? 'text-success' : 'text-danger'">
                {{ student.active ? 'Active' : 'Inactive' }}
              </span>
            </td>
            <td>
              <button class="btn btn-info btn-sm me-2" @click="showDetails(student)">Details</button>
              <button class="btn btn-danger btn-sm" @click="deleteStudent(student.id)">Delete</button>
            </td>
          </tr>
        </tbody>
      </table>

      <!-- --- STUDENT DETAILS MODAL --- -->
      <div v-if="modalStudent" class="modal-backdrop" @click.self="modalStudent = null">
        <div class="modal-content p-4">
          <h4>Student Details</h4>
          <p><b>Name:</b> {{ modalStudent.name }}</p>
          <p><b>Email:</b> {{ modalStudent.email }}</p>
          <p><b>Phone:</b> {{ modalStudent.phone }}</p>
          <p><b>DOB:</b> {{ modalStudent.dob }}</p>
          <p><b>Qualification:</b> {{ modalStudent.qualification }}</p>
          <p><b>Status:</b> {{ modalStudent.active ? 'Active' : 'Inactive' }}</p>
          <p><b>Highest Score:</b> {{ modalStudent.highest_score }}%</p>
          <p><b>Quizzes Attempted:</b> {{ modalStudent.quiz_count }}</p>
          <div>
            <b>Quiz Info:</b>
            <ul>
              <li v-for="q in modalStudent.quiz_info" :key="q.quiz_id">
                {{ q.quiz_name }}: {{ q.score }}%
              </li>
            </ul>
          </div>
          <button class="btn btn-secondary mt-2" @click="modalStudent = null">Close</button>
        </div>
      </div>
      <!-- --- END MODAL --- -->
    </div>
  </div>
</template>

<script>
import axios from "axios";
import Chart from 'chart.js/auto';

export default {
  data() {
    return {
      students: [],
      search: "",
      modalStudent: null,
      stats: {},
      charts: {
        line: null,
        bar: null,
        pie: null,
        doughnut: null
      }
    };
  },
  computed: {
    filteredStudents() {
      const s = this.search.toLowerCase();
      return this.students.filter(
        (stu) =>
          stu.name.toLowerCase().includes(s) ||
          stu.email.toLowerCase().includes(s) ||
          (stu.phone && stu.phone.includes(s))
      );
    },
  },
  methods: {
    async fetchStudents() {
      const { data } = await axios.get("http://localhost:5000/api/admin/students", {
        withCredentials: true,
      });
      this.students = data.students;
    },
    async fetchStats() {
      try {
        const { data } = await axios.get("http://localhost:5000/api/admin/stats", {
          withCredentials: true,
        });
        this.stats = data;
        this.initCharts(data);
      } catch (error) {
        console.error("Error fetching stats:", error);
      }
    },
    initCharts(chartData) {
      this.destroyCharts();

      // Line Chart - Monthly Performance
      this.charts.line = new Chart(this.$refs.lineChart, {
        type: 'line',
        data: {
          labels: chartData.monthly_performance.labels,
          datasets: [{
            label: 'Average Score',
            data: chartData.monthly_performance.data,
            borderColor: '#4e73df',
            tension: 0.4
          }]
        },
        options: { responsive: true }
      });

      // Bar Chart - Subject Performance
      this.charts.bar = new Chart(this.$refs.barChart, {
        type: 'bar',
        data: {
          labels: chartData.subject_performance.labels,
          datasets: [{
            label: 'Average Score',
            data: chartData.subject_performance.data,
            backgroundColor: '#1cc88a'
          }]
        },
        options: { responsive: true }
      });

      // Pie Chart - Student Activity
      this.charts.pie = new Chart(this.$refs.pieChart, {
        type: 'pie',
        data: {
          labels: ['Active', 'Inactive'],
          datasets: [{
            data: [this.stats.active_students, this.stats.inactive_students],
            backgroundColor: ['#36b9cc', '#f6c23e']
          }]
        },
        options: { responsive: true }
      });

      // Doughnut Chart - Quiz Attempts
      this.charts.doughnut = new Chart(this.$refs.doughnutChart, {
        type: 'doughnut',
        data: {
          labels: chartData.quiz_attempts.labels,
          datasets: [{
            data: chartData.quiz_attempts.data,
            backgroundColor: ['#4e73df', '#1cc88a', '#36b9cc', '#f6c23e']
          }]
        },
        options: { responsive: true }
      });
    },
    destroyCharts() {
      Object.values(this.charts).forEach(chart => {
        if (chart) chart.destroy();
      });
    },
    async exportCSV() {
    try {
      const response = await axios.post(
        "http://localhost:5000/api/admin/export-csv",
        {},
        { responseType: "blob", withCredentials: true }
      );
      // Download the CSV file
      const url = window.URL.createObjectURL(new Blob([response.data]));
      const link = document.createElement("a");
      link.href = url;
      link.setAttribute("download", "user_report.csv");
      document.body.appendChild(link);
      link.click();
      link.remove();
    } catch (error) {
      alert("Export failed.");
    }
  },
    async deleteStudent(id) {
      if (!confirm("Are you sure you want to delete this student?")) return;
      await axios.delete(`http://localhost:5000/api/admin/students/${id}`, {
        withCredentials: true,
      });
      this.fetchStudents();
    },
    async showDetails(student) {
      const { data } = await axios.get(
        `http://localhost:5000/api/admin/students/${student.id}/details`,
        { withCredentials: true }
      );
      this.modalStudent = data;
    },
    deletePage() { this.$router.push("deletion-page"); },
    addNewQuiz() { this.$router.push("add-new-quiz"); },
    logout() { this.$router.push("admin-login"); },
    updatePage() { this.$router.push("update-page"); },
    Notification() { this.$router.push("send-notification");},

  },
  async mounted() {
    await this.fetchStudents();
    await this.fetchStats();
  },
  beforeUnmount() {
    this.destroyCharts();
  }
};
</script>

<style scoped>
.admin-dashboard {
  display: flex;
  height: 100vh;
}
.sidebar {
  width: 20%;
  background-color: #8ed1c2;
  padding: 10px;
  display: flex;
  flex-direction: column;
  align-items: center;
}
.logo {
  width: 80px;
  height: auto;
  margin-bottom: 20px;
}
.menu-button {
  width: 100%;
  padding: 10px;
  margin: 5px 0;
  border: none;
  background-color: #4b8f8c;
  color: white;
  cursor: pointer;
  font-size: 16px;
}
.menu-button:hover {
  background-color: #3a726f;
}
.logout {
  background-color: #d9534f;
}
.logout:hover {
  background-color: #b52b27;
}
.main-content {
  flex-grow: 1;
  background-color: #5f9ea0;
  padding: 40px;
  overflow-y: auto;
}
.stats-container { margin-top: 20px; }
.stat-card {
  padding: 20px;
  border-radius: 8px;
  color: white;
  text-align: center;
}
.chart-card {
  background: white;
  padding: 20px;
  border-radius: 8px;
  box-shadow: 0 0 15px rgba(0,0,0,0.1);
}
.bg-primary { background-color: #4e73df; }
.bg-success { background-color: #1cc88a; }
.bg-warning { background-color: #f6c23e; }
.bg-danger { background-color: #e74a3b; }
.modal-backdrop {
  position: fixed;
  top: 0; left: 0; right: 0; bottom: 0;
  background: rgba(0,0,0,0.5);
  z-index: 999;
  display: flex;
  align-items: center;
  justify-content: center;
}
.modal-content {
  background: #fff;
  border-radius: 8px;
  min-width: 350px;
  max-width: 500px;
}
</style>
