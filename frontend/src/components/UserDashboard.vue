<template>
  <div class="user-dashboard">
    <!-- Header -->
    <div class="dashboard-header">
      <div class="container">
        <div class="header-content">
          <div class="user-welcome">
            <h1>Welcome back, {{ user.full_name }}! 👋</h1>
            <p>Here's your spiritual journey overview</p>
          </div>
          <div class="header-actions">
            <button @click="refreshData" class="refresh-btn" :disabled="loading">
              🔄 {{ loading ? 'Refreshing...' : 'Refresh' }}
            </button>
          </div>
        </div>
      </div>
    </div>

    <div class="container">
      <!-- Quick Stats -->
      <div class="stats-grid">
        <div class="stat-card">
          <div class="stat-icon">💰</div>
          <div class="stat-info">
            <h3>₦{{ formatMoney(totalGiven) }}</h3>
            <p>Total Given</p>
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">📅</div>
          <div class="stat-info">
            <h3>{{ attendanceCount }}</h3>
            <p>Services Attended</p>
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">🙏</div>
          <div class="stat-info">
            <h3>{{ prayerRequests }}</h3>
            <p>Prayers Submitted</p>
          </div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">👥</div>
          <div class="stat-info">
            <h3>{{ user.department || 'Member' }}</h3>
            <p>Your Department</p>
          </div>
        </div>
      </div>

      <div class="dashboard-content">
        <!-- Left Column -->
        <div class="left-column">
          <!-- Recent Transactions -->
          <div class="section-card">
            <div class="section-header">
              <h2>Recent Giving</h2>
              <button @click="viewAllTransactions" class="view-all-btn">View All</button>
            </div>
            <div class="transactions-list">
              <div v-for="payment in recentPayments" :key="payment.id" class="transaction-item">
                <div class="transaction-info">
                  <div class="transaction-type">{{ payment.payment_type }}</div>
                  <div class="transaction-date">{{ formatDate(payment.created_at) }}</div>
                </div>
                <div class="transaction-amount">
                  ₦{{ formatMoney(payment.amount) }}
                </div>
              </div>
              <div v-if="recentPayments.length === 0" class="empty-state">
                <p>No transactions yet</p>
                <button @click="goToGive" class="btn-outline">Make Your First Gift</button>
              </div>
            </div>
          </div>

          <!-- Upcoming Events -->
          <div class="section-card">
            <div class="section-header">
              <h2>Upcoming Events</h2>
              <button @click="goToEvents" class="view-all-btn">View Calendar</button>
            </div>
            <div class="events-list">
              <div v-for="event in upcomingEvents" :key="event.id" class="event-item">
                <div class="event-date">
                  <span class="date-day">{{ getEventDay(event.start_date) }}</span>
                  <span class="date-month">{{ getEventMonth(event.start_date) }}</span>
                </div>
                <div class="event-details">
                  <h4>{{ event.title }}</h4>
                  <p class="event-time">{{ formatEventTime(event.start_date) }}</p>
                </div>
                <button @click="rsvpEvent(event)" class="rsvp-btn">
                  {{ isRsvped(event) ? '✅ Going' : 'RSVP' }}
                </button>
              </div>
              <div v-if="upcomingEvents.length === 0" class="empty-state">
                <p>No upcoming events</p>
              </div>
            </div>
          </div>
        </div>

        <!-- Right Column -->
        <div class="right-column">
          <!-- Quick Actions -->
          <div class="section-card">
            <h2>Quick Actions</h2>
            <div class="quick-actions-grid">
              <button @click="goToGive" class="action-card give">
                <span class="action-icon">💰</span>
                <span class="action-text">Give Online</span>
              </button>
              <button @click="goToPrayer" class="action-card prayer">
                <span class="action-icon">🙏</span>
                <span class="action-text">Prayer Request</span>
              </button>
              <button @click="goToSermons" class="action-card sermons">
                <span class="action-icon">⚡</span>
                <span class="action-text">Watch Sermons</span>
              </button>
              <button @click="goToMinistries" class="action-card ministries">
                <span class="action-icon">👥</span>
                <span class="action-text">My Ministry</span>
              </button>
              <button @click="updateProfile" class="action-card profile">
                <span class="action-icon">👤</span>
                <span class="action-text">Update Profile</span>
              </button>
              <button @click="downloadStatement" class="action-card statement">
                <span class="action-icon">📄</span>
                <span class="action-text">Giving Statement</span>
              </button>
            </div>
          </div>

          <!-- Spiritual Growth -->
          <div class="section-card">
            <h2>Spiritual Growth</h2>
            <div class="growth-stats">
              <div class="growth-item">
                <div class="growth-label">Bible Reading</div>
                <div class="growth-progress">
                  <div class="progress-bar">
                    <div class="progress-fill" :style="{width: bibleProgress + '%'}"></div>
                  </div>
                  <span class="progress-text">{{ bibleProgress }}%</span>
                </div>
              </div>
              <div class="growth-item">
                <div class="growth-label">Prayer Life</div>
                <div class="growth-progress">
                  <div class="progress-bar">
                    <div class="progress-fill" :style="{width: prayerProgress + '%'}"></div>
                  </div>
                  <span class="progress-text">{{ prayerProgress }}%</span>
                </div>
              </div>
              <div class="growth-item">
                <div class="growth-label">Service</div>
                <div class="growth-progress">
                  <div class="progress-bar">
                    <div class="progress-fill" :style="{width: serviceProgress + '%'}"></div>
                  </div>
                  <span class="progress-text">{{ serviceProgress }}%</span>
                </div>
              </div>
            </div>
            <button @click="viewGrowthPlan" class="btn-outline full-width">
              View Growth Plan
            </button>
          </div>

          <!-- Church Announcements -->
          <div class="section-card">
            <div class="section-header">
              <h2>Announcements</h2>
              <button @click="viewAllAnnouncements" class="view-all-btn">View All</button>
            </div>
            <div class="announcements-list">
              <div v-for="announcement in recentAnnouncements" :key="announcement.id" 
                   class="announcement-item">
                <div class="announcement-badge">New</div>
                <h4>{{ announcement.title }}</h4>
                <p>{{ truncateText(announcement.content, 80) }}</p>
                <span class="announcement-date">{{ formatDate(announcement.created_at) }}</span>
              </div>
              <div v-if="recentAnnouncements.length === 0" class="empty-state">
                <p>No announcements</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Profile Modal -->
    <div v-if="showProfileModal" class="modal-overlay">
      <div class="modal-content">
        <div class="modal-header">
          <h2>Update Profile</h2>
          <button @click="showProfileModal = false" class="close-btn">×</button>
        </div>
        <div class="modal-body">
          <form @submit.prevent="updateUserProfile" class="profile-form">
            <div class="form-group">
              <label>Full Name</label>
              <input type="text" v-model="profileForm.full_name" required>
            </div>
            <div class="form-group">
              <label>Email</label>
              <input type="email" v-model="profileForm.email" required>
            </div>
            <div class="form-group">
              <label>Phone Number</label>
              <input type="tel" v-model="profileForm.phone">
            </div>
            <div class="form-group">
              <label>Department</label>
              <select v-model="profileForm.department" class="department-select">
                <option value="">Select Department</option>
                <option value="Youth">Youth Ministry</option>
                <option value="Women">Women Ministry</option>
                <option value="Men">Men Ministry</option>
                <option value="Choir">Choir</option>
                <option value="Children">Children Ministry</option>
                <option value="Ushering">Ushering</option>
                <option value="Media">Media Team</option>
                <option value="Prayer">Prayer Warriors</option>
                <option value="Evangelism">Evangelism</option>
              </select>
            </div>
            <div class="form-actions">
              <button type="button" @click="showProfileModal = false" class="btn-secondary">
                Cancel
              </button>
              <button type="submit" class="btn-primary" :disabled="updatingProfile">
                {{ updatingProfile ? 'Updating...' : 'Update Profile' }}
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted, computed } from 'vue'
import { useRouter } from 'vue-router'

export default {
  name: 'UserDashboard',
  setup() {
    const router = useRouter()
    const user = ref({})
    const payments = ref([])
    const events = ref([])
    const announcements = ref([])
    const rsvps = ref([])
    const loading = ref(false)
    const showProfileModal = ref(false)
    const updatingProfile = ref(false)

    const profileForm = ref({
      full_name: '',
      email: '',
      phone: '',
      department: ''
    })

    // Sample data
    const samplePayments = [
      { id: 1, payment_type: 'Tithe', amount: 5000, created_at: new Date('2024-01-21') },
      { id: 2, payment_type: 'Offering', amount: 2000, created_at: new Date('2024-01-14') },
      { id: 3, payment_type: 'Building Fund', amount: 10000, created_at: new Date('2024-01-07') }
    ]

    const sampleEvents = [
      {
        id: 1,
        title: 'Sunday Worship Service',
        start_date: getNextSunday(),
        venue: 'Main Auditorium'
      },
      {
        id: 2,
        title: 'Divine Encounter - Tuesday',
        start_date: getNextTuesday(),
        venue: 'Main Auditorium'
      },
      {
        id: 3,
        title: 'Youth Explosion',
        start_date: getNextSaturday(),
        venue: 'Youth Center'
      }
    ]

    const sampleAnnouncements = [
      {
        id: 1,
        title: 'Annual Church Retreat',
        content: 'Join us for our annual spiritual retreat next month. Registration starts this Sunday.',
        created_at: new Date('2024-01-18')
      },
      {
        id: 2,
        title: 'New Members Class',
        content: 'New members class starts this Wednesday. All new members are encouraged to attend.',
        created_at: new Date('2024-01-15')
      }
    ]

    // Computed properties
    const recentPayments = computed(() => {
      return payments.value.slice(0, 5)
    })

    const upcomingEvents = computed(() => {
      const now = new Date()
      return events.value
        .filter(event => new Date(event.start_date) >= now)
        .slice(0, 3)
    })

    const recentAnnouncements = computed(() => {
      return announcements.value.slice(0, 3)
    })

    const totalGiven = computed(() => {
      return payments.value.reduce((sum, payment) => sum + payment.amount, 0)
    })

    const attendanceCount = computed(() => {
      // This would typically come from backend
      return Math.floor(Math.random() * 20) + 5
    })

    const prayerRequests = computed(() => {
      // This would typically come from backend
      return Math.floor(Math.random() * 10) + 1
    })

    // Growth metrics (simulated)
    const bibleProgress = computed(() => Math.floor(Math.random() * 30) + 70)
    const prayerProgress = computed(() => Math.floor(Math.random() * 40) + 60)
    const serviceProgress = computed(() => Math.floor(Math.random() * 50) + 50)

    // Helper functions
    function getNextSunday() {
      const date = new Date()
      date.setDate(date.getDate() + (7 - date.getDay()))
      date.setHours(8, 0, 0, 0)
      return date.toISOString()
    }

    function getNextTuesday() {
      const date = new Date()
      date.setDate(date.getDate() + (2 - date.getDay() + 7) % 7)
      date.setHours(17, 0, 0, 0)
      return date.toISOString()
    }

    function getNextSaturday() {
      const date = new Date()
      date.setDate(date.getDate() + (6 - date.getDay() + 7) % 7)
      date.setHours(15, 0, 0, 0)
      return date.toISOString()
    }

    const formatMoney = (amount) => {
      return new Intl.NumberFormat('en-NG').format(amount)
    }

    const formatDate = (date) => {
      return new Date(date).toLocaleDateString('en-US', {
        month: 'short',
        day: 'numeric'
      })
    }

    const getEventDay = (dateString) => {
      return new Date(dateString).getDate()
    }

    const getEventMonth = (dateString) => {
      return new Date(dateString).toLocaleDateString('en-US', { month: 'short' })
    }

    const formatEventTime = (dateString) => {
      return new Date(dateString).toLocaleTimeString('en-US', {
        hour: 'numeric',
        minute: '2-digit',
        hour12: true
      })
    }

    const truncateText = (text, length) => {
      if (!text) return ''
      return text.length > length ? text.substring(0, length) + '...' : text
    }

    const isRsvped = (event) => {
      return rsvps.value.some(rsvp => rsvp.event_id === event.id)
    }

    // Navigation methods
    const goToGive = () => router.push('/give')
    const goToPrayer = () => router.push('/prayer-request')
    const goToSermons = () => router.push('/sermons')
    const goToMinistries = () => router.push('/ministries')
    const goToEvents = () => router.push('/events')
    const viewAllTransactions = () => router.push('/transactions')
    const viewAllAnnouncements = () => {
      // This would navigate to announcements page
      alert('View all announcements feature coming soon!')
    }

    // Action methods
    const refreshData = async () => {
      loading.value = true
      // Simulate API call
      setTimeout(() => {
        loading.value = false
        alert('Data refreshed!')
      }, 1000)
    }

    const rsvpEvent = (event) => {
      if (isRsvped(event)) {
        // Remove RSVP
        rsvps.value = rsvps.value.filter(rsvp => rsvp.event_id !== event.id)
        alert(`RSVP cancelled for ${event.title}`)
      } else {
        // Add RSVP
        rsvps.value.push({ event_id: event.id, event_title: event.title })
        alert(`RSVP confirmed for ${event.title}!`)
      }
    }

    const updateProfile = () => {
      profileForm.value = { ...user.value }
      showProfileModal.value = true
    }

    const updateUserProfile = async () => {
      updatingProfile.value = true
      // Simulate API call
      setTimeout(() => {
        user.value = { ...profileForm.value }
        localStorage.setItem('user', JSON.stringify(user.value))
        updatingProfile.value = false
        showProfileModal.value = false
        alert('Profile updated successfully!')
      }, 1000)
    }

    const downloadStatement = () => {
      alert('Giving statement download feature coming soon!')
    }

    const viewGrowthPlan = () => {
      alert('Spiritual growth plan feature coming soon!')
    }

    // Fetch data on mount
    const fetchData = async () => {
      loading.value = true
      
      // Simulate API calls
      setTimeout(() => {
        user.value = JSON.parse(localStorage.getItem('user') || '{}')
        payments.value = samplePayments
        events.value = sampleEvents
        announcements.value = sampleAnnouncements
        
        loading.value = false
      }, 500)
    }

    onMounted(() => {
      fetchData()
    })

    return {
      user,
      payments,
      events,
      announcements,
      loading,
      showProfileModal,
      updatingProfile,
      profileForm,
      recentPayments,
      upcomingEvents,
      recentAnnouncements,
      totalGiven,
      attendanceCount,
      prayerRequests,
      bibleProgress,
      prayerProgress,
      serviceProgress,
      formatMoney,
      formatDate,
      getEventDay,
      getEventMonth,
      formatEventTime,
      truncateText,
      isRsvped,
      goToGive,
      goToPrayer,
      goToSermons,
      goToMinistries,
      goToEvents,
      viewAllTransactions,
      viewAllAnnouncements,
      refreshData,
      rsvpEvent,
      updateProfile,
      updateUserProfile,
      downloadStatement,
      viewGrowthPlan
    }
  }
}
</script>

<style scoped>
.user-dashboard {
  min-height: 100vh;
  background: #f8f9fa;
  margin-top:50px;
}

.dashboard-header {
  background: linear-gradient(135deg, #2C3E50 0%, #34495E 100%);
  color: white;
  padding: 2rem 0;
  margin-bottom: 2rem;
}

.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 2rem;
}

.header-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.user-welcome h1 {
  color: #FFD700;
  margin-bottom: 0.5rem;
}

.user-welcome p {
  color: #BDC3C7;
}

.refresh-btn {
  background: rgba(255,255,255,0.1);
  color: white;
  border: 1px solid rgba(255,255,255,0.3);
  padding: 0.75rem 1.5rem;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s ease;
  backdrop-filter: blur(10px);
}

.refresh-btn:hover:not(:disabled) {
  background: rgba(255,255,255,0.2);
}

.refresh-btn:disabled {
  opacity: 0.7;
  cursor: not-allowed;
}

/* Stats Grid */
.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1.5rem;
  margin-bottom: 2rem;
}

.stat-card {
  background: white;
  padding: 1.5rem;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
  display: flex;
  align-items: center;
  gap: 1rem;
  transition: transform 0.3s ease;
}

.stat-card:hover {
  transform: translateY(-5px);
}

.stat-icon {
  font-size: 2.5rem;
  background: #FFD700;
  color: #2C3E50;
  padding: 1rem;
  border-radius: 12px;
  min-width: 70px;
  height: 70px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.stat-info h3 {
  color: #2C3E50;
  margin-bottom: 0.5rem;
  font-size: 1.5rem;
}

.stat-info p {
  color: #7F8C8D;
  font-size: 0.9rem;
}

/* Dashboard Content */
.dashboard-content {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 2rem;
  margin-bottom: 3rem;
}

.section-card {
  background: white;
  padding: 1.5rem;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
  margin-bottom: 1.5rem;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1.5rem;
}

.section-header h2 {
  color: #2C3E50;
  margin: 0;
}

.view-all-btn {
  background: none;
  border: none;
  color: #FFD700;
  font-weight: 600;
  cursor: pointer;
  text-decoration: underline;
}

/* Transactions */
.transactions-list {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.transaction-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1rem;
  background: #f8f9fa;
  border-radius: 8px;
  transition: background 0.3s ease;
}

.transaction-item:hover {
  background: #e9ecef;
}

.transaction-type {
  font-weight: 600;
  color: #2C3E50;
}

.transaction-date {
  color: #7F8C8D;
  font-size: 0.8rem;
}

.transaction-amount {
  font-weight: bold;
  color: #FFD700;
  font-size: 1.1rem;
}

/* Events List */
.events-list {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.event-item {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 1rem;
  background: #f8f9fa;
  border-radius: 8px;
  transition: background 0.3s ease;
}

.event-item:hover {
  background: #e9ecef;
}

.event-date {
  text-align: center;
  min-width: 60px;
}

.date-day {
  display: block;
  font-size: 1.5rem;
  font-weight: bold;
  color: #FFD700;
}

.date-month {
  display: block;
  font-size: 0.8rem;
  color: #7F8C8D;
  text-transform: uppercase;
}

.event-details {
  flex: 1;
}

.event-details h4 {
  color: #2C3E50;
  margin-bottom: 0.25rem;
}

.event-time {
  color: #7F8C8D;
  font-size: 0.9rem;
}

.rsvp-btn {
  background: #FFD700;
  color: #2C3E50;
  border: none;
  padding: 0.5rem 1rem;
  border-radius: 6px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  min-width: 80px;
}

.rsvp-btn:hover {
  transform: translateY(-1px);
  box-shadow: 0 2px 8px rgba(255,215,0,0.3);
}

/* Quick Actions */
.quick-actions-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem;
}

.action-card {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.5rem;
  padding: 1.5rem 1rem;
  border: 2px solid #E8E8E8;
  border-radius: 8px;
  background: white;
  cursor: pointer;
  transition: all 0.3s ease;
}

.action-card:hover {
  transform: translateY(-3px);
  border-color: #FFD700;
  box-shadow: 0 5px 15px rgba(0,0,0,0.1);
}

.action-icon {
  font-size: 2rem;
}

.action-text {
  font-weight: 600;
  color: #2C3E50;
  text-align: center;
  font-size: 0.9rem;
}

/* Growth Stats */
.growth-stats {
  display: flex;
  flex-direction: column;
  gap: 1rem;
  margin-bottom: 1.5rem;
}

.growth-item {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.growth-label {
  color: #2C3E50;
  font-weight: 600;
  font-size: 0.9rem;
}

.growth-progress {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.progress-bar {
  flex: 1;
  height: 8px;
  background: #E8E8E8;
  border-radius: 4px;
  overflow: hidden;
}

.progress-fill {
  height: 100%;
  background: linear-gradient(45deg, #FFD700, #FBC02D);
  border-radius: 4px;
  transition: width 0.3s ease;
}

.progress-text {
  color: #7F8C8D;
  font-size: 0.8rem;
  min-width: 40px;
  text-align: right;
}

.btn-outline {
  background: transparent;
  color: #FFD700;
  border: 2px solid #FFD700;
  padding: 0.75rem 1.5rem;
  border-radius: 6px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  width: 100%;
}

.btn-outline:hover {
  background: #FFD700;
  color: #2C3E50;
}

.full-width {
  width: 100%;
}

/* Announcements */
.announcements-list {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.announcement-item {
  padding: 1rem;
  background: #f8f9fa;
  border-radius: 8px;
  border-left: 4px solid #FFD700;
  position: relative;
}

.announcement-badge {
  position: absolute;
  top: 0.5rem;
  right: 0.5rem;
  background: #FFD700;
  color: #2C3E50;
  padding: 0.25rem 0.5rem;
  border-radius: 12px;
  font-size: 0.7rem;
  font-weight: bold;
}

.announcement-item h4 {
  color: #2C3E50;
  margin-bottom: 0.5rem;
}

.announcement-item p {
  color: #34495E;
  font-size: 0.9rem;
  line-height: 1.4;
  margin-bottom: 0.5rem;
}

.announcement-date {
  color: #7F8C8D;
  font-size: 0.8rem;
}

/* Empty State */
.empty-state {
  text-align: center;
  padding: 2rem;
  color: #7F8C8D;
}

.empty-state p {
  margin-bottom: 1rem;
}

/* Modal */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0,0,0,0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  padding: 2rem;
}

.modal-content {
  background: white;
  border-radius: 12px;
  width: 100%;
  max-width: 500px;
  max-height: 90vh;
  overflow-y: auto;
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1.5rem;
  border-bottom: 1px solid #E8E8E8;
}

.modal-header h2 {
  color: #2C3E50;
  margin: 0;
}

.close-btn {
  background: none;
  border: none;
  font-size: 2rem;
  color: #7F8C8D;
  cursor: pointer;
}

.modal-body {
  padding: 1.5rem;
}

.profile-form {
  display: flex;
  flex-direction: column;
}

.form-group {
  margin-bottom: 1.5rem;
}

.form-group label {
  display: block;
  margin-bottom: 0.5rem;
  color: #2C3E50;
  font-weight: 600;
}

.form-group input,
.form-group select {
  width: 100%;
  padding: 12px 16px;
  border: 2px solid #E8E8E8;
  border-radius: 8px;
  font-size: 1rem;
  transition: all 0.3s ease;
}

.form-group input:focus,
.form-group select:focus {
  outline: none;
  border-color: #FFD700;
  box-shadow: 0 0 0 3px rgba(255,215,0,0.1);
}

.department-select {
  background: white;
  cursor: pointer;
}

.form-actions {
  display: flex;
  gap: 1rem;
  justify-content: flex-end;
  margin-top: 1.5rem;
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

.btn-primary:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(255,215,0,0.3);
}

.btn-primary:disabled {
  opacity: 0.7;
  cursor: not-allowed;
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

@media (max-width: 768px) {
  .dashboard-content {
    grid-template-columns: 1fr;
  }
  
  .header-content {
    flex-direction: column;
    gap: 1rem;
    text-align: center;
  }
  
  .stats-grid {
    grid-template-columns: 1fr;
  }
  
  .quick-actions-grid {
    grid-template-columns: 1fr;
  }
  
  .event-item {
    flex-direction: column;
    text-align: center;
  }
  
  .form-actions {
    flex-direction: column;
  }
}
</style>