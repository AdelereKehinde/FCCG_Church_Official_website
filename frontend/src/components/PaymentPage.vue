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
        @refresh-data="fetchData"
      />

      <!-- Payments Tab -->
      <PaymentsTab 
        v-if="activeTab === 'payments'"
        :payments="payments"
        @refresh-data="fetchData"
      />

      <!-- Projects Tab -->
      <ProjectsTab 
        v-if="activeTab === 'projects'"
        :projects="projects"
        @refresh-data="fetchData"
      />

      <!-- Gallery Tab -->
      <GalleryTab 
        v-if="activeTab === 'gallery'"
        :gallery="gallery"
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
.payment-page {
  min-height: 100vh;
  background: linear-gradient(135deg, #FFF8DC 0%, #FFFFFF 50%, #F0E68C 100%);
  padding: 2rem 0;
}

.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 2rem;
}

.page-header {
  text-align: center;
  margin-bottom: 3rem;
}

.page-header h1 {
  font-size: 3rem;
  color: #2C3E50;
  margin-bottom: 1rem;
}

.page-header p {
  font-size: 1.2rem;
  color: #34495E;
  max-width: 600px;
  margin: 0 auto;
  font-style: italic;
}

.payment-container {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 3rem;
}

/* Payment Options */
.payment-options {
  display: flex;
  flex-direction: column;
  gap: 2rem;
}

.option-section h3,
.project-section h3,
.amount-section h3,
.summary-section h3 {
  color: #2C3E50;
  margin-bottom: 1rem;
  font-size: 1.3rem;
}

.option-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 1rem;
}

.option-card {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 1.5rem;
  background: white;
  border: 2px solid #E8E8E8;
  border-radius: 12px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.option-card:hover {
  border-color: #FFD700;
  transform: translateY(-2px);
}

.option-card.active {
  border-color: #FFD700;
  background: rgba(255, 215, 0, 0.1);
}

.option-icon {
  font-size: 2rem;
  min-width: 50px;
}

.option-content h4 {
  color: #2C3E50;
  margin-bottom: 0.5rem;
}

.option-content p {
  color: #7F8C8D;
  font-size: 0.9rem;
  margin: 0;
}

/* Project Selection */
.project-select {
  width: 100%;
  padding: 12px 16px;
  border: 2px solid #E8E8E8;
  border-radius: 8px;
  font-size: 1rem;
  background: white;
  cursor: pointer;
}

.project-select:focus {
  outline: none;
  border-color: #FFD700;
}

/* Amount Selection */
.amount-options {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 1rem;
  margin-bottom: 1.5rem;
}

.amount-btn {
  padding: 1rem;
  background: white;
  border: 2px solid #E8E8E8;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.amount-btn:hover {
  border-color: #FFD700;
}

.amount-btn.active {
  background: #FFD700;
  border-color: #FFD700;
  color: #2C3E50;
}

.custom-amount {
  position: relative;
}

.custom-amount input {
  width: 100%;
  padding: 12px 16px;
  padding-right: 60px;
  border: 2px solid #E8E8E8;
  border-radius: 8px;
  font-size: 1rem;
}

.custom-amount input:focus {
  outline: none;
  border-color: #FFD700;
}

.currency {
  position: absolute;
  right: 16px;
  top: 50%;
  transform: translateY(-50%);
  color: #7F8C8D;
  font-weight: 600;
}

/* Summary Section */
.summary-details {
  background: #f8f9fa;
  padding: 1.5rem;
  border-radius: 8px;
}

.summary-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0.5rem 0;
  border-bottom: 1px solid #E8E8E8;
}

.summary-item:last-child {
  border-bottom: none;
}

.summary-item.total {
  font-weight: bold;
  font-size: 1.1rem;
}

.total-amount {
  color: #FFD700;
  font-size: 1.2rem;
}

/* Payment Form */
.payment-form-section {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.form-card {
  background: white;
  padding: 2rem;
  border-radius: 12px;
  box-shadow: 0 10px 30px rgba(0,0,0,0.1);
}

.form-card h2 {
  color: #2C3E50;
  margin-bottom: 1.5rem;
  text-align: center;
}

.user-info {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 1rem;
  background: #f8f9fa;
  border-radius: 8px;
  margin-bottom: 1.5rem;
}

.user-avatar {
  width: 50px;
  height: 50px;
  border-radius: 50%;
  background: #FFD700;
  color: #2C3E50;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: bold;
  font-size: 1.1rem;
}

.user-details h4 {
  color: #2C3E50;
  margin-bottom: 0.25rem;
}

.user-details p {
  color: #7F8C8D;
  margin: 0;
  font-size: 0.9rem;
}

.payment-form {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.form-group label {
  color: #2C3E50;
  font-weight: 600;
  font-size: 0.9rem;
}

.form-group input {
  padding: 12px 16px;
  border: 2px solid #E8E8E8;
  border-radius: 8px;
  font-size: 1rem;
  transition: all 0.3s ease;
}

.form-group input:focus {
  outline: none;
  border-color: #FFD700;
  box-shadow: 0 0 0 3px rgba(255,215,0,0.1);
}

.card-element {
  padding: 12px;
  border: 2px solid #E8E8E8;
  border-radius: 8px;
  transition: all 0.3s ease;
}

.card-element.StripeElement--focus {
  border-color: #FFD700;
  box-shadow: 0 0 0 3px rgba(255,215,0,0.1);
}

.error-text {
  color: #E74C3C;
  font-size: 0.8rem;
  margin-top: 0.25rem;
}

.pay-button {
  background: linear-gradient(45deg, #FFD700, #FBC02D);
  color: #2C3E50;
  border: none;
  padding: 16px;
  border-radius: 8px;
  font-size: 1.1rem;
  font-weight: bold;
  cursor: pointer;
  transition: all 0.3s ease;
  margin-top: 1rem;
}

.pay-button:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 10px 25px rgba(255,215,0,0.3);
}

.pay-button:disabled {
  opacity: 0.7;
  cursor: not-allowed;
  transform: none;
}

.pay-button.processing {
  background: #95a5a6;
}

.spinner {
  width: 20px;
  height: 20px;
  border: 2px solid transparent;
  border-top: 2px solid #2C3E50;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  display: inline-block;
  margin-right: 0.5rem;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

.security-notice {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 1rem;
  background: #f8f9fa;
  border-radius: 8px;
  text-align: center;
}

.security-notice p {
  color: #7F8C8D;
  font-size: 0.9rem;
  margin: 0;
}

.lock-icon {
  font-size: 1.2rem;
}

/* Trust Indicators */
.trust-indicators {
  display: flex;
  justify-content: space-around;
  background: white;
  padding: 1.5rem;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
}

.trust-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.5rem;
  text-align: center;
}

.trust-icon {
  font-size: 1.5rem;
}

.trust-item span:last-child {
  color: #7F8C8D;
  font-size: 0.8rem;
  font-weight: 600;
}

/* Success Modal */
.success-modal .modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0,0,0,0.8);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  padding: 2rem;
}

.success-modal .modal-content {
  background: white;
  padding: 3rem;
  border-radius: 12px;
  text-align: center;
  max-width: 500px;
  width: 100%;
}

.success-icon {
  font-size: 4rem;
  margin-bottom: 1rem;
}

.success-modal h2 {
  color: #2C3E50;
  margin-bottom: 1.5rem;
}

.success-details {
  text-align: left;
  margin-bottom: 2rem;
}

.success-details p {
  color: #34495E;
  margin-bottom: 1rem;
  line-height: 1.6;
}

.receipt-info {
  background: #f8f9fa;
  padding: 1rem;
  border-radius: 8px;
  margin-top: 1rem;
}

.receipt-info p {
  margin-bottom: 0.5rem;
  font-size: 0.9rem;
}

.receipt-info p:last-child {
  margin-bottom: 0;
}

.modal-actions {
  display: flex;
  gap: 1rem;
  justify-content: center;
  flex-wrap: wrap;
}

.btn-primary {
  background: linear-gradient(45deg, #FFD700, #FBC02D);
  color: #2C3E50;
  border: none;
  padding: 12px 24px;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(255,215,0,0.3);
}

.btn-secondary {
  background: white;
  color: #2C3E50;
  border: 2px solid #E8E8E8;
  padding: 12px 24px;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-secondary:hover {
  border-color: #FFD700;
  color: #FFD700;
}

.btn-outline {
  background: transparent;
  color: #FFD700;
  border: 2px solid #FFD700;
  padding: 12px 24px;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-outline:hover {
  background: #FFD700;
  color: #2C3E50;
}

/* Responsive Design */
@media (max-width: 768px) {
  .payment-container {
    grid-template-columns: 1fr;
    gap: 2rem;
  }
  
  .amount-options {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .trust-indicators {
    flex-direction: column;
    gap: 1rem;
  }
  
  .modal-actions {
    flex-direction: column;
  }
  
  .page-header h1 {
    font-size: 2.5rem;
  }
}
</style>