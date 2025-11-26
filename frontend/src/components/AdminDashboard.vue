<template>
  <div class="admin-dashboard">
    <!-- Sidebar -->
    <div class="sidebar">
      <div class="sidebar-header">
        <div class="admin-avatar">
          <img src="../assets/pastor-ademola.jpg" alt="Pastor Ademola">
        </div>
        <div class="admin-info">
          <h3>{{ currentUser?.full_name || 'Admin' }}</h3>
          <p>{{ currentUser?.role || 'Administrator' }}</p>
        </div>
      </div>

      <nav class="sidebar-nav">
        <div class="nav-section">
          <h4>MAIN</h4>
          <a :class="['nav-item', activeTab === 'overview' ? 'active' : '']" 
             @click="setActiveTab('overview')">
            <span class="nav-icon">📊</span>
            <span>Overview</span>
          </a>
          <a :class="['nav-item', activeTab === 'announcements' ? 'active' : '']" 
             @click="setActiveTab('announcements')">
            <span class="nav-icon">📢</span>
            <span>Announcements</span>
          </a>
        </div>

        <div class="nav-section">
          <h4>MANAGEMENT</h4>
          <a :class="['nav-item', activeTab === 'users' ? 'active' : '']" 
             @click="setActiveTab('users')">
            <span class="nav-icon">👥</span>
            <span>Members</span>
            <span class="badge">{{ stats.total_users }}</span>
          </a>
          <a :class="['nav-item', activeTab === 'sermons' ? 'active' : '']" 
             @click="setActiveTab('sermons')">
            <span class="nav-icon">⚡</span>
            <span>Sermons</span>
          </a>
          <a :class="['nav-item', activeTab === 'events' ? 'active' : '']" 
             @click="setActiveTab('events')">
            <span class="nav-icon">📅</span>
            <span>Events</span>
          </a>
          <a :class="['nav-item', activeTab === 'ministries' ? 'active' : '']" 
             @click="setActiveTab('ministries')">
            <span class="nav-icon">🌼</span>
            <span>Ministries</span>
          </a>
        </div>

        <div class="nav-section">
          <h4>FINANCE</h4>
          <a :class="['nav-item', activeTab === 'payments' ? 'active' : '']" 
             @click="setActiveTab('payments')">
            <span class="nav-icon">💰</span>
            <span>Payments</span>
            <span class="badge">{{ stats.total_payments }}</span>
          </a>
          <a :class="['nav-item', activeTab === 'projects' ? 'active' : '']" 
             @click="setActiveTab('projects')">
            <span class="nav-icon">🏗️</span>
            <span>Projects</span>
          </a>
        </div>

        <div class="nav-section">
          <h4>CONTENT</h4>
          <a :class="['nav-item', activeTab === 'gallery' ? 'active' : '']" 
             @click="setActiveTab('gallery')">
            <span class="nav-icon">🖼️</span>
            <span>Gallery</span>
          </a>
          <a :class="['nav-item', activeTab === 'messages' ? 'active' : '']" 
             @click="setActiveTab('messages')">
            <span class="nav-icon">📩</span>
            <span>Messages</span>
            <span class="badge">{{ unreadMessagesCount }}</span>
          </a>
          <a :class="['nav-item', activeTab === 'prayers' ? 'active' : '']" 
             @click="setActiveTab('prayers')">
            <span class="nav-icon">🙏</span>
            <span>Prayer Requests</span>
          </a>
        </div>
      </nav>

      <div class="sidebar-footer">
        <button class="logout-btn" @click="handleLogout">
          <span class="nav-icon">🚪</span>
          <span>Logout</span>
        </button>
      </div>
    </div>

    <!-- Main Content -->
    <div class="main-content">
      <div class="content-header">
        <h1>{{ getPageTitle() }}</h1>
        <div class="header-actions">
          <div class="quick-stats">
            <div class="stat">
              <span class="stat-value">₦{{ formatMoney(stats.total_donations) }}</span>
              <span class="stat-label">Total Donations</span>
            </div>
          </div>
          <button class="notification-btn">
            <span>🔔</span>
          </button>
        </div>
      </div>

      <!-- Overview Tab -->
      <OverviewTab 
        v-if="activeTab === 'overview'"
        :stats="stats"
        @set-active-tab="setActiveTab"
      />

      <!-- Announcements Tab -->
      <AnnouncementsTab 
        v-if="activeTab === 'announcements'"
        :announcements="announcements"
        @refresh-data="fetchData"
      />

      <!-- Users Tab -->
      <UsersTab 
        v-if="activeTab === 'users'"
        :users="users"
        @refresh-data="fetchData"
      />

      <!-- Sermons Tab -->
      <SermonsTab 
        v-if="activeTab === 'sermons'"
        :sermons="sermons"
        @refresh-data="fetchData"
      />

      <!-- Events Tab -->
      <EventsTab 
        v-if="activeTab === 'events'"
        :events="events"
        @refresh-data="fetchData"
      />

      <!-- Ministries Tab -->
      <MinistriesTab 
        v-if="activeTab === 'ministries'"
        :ministries="ministries"
        :users="users"
        @refresh-data="fetchData"
      />

      <!-- Payments Tab -->
      <PaymentsTab 
        v-if="activeTab === 'payments'"
        :payments="payments"
        :projects="projects"
        @refresh-data="fetchData"
      />

      <!-- Projects Tab -->
      <ProjectsTab 
        v-if="activeTab === 'projects'"
        :projects="projects"
        :payments="payments"
        @refresh-data="fetchData"
      />

      <!-- Gallery Tab -->
      <GalleryTab 
        v-if="activeTab === 'gallery'"
        :gallery="gallery"
        :events="events"
        @refresh-data="fetchData"
      />

      <!-- Messages Tab -->
      <MessagesTab 
        v-if="activeTab === 'messages'"
        :messages="messages"
        @refresh-data="fetchData"
      />

      <!-- Prayer Requests Tab -->
      <PrayersTab 
        v-if="activeTab === 'prayers'"
        :prayers="prayers"
        @refresh-data="fetchData"
      />

    </div>
  </div>
</template>

<script>
import { ref, onMounted, computed } from 'vue'
import { useRouter } from 'vue-router'

// Import all tab components
import OverviewTab from '../components/admin/OverviewTab.vue'
import AnnouncementsTab from '../components/admin/AnnouncementsTab.vue'
import UsersTab from '../components/admin/UsersTab.vue'
import SermonsTab from '../components/admin/SermonsTab.vue'
import EventsTab from '../components/admin/EventsTab.vue'
import MinistriesTab from '../components/admin/MinistriesTab.vue'
import PaymentsTab from '../components/admin/PaymentsTab.vue'
import ProjectsTab from '../components/admin/ProjectsTab.vue'
import GalleryTab from '../components/admin/GalleryTab.vue'
import MessagesTab from '../components/admin/MessagesTab.vue'
import PrayersTab from '../components/admin/PrayersTab.vue'

export default {
  name: 'AdminDashboard',
  components: {
    OverviewTab,
    AnnouncementsTab,
    UsersTab,
    SermonsTab,
    EventsTab,
    MinistriesTab,
    PaymentsTab,
    ProjectsTab,
    GalleryTab,
    MessagesTab,
    PrayersTab
  },
  setup() {
    const router = useRouter()
    const activeTab = ref('overview')
    
    // Reactive data
    const stats = ref({
      total_users: 0,
      total_payments: 0,
      total_sermons: 0,
      total_events: 0,
      total_donations: 0,
      payment_breakdown: {}
    })

    const currentUser = ref(null)
    const users = ref([])
    const announcements = ref([])
    const sermons = ref([])
    const events = ref([])
    const ministries = ref([])
    const payments = ref([])
    const projects = ref([])
    const gallery = ref([])
    const messages = ref([])
    const prayers = ref([])

    // Computed
    const unreadMessagesCount = computed(() => {
      return messages.value.filter(msg => !msg.is_read).length
    })

    // Methods
    const setActiveTab = (tab) => {
      activeTab.value = tab
      if (tab !== 'overview') {
        fetchTabData(tab)
      }
    }

    const getPageTitle = () => {
      const titles = {
        overview: 'Dashboard Overview',
        announcements: 'Announcements',
        users: 'Member Management',
        sermons: 'Sermon Management',
        events: 'Event Management',
        ministries: 'Ministry Management',
        payments: 'Payment Records',
        projects: 'Church Projects',
        gallery: 'Media Gallery',
        messages: 'Contact Messages',
        prayers: 'Prayer Requests'
      }
      return titles[activeTab.value] || 'Admin Dashboard'
    }

    const formatMoney = (amount) => {
      return new Intl.NumberFormat('en-NG').format(amount || 0)
    }

    // API Methods
    const fetchWithAuth = async (url) => {
      const token = localStorage.getItem('token')
      const response = await fetch(`http://127.0.0.1:8000${url}`, {
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json'
        }
      })
      
      if (response.status === 401) {
        handleLogout()
        throw new Error('Unauthorized')
      }
      
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`)
      }
      
      return response.json()
    }

    const fetchStats = async () => {
      try {
        const data = await fetchWithAuth('/api/admin/stats')
        stats.value = data
      } catch (error) {
        console.error('Error fetching stats:', error)
      }
    }

    const fetchTabData = async (tab) => {
      try {
        switch (tab) {
          case 'users':
            users.value = await fetchWithAuth('/api/admin/users')
            break
          case 'announcements':
            announcements.value = await fetchWithAuth('/api/announcements')
            break
          case 'sermons':
            sermons.value = await fetchWithAuth('/api/sermons')
            break
          case 'events':
            events.value = await fetchWithAuth('/api/events')
            break
          case 'ministries':
            ministries.value = await fetchWithAuth('/api/ministries')
            break
          case 'payments':
            payments.value = await fetchWithAuth('/api/admin/payments')
            break
          case 'projects':
            projects.value = await fetchWithAuth('/api/projects')
            break
          case 'gallery':
            gallery.value = await fetchWithAuth('/api/gallery')
            break
          case 'messages':
            messages.value = await fetchWithAuth('/api/admin/contacts')
            break
          case 'prayers':
            prayers.value = await fetchWithAuth('/api/prayer-requests')
            break
        }
      } catch (error) {
        console.error(`Error fetching ${tab} data:`, error)
      }
    }

    const fetchData = async () => {
      await fetchStats()
      if (activeTab.value !== 'overview') {
        await fetchTabData(activeTab.value)
      }
    }

    const handleLogout = () => {
      localStorage.removeItem('token')
      localStorage.removeItem('user')
      router.push('/login')
    }

    // Initialize
    onMounted(async () => {
      const userData = localStorage.getItem('user')
      if (userData) {
        currentUser.value = JSON.parse(userData)
      }
      
      await fetchStats()
    })

    return {
      activeTab,
      stats,
      currentUser,
      users,
      announcements,
      sermons,
      events,
      ministries,
      payments,
      projects,
      gallery,
      messages,
      prayers,
      unreadMessagesCount,
      setActiveTab,
      getPageTitle,
      formatMoney,
      fetchData,
      handleLogout
    }
  }
}
</script>

<style scoped>
.admin-dashboard {
  display: flex;
  min-height: 100vh;
  background: #f8f9fa;
  margin-top: 50px;
}

.sidebar {
  width: 280px;
  background: linear-gradient(135deg, #2C3E50 0%, #34495E 100%);
  color: white;
  display: flex;
  flex-direction: column;
}

.sidebar-header {
  padding: 2rem 1.5rem;
  border-bottom: 1px solid rgba(255,255,255,0.1);
}

.admin-avatar img {
  width: 60px;
  height: 60px;
  border-radius: 50%;
  border: 3px solid #FFD700;
  margin-bottom: 1rem;
}

.admin-info h3 {
  font-size: 1.1rem;
  margin-bottom: 0.25rem;
  color: #FFD700;
}

.admin-info p {
  color: #BDC3C7;
  font-size: 0.9rem;
}

.sidebar-nav {
  flex: 1;
  padding: 1.5rem 0;
}

.nav-section {
  margin-bottom: 2rem;
}

.nav-section h4 {
  padding: 0 1.5rem;
  font-size: 0.8rem;
  color: #7F8C8D;
  margin-bottom: 1rem;
  text-transform: uppercase;
  letter-spacing: 1px;
}

.nav-item {
  display: flex;
  align-items: center;
  padding: 0.75rem 1.5rem;
  color: #BDC3C7;
  text-decoration: none;
  transition: all 0.3s ease;
  cursor: pointer;
  border-left: 3px solid transparent;
}

.nav-item:hover {
  background: rgba(255,255,255,0.1);
  color: white;
}

.nav-item.active {
  background: rgba(255,215,0,0.1);
  color: #FFD700;
  border-left-color: #FFD700;
}

.nav-icon {
  margin-right: 1rem;
  font-size: 1.1rem;
}

.badge {
  background: #FFD700;
  color: #2C3E50;
  padding: 0.25rem 0.5rem;
  border-radius: 12px;
  font-size: 0.8rem;
  font-weight: bold;
  margin-left: auto;
}

.sidebar-footer {
  padding: 1.5rem;
  border-top: 1px solid rgba(255,255,255,0.1);
}

.logout-btn {
  display: flex;
  align-items: center;
  width: 100%;
  padding: 0.75rem;
  background: rgba(231, 76, 60, 0.1);
  color: #E74C3C;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.logout-btn:hover {
  background: rgba(231, 76, 60, 0.2);
}

.main-content {
  flex: 1;
  padding: 2rem;
  overflow-y: auto;
}

.content-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
  padding-bottom: 1rem;
  border-bottom: 1px solid #E8E8E8;
}

.content-header h1 {
  color: #2C3E50;
  font-size: 2rem;
}

.header-actions {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.quick-stats {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.stat {
  text-align: right;
}

.stat-value {
  display: block;
  font-size: 1.5rem;
  font-weight: bold;
  color: #FFD700;
}

.stat-label {
  font-size: 0.9rem;
  color: #7F8C8D;
}

.notification-btn {
  background: none;
  border: none;
  font-size: 1.5rem;
  cursor: pointer;
  padding: 0.5rem;
  border-radius: 8px;
  transition: background 0.3s ease;
}

.notification-btn:hover {
  background: #f0f0f0;
}

/* Responsive */
@media (max-width: 1024px) {
  .sidebar {
    width: 250px;
  }
}

@media (max-width: 768px) {
  .admin-dashboard {
    flex-direction: column;
  }
  
  .sidebar {
    width: 100%;
    height: auto;
  }
  
  .content-header {
    flex-direction: column;
    gap: 1rem;
    align-items: flex-start;
  }
}
</style>