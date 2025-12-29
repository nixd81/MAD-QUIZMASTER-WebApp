import { createRouter, createWebHistory } from 'vue-router';
import SplashScreen from '../views/SplashScreen.vue';
import RoleSelection from '../views/RoleSelection.vue';
import StudentLogin from '../views/StudentLogin.vue';
import Signup from '../views/Signup.vue';
import StudentDashboard from '../views/StudentDashboard.vue';
import AdminLogin from '../views/AdminLogin.vue';
import AdminDashboard from '../views/AdminDashboard.vue'; 
import addNewQuiz from '../views/addNewQuiz.vue';
import deletePage from '../views/deletePage.vue';
import updatePage from '../views/updatePage.vue';
import quiz from '../views/quiz.vue';
import Analyse from '../views/Analyse.vue';
import Notification from '../views/Notification.vue';
import Summary from '../views/SummaryPage.vue';
import Bookmarks from '../views/Bookmarks.vue';
import Help from '../views/HelpSupport.vue';
import Notifications from '../views/Notifications.vue';
import ProfilePage from '../views/ProfilePage.vue';
import chapters from '../views/chapters.vue';
import QuizPage from '../views/QuizPage.vue';
const routes = [
  { path: '/', component: SplashScreen },
  { path: '/select-role', component: RoleSelection },
  { path: '/login', component: StudentLogin },
  { path: '/register', component: Signup },
  { path: '/student-dashboard', name:'student-dashboard',component: StudentDashboard },
  { path: '/admin-login', component: AdminLogin },
  { path: '/admin-dashboard', component: AdminDashboard },
  { path: '/add-new-quiz', component: addNewQuiz},
  { path: '/deletion-page', component: deletePage},
  { path: '/update-page', component: updatePage},
  { path: '/quizzes/:chapterId', component: quiz, props: true },
  { path: '/send-notification', component:Notification},
   { path: '/profile', name: 'profile', component: ProfilePage },
  { path: '/summary', name: 'summary', component: Summary },
  { path: '/bookmarks', name: 'bookmarks', component: Bookmarks },
  { path: '/notifications', name: 'notifications', component: Notifications },
  { path: '/help', name: 'help', component: Help },
  {
  path: '/chapters/:subjectId',
  name: 'chapters',
  component: chapters, // import chapters from '../views/chapters.vue'
  props: true
},
{
  path:'/quiz/:chapterId',
  name: 'quiz',
  component: quiz,
  props: true
},
{
  path: '/QuizPage/:quizId',
  name: 'QuizPage',
  component: QuizPage,
  props: true
},
{
  path: '/analyse/:scoreId',
  name: 'Analyse',
  component: Analyse, // (import Analyse from '../views/Analyse.vue')
  props: true
}


  
  

];

const router = createRouter({
  history: createWebHistory(),
  routes
});

export default router;