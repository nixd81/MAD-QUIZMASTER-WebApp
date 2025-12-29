<template>
  <div class="dashboard-bg">
    <!-- Sidebar -->
    <aside class="sidebar-card" id="sidebar-wrapper">
    <img src="/ele.png" alt="Quizmit Logo" class="sidebar-logo" />
      <h4 class="sidebar-title">Quizmit</h4>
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
        <h2 class="profile-title mb-4">Profile Settings</h2>
        <div class="card mb-4 profile-card">
          <div class="card-body">
            <form @submit.prevent="updateProfile">
              <h4 class="mb-3">Personal Information</h4>
              <div class="row mb-3">
                <div class="col-md-6 mb-3 mb-md-0">
                  <label class="form-label">First Name</label>
                  <input class="form-control" v-model="profile.f_name" />
                </div>
                <div class="col-md-6">
                  <label class="form-label">Last Name</label>
                  <input class="form-control" v-model="profile.l_name" />
                </div>
              </div>
              <div class="row mb-3">
                <div class="col-md-6 mb-3 mb-md-0">
                  <label class="form-label">Username <span class="text-muted small">(Must be unique)</span></label>
                  <input class="form-control" v-model="profile.username" required />
                </div>
                <div class="col-md-6">
                  <label class="form-label">Date of Birth</label>
                  <Datepicker v-model="profile.dob" :format="'yyyy-MM-dd'" />
                </div>
              </div>
              <h4 class="mt-4 mb-3">Contact Information</h4>
              <div class="row mb-3">
                <div class="col-md-6 mb-3 mb-md-0">
                  <label class="form-label">Email <span class="text-muted small">(Must be unique)</span></label>
                  <input class="form-control" v-model="profile.email" type="email" required />
                </div>
                <div class="col-md-6">
                  <label class="form-label">Phone Number</label>
                  <input class="form-control" v-model="profile.p_no" />
                </div>
              </div>
              <div class="mb-3">
                <label class="form-label">Address</label>
                <textarea class="form-control" v-model="profile.address" rows="2"></textarea>
              </div>
              <div class="mb-3">
                <label class="form-label">Qualifications</label>
                <textarea class="form-control" v-model="profile.qualifications" rows="3"></textarea>
              </div>
              <button type="submit" class="submit-btn">Update Profile</button>
            </form>
          </div>
        </div>

        <div class="card profile-card">
          <div class="card-body">
            <h4 class="mb-3">Change Password</h4>
            <form @submit.prevent="changePassword">
              <div class="row">
                <div class="col-md-4 mb-3 mb-md-0">
                  <label class="form-label">Current Password</label>
                  <input class="form-control" v-model="password.current" type="password" required />
                </div>
                <div class="col-md-4 mb-3 mb-md-0">
                  <label class="form-label">New Password</label>
                  <input class="form-control" v-model="password.new" type="password" required />
                </div>
                <div class="col-md-4">
                  <label class="form-label">Confirm New Password</label>
                  <input class="form-control" v-model="password.confirm" type="password" required />
                </div>
              </div>
              <button type="submit" class="submit-btn mt-3" style="background:#ffc107;color:#23272b;">Change Password</button>
            </form>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>



<script>
import axios from 'axios'
import Datepicker from 'vue3-datepicker'

export default {
  components: { Datepicker },
  data() {
    return {
      profile: {
        f_name: '',
        l_name: '',
        username: '',
        email: '',
        p_no: '',
        address: '',
        dob: null, // always null or Date
        qualifications: ''
      },
      password: {
        current: '',
        new: '',
        confirm: ''
      }
      ,
      navItems: [
      { label: "Dashboard", icon: "bi bi-grid-fill", action: () => this.goToDashboard() },
      { label: "Quiz Summary", icon: "bi bi-graph-up-arrow", action: () => this.goToSummary() },
      { label: "Profile", icon: "bi bi-person-circle", action: () => this.goToProfile() },
      { label: "Bookmarked Questions", icon: "bi bi-bookmark-heart", action: () => this.goToBookmarks() },
      { label: "Notifications", icon: "bi bi-bell-fill", action: () => this.goToNotifications() },
      { label: "Help & Support", icon: "bi bi-question-circle", action: () => this.goToHelp() },
      { label: "Toggle Dark Mode", icon: "bi bi-moon-stars-fill", action: () => this.toggleDarkMode() }
    ],
    isDarkMode: false,
    }
  },
  methods: {
    async fetchProfile() {
      try {
        const { data } = await axios.get('http://localhost:5000/api/profile', {
          withCredentials: true
        })
        this.profile = {
          ...data,
          dob: data.dob ? new Date(data.dob) : null
        }
      } catch (error) {
        this.$toast?.error('Failed to load profile')
        // fallback: show error in console
        console.error('Error fetching profile:', error)
      }
    },
    async updateProfile() {
      try {
        const payload = {
          ...this.profile,
          dob: this.profile.dob ? this.profile.dob.toISOString().split('T')[0] : null
        }
        const response = await axios.put('http://localhost:5000/api/profile', payload, {
          withCredentials: true,
          headers: { 'Content-Type': 'application/json' }
        })
        this.$toast?.success(response.data.message || 'Profile updated successfully')
      } catch (error) {
        if (error.response?.status === 409) {
          this.$toast?.error('Phone number already exists')
        } else {
          this.$toast?.error(error.response?.data?.message || 'Update failed')
        }
      }
    },
    async changePassword() {
      if (this.password.new !== this.password.confirm) {
        this.$toast?.error('New passwords do not match')
        return
      }
      try {
        await axios.post('http://localhost:5000/api/change_password', {
          current_password: this.password.current,
          new_password: this.password.new
        }, {
          withCredentials: true
        })
        this.$toast?.success('Password changed successfully')
        this.password = { current: '', new: '', confirm: '' }
      } catch (error) {
        this.$toast?.error(error.response?.data?.message || 'Password change failed')
      }
    },
    goToDashboard() {
      this.$router.push({ name: 'student-dashboard' })
    },
    
    goToSummary() {
      this.$router.push({ name: 'summary' });
    },
   


   
   
    goToBookmarks() {
  this.$router.push({ name: 'bookmarks' });
},
goToQuizHistory() {
  this.$router.push({ name: 'quiz-history' });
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
}

,
    logout() {
      this.$router.push({ name: 'login' })
    }
  },
  created() {
    this.navItems[0].action = this.goToDashboard;
    this.navItems[1].action = this.goToSummary;
    this.navItems[2].action = this.goToProfile;
    this.navItems[3].action = this.goToBookmarks;
    this.navItems[4].action = this.goToNotifications;
    this.navItems[5].action = this.goToHelp;
    this.navItems[6].action = this.toggleDarkMode;

   

  },
  mounted() {
    this.fetchProfile()
  }
}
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
.content-wrapper {
  flex: 1;
  margin-left: 20px;
  background: transparent;
  min-height: 100vh;
  padding-top: 10px;
}
.profile-title {
  font-weight: 700;
  color: #2346a6;
}
.profile-card {
  border-radius: 16px;
  box-shadow: 0 4px 18px rgba(35,70,166,0.08);
  margin-bottom: 24px;
  background: #fff;
  transition: box-shadow 0.18s, transform 0.18s;
}
.profile-card:hover {
  box-shadow: 0 8px 24px rgba(35,70,166,0.13);
  transform: translateY(-2px) scale(1.01);
}
.form-label {
  font-weight: 500;
  color: #2346a6;
}
.submit-btn {
  background: #2346a6;
  color: #fff;
  padding: 11px 40px;
  border-radius: 18px;
  font-size: 1.1rem;
  font-weight: 500;
  border: none;
  margin-top: 12px;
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
body.dark-mode .nav-link,
body.dark-mode .logout-btn {
  color: #e0e0e0 !important;
}
body.dark-mode .profile-card {
  background: #23272b !important;
  color: #e0e0e0 !important;
}
body.dark-mode .form-label {
  color: #79D7BE !important;
}
body.dark-mode .submit-btn {
  background: #79d7be !important;
  color: #23272b !important;
}
</style>

