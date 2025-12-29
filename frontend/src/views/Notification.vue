<template>
  <div class="container mt-4" style="max-width: 600px;">
    <h2>Send Notification</h2>
    <form @submit.prevent="sendNotification">
      <div class="mb-3">
        <label class="form-label">Recipient</label>
        <select v-model="recipientType" class="form-select" required>
          <option value="all">All Students</option>
          <option value="student">Specific Student</option>
          <option value="low_score">Students with Score &lt; 40%</option>
        </select>
      </div>
      <div class="mb-3" v-if="recipientType === 'student'">
        <label class="form-label">Student Email</label>
        <input v-model="studentEmail" type="email" class="form-control" placeholder="student@email.com" required />
      </div>
      <div class="mb-3">
        <label class="form-label">Subject</label>
        <input v-model="subject" class="form-control" required />
      </div>
      <div class="mb-3">
        <label class="form-label">Message</label>
        <textarea v-model="message" class="form-control" rows="5" required></textarea>
      </div>
      <button class="btn btn-primary" type="submit">Send</button>
    </form>
    <div v-if="feedback" :class="feedbackClass + ' mt-3'">{{ feedback }}</div>
  </div>
</template>

<script>
import axios from "axios";
export default {
  data() {
    return {
      recipientType: "all",
      studentEmail: "",
      subject: "",
      message: "",
      feedback: "",
      feedbackClass: ""
    };
  },
  methods: {
    async sendNotification() {
      this.feedback = "";
      try {
        await axios.post("http://localhost:5000/api/admin/notify", {
          recipient_type: this.recipientType,
          student_email: this.studentEmail,
          subject: this.subject,
          message: this.message
        }, { withCredentials: true });
        this.feedback = "Notification sent successfully!";
        this.feedbackClass = "alert alert-success";
        this.subject = "";
        this.message = "";
        this.studentEmail = "";
      } catch (err) {
        this.feedback = err.response?.data?.message || "Failed to send notification.";
        this.feedbackClass = "alert alert-danger";
      }
    }
  }
};
</script>
