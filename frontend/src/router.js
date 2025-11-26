import { createRouter, createWebHistory } from 'vue-router'
import LandingPage from './components/LandingPage.vue'

const routes = [
  { 
    path: '/', 
    name: 'Home',
    component: LandingPage 
  },
  { 
    path: '/login', 
    name: 'Login',
    component: () => import('./components/LoginPage.vue')
  },
  { 
    path: '/signup', 
    name: 'Signup',
    component: () => import('./components/SignupPage.vue')
  },
  { 
    path: '/admin/dashboard', 
    name: 'AdminDashboard',
    component: () => import('./components/AdminDashboard.vue'),
    meta: { requiresAuth: true, requiresAdmin: true } 
  },
  { 
    path: '/dashboard', 
    name: 'Dashboard',
    component: () => import('./components/UserDashboard.vue'),
    meta: { requiresAuth: true } 
  },
  { 
    path: '/give', 
    name: 'Give',
    component: () => import('./components/GivePage.vue')
  },
  { 
    path: '/sermons', 
    name: 'Sermons',
    component: () => import('./components/SermonsPage.vue')
  },
  { 
    path: '/ministries', 
    name: 'Ministries',
    component: () => import('./components/MinistriesPage.vue')
  },
  { 
    path: '/events', 
    name: 'Events',
    component: () => import('./components/EventsPage.vue')
  },
  { 
    path: '/gallery', 
    name: 'Gallery',
    component: () => import('./components/GalleryPage.vue')
  },
  { 
    path: '/prayer-request', 
    name: 'PrayerRequest',
    component: () => import('./components/PrayerRequestPage.vue')
  },
  { 
    path: '/contact', 
    name: 'Contact',
    component: () => import('./components/ContactPage.vue')
  },
  { 
    path: '/transactions', 
    name: 'Transactions',
    component: () => import('./components/TransactionsPage.vue'),
    meta: { requiresAuth: true } 
  },
  { 
    path: '/sermons/:id', 
    name: 'SermonDetail',
    component: () => import('./components/SermonsPage.vue')
  },
  { 
    path: '/events/:id', 
    name: 'EventDetail',
    component: () => import('./components/EventsPage.vue')
  },
  { 
    path: '/ministries/:id', 
    name: 'MinistryDetail',
    component: () => import('./components/MinistriesPage.vue')
  },
  { 
    path: '/about', 
    name: 'About',
    component: () => import('./components/AboutPage.vue')
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// Auth guard
router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('token')
  const user = JSON.parse(localStorage.getItem('user') || '{}')

  if (to.meta.requiresAuth && !token) {
    next('/login')
  } else if (to.meta.requiresAdmin && user.role !== 'admin') {
    next('/dashboard')
  } else {
    next()
  }
})

export default router