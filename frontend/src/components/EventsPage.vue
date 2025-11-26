<template>
  <div class="events-page">
    <div class="container">
      <div class="page-header">
        <h1>Church Events & Programs</h1>
        <p>Join us for life-changing programs and fellowship opportunities</p>
      </div>

      <!-- Upcoming Events -->
      <div class="events-section">
        <div class="section-header">
          <h2>Upcoming Events</h2>
          <div class="view-toggle">
            <button :class="['view-btn', viewMode === 'grid' ? 'active' : '']" 
                    @click="viewMode = 'grid'">📱 Grid</button>
            <button :class="['view-btn', viewMode === 'list' ? 'active' : '']" 
                    @click="viewMode = 'list'">📋 List</button>
            <button :class="['view-btn', viewMode === 'calendar' ? 'active' : '']" 
                    @click="viewMode = 'calendar'">📅 Calendar</button>
          </div>
        </div>

        <!-- Grid View -->
        <div v-if="viewMode === 'grid'" class="events-grid">
          <div v-for="event in upcomingEvents" :key="event.id" class="event-card">
            <div class="event-image">
              <img :src="event.image_url || '/default-event.jpg'" :alt="event.title">
              <div class="event-badge" v-if="event.is_featured">Featured</div>
              <div class="event-date-badge">
                <span class="day">{{ getEventDay(event.start_date) }}</span>
                <span class="month">{{ getEventMonth(event.start_date) }}</span>
              </div>
            </div>
            <div class="event-content">
              <h3>{{ event.title }}</h3>
              <div class="event-meta">
                <div class="meta-item">
                  <span class="icon">⏰</span>
                  <span>{{ formatEventTime(event.start_date) }}</span>
                </div>
                <div class="meta-item">
                  <span class="icon">📍</span>
                  <span>{{ event.venue || 'Church Auditorium' }}</span>
                </div>
              </div>
              <p class="event-description">{{ truncateText(event.description, 100) }}</p>
              <div class="event-actions">
                <button @click="viewEvent(event)" class="btn-primary">View Details</button>
                <button @click="rsvpEvent(event)" class="btn-secondary">RSVP</button>
              </div>
            </div>
          </div>
        </div>

        <!-- List View -->
        <div v-if="viewMode === 'list'" class="events-list">
          <div v-for="event in upcomingEvents" :key="event.id" class="event-list-item">
            <div class="event-date">
              <span class="date-day">{{ getEventDay(event.start_date) }}</span>
              <span class="date-month">{{ getEventMonthShort(event.start_date) }}</span>
            </div>
            <div class="event-info">
              <h3>{{ event.title }}</h3>
              <div class="event-meta">
                <span class="time">{{ formatEventTime(event.start_date) }}</span>
                <span class="venue">{{ event.venue || 'Church Auditorium' }}</span>
              </div>
              <p class="event-excerpt">{{ truncateText(event.description, 80) }}</p>
            </div>
            <div class="event-actions">
              <button @click="viewEvent(event)" class="btn-outline">View</button>
              <button @click="rsvpEvent(event)" class="btn-primary">RSVP</button>
            </div>
          </div>
        </div>

        <!-- Calendar View -->
        <div v-if="viewMode === 'calendar'" class="calendar-view">
          <div class="calendar-header">
            <button @click="previousMonth" class="nav-btn">‹</button>
            <h3>{{ currentMonth }} {{ currentYear }}</h3>
            <button @click="nextMonth" class="nav-btn">›</button>
          </div>
          <div class="calendar-grid">
            <div class="calendar-weekdays">
              <div v-for="day in weekdays" :key="day" class="weekday">{{ day }}</div>
            </div>
            <div class="calendar-days">
              <div v-for="day in calendarDays" :key="day.date" 
                   :class="['calendar-day', { 
                     'other-month': !day.isCurrentMonth,
                     'has-event': day.hasEvent,
                     'today': day.isToday
                   }]"
                   @click="day.hasEvent ? viewEventsOnDay(day.date) : null">
                <span class="day-number">{{ day.day }}</span>
                <div v-if="day.hasEvent" class="event-dots">
                  <span v-for="n in Math.min(day.eventCount, 3)" :key="n" class="event-dot"></span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Past Events -->
      <div class="past-events">
        <h2>Past Events</h2>
        <div class="past-events-grid">
          <div v-for="event in pastEvents" :key="event.id" class="past-event-card">
            <img :src="event.image_url || '/default-event.jpg'" :alt="event.title">
            <div class="past-event-content">
              <h4>{{ event.title }}</h4>
              <span class="event-date">{{ formatDate(event.start_date) }}</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Event Modal -->
    <div v-if="selectedEvent" class="event-modal">
      <div class="modal-content">
        <button class="close-btn" @click="selectedEvent = null">×</button>
        <div class="modal-body">
          <div class="event-hero">
            <img :src="selectedEvent.image_url || '/default-event.jpg'" :alt="selectedEvent.title">
            <div class="hero-content">
              <h2>{{ selectedEvent.title }}</h2>
              <div class="event-meta-large">
                <div class="meta-item">
                  <span class="icon">📅</span>
                  <span>{{ formatEventDateTime(selectedEvent.start_date) }}</span>
                </div>
                <div class="meta-item">
                  <span class="icon">📍</span>
                  <span>{{ selectedEvent.venue || 'Church Auditorium' }}</span>
                </div>
              </div>
            </div>
          </div>

          <div class="event-details">
            <div class="detail-section">
              <h3>About This Event</h3>
              <p>{{ selectedEvent.description }}</p>
            </div>

            <div class="action-section">
              <button @click="rsvpEvent(selectedEvent)" class="btn-primary large">
                📝 RSVP for This Event
              </button>
              <button @click="shareEvent(selectedEvent)" class="btn-secondary">
                📤 Share Event
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- RSVP Modal -->
    <div v-if="showRsvpModal" class="rsvp-modal">
      <div class="modal-content">
        <button class="close-btn" @click="showRsvpModal = false">×</button>
        <div class="modal-body">
          <h2>RSVP for {{ rsvpEventData?.title }}</h2>
          <form @submit.prevent="submitRsvp" class="rsvp-form">
            <div class="form-row">
              <div class="form-group">
                <label>Full Name *</label>
                <input type="text" v-model="rsvpForm.name" required>
              </div>
              <div class="form-group">
                <label>Phone Number *</label>
                <input type="tel" v-model="rsvpForm.phone" required>
              </div>
            </div>
            
            <div class="form-group">
              <label>Email Address *</label>
              <input type="email" v-model="rsvpForm.email" required>
            </div>

            <div class="form-group">
              <label>Number of Guests</label>
              <select v-model="rsvpForm.guests">
                <option value="0">Just me</option>
                <option value="1">1 guest</option>
                <option value="2">2 guests</option>
                <option value="3">3 guests</option>
                <option value="4">4+ guests</option>
              </select>
            </div>

            <div class="form-group">
              <label>Special Requirements</label>
              <textarea v-model="rsvpForm.requirements" 
                        placeholder="Any dietary restrictions, accessibility needs, etc."></textarea>
            </div>

            <button type="submit" class="btn-primary" :disabled="submittingRsvp">
              {{ submittingRsvp ? 'Submitting...' : 'Confirm RSVP' }}
            </button>
          </form>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted, computed } from 'vue'

export default {
  name: 'EventsPage',
  setup() {
    const events = ref([])
    const selectedEvent = ref(null)
    const showRsvpModal = ref(false)
    const rsvpEventData = ref(null)
    const viewMode = ref('grid')
    const currentMonth = ref(new Date().getMonth())
    const currentYear = ref(new Date().getFullYear())
    const submittingRsvp = ref(false)

    const rsvpForm = ref({
      name: '',
      phone: '',
      email: '',
      guests: '0',
      requirements: ''
    })

    const weekdays = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']

    const sampleEvents = [
      {
        id: 1,
        title: 'Sunday Worship Service',
        description: 'Join us for our weekly Sunday worship service with powerful preaching, anointed worship, and fellowship. All are welcome!',
        start_date: getNextSunday(),
        venue: 'Main Auditorium',
        is_featured: true,
        image_url: '/sunday-service.jpg'
      },
      {
        id: 2,
        title: 'Divine Encounter - Tuesday',
        description: 'Mid-week spiritual refreshment and Bible study. A time for deeper communion with God and fellowship with believers.',
        start_date: getNextTuesday(),
        venue: 'Main Auditorium',
        is_featured: false,
        image_url: '/divine-encounter.jpg'
      },
      {
        id: 3,
        title: 'Hour of Mercy - Thursday',
        description: 'Special prayer session focusing on God\'s mercy and grace. Experience divine intervention and breakthrough.',
        start_date: getNextThursday(),
        venue: 'Prayer Chapel',
        is_featured: false,
        image_url: '/hour-of-mercy.jpg'
      },
      {
        id: 4,
        title: 'Last Friday Night Vigil',
        description: 'Powerful overnight prayer session. A night of spiritual warfare, deliverance, and breakthrough.',
        start_date: getNextLastFriday(),
        venue: 'Main Auditorium',
        is_featured: true,
        image_url: '/night-vigil.jpg'
      },
      {
        id: 5,
        title: 'Youth Explosion',
        description: 'Special youth program with dynamic worship, relevant teaching, and fun activities for young people.',
        start_date: getNextSaturday(),
        venue: 'Youth Center',
        is_featured: true,
        image_url: '/youth-explosion.jpg'
      }
    ]

    const upcomingEvents = computed(() => {
      const now = new Date()
      return events.value.filter(event => new Date(event.start_date) >= now)
    })

    const pastEvents = computed(() => {
      const now = new Date()
      return events.value.filter(event => new Date(event.start_date) < now).slice(0, 6)
    })

    const calendarDays = computed(() => {
      const year = currentYear.value
      const month = currentMonth.value
      const firstDay = new Date(year, month, 1)
      const lastDay = new Date(year, month + 1, 0)
      const daysInMonth = lastDay.getDate()
      const startingDay = firstDay.getDay()

      const days = []

      // Previous month days
      const prevMonthLastDay = new Date(year, month, 0).getDate()
      for (let i = startingDay - 1; i >= 0; i--) {
        days.push({
          day: prevMonthLastDay - i,
          date: new Date(year, month - 1, prevMonthLastDay - i),
          isCurrentMonth: false,
          hasEvent: false
        })
      }

      // Current month days
      const today = new Date()
      for (let day = 1; day <= daysInMonth; day++) {
        const date = new Date(year, month, day)
        const hasEvent = events.value.some(event => 
          isSameDay(new Date(event.start_date), date)
        )
        days.push({
          day,
          date,
          isCurrentMonth: true,
          hasEvent,
          eventCount: events.value.filter(event => 
            isSameDay(new Date(event.start_date), date)
          ).length,
          isToday: isSameDay(date, today)
        })
      }

      // Next month days
      const totalCells = 42 // 6 weeks
      const nextMonthDays = totalCells - days.length
      for (let day = 1; day <= nextMonthDays; day++) {
        days.push({
          day,
          date: new Date(year, month + 1, day),
          isCurrentMonth: false,
          hasEvent: false
        })
      }

      return days
    })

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

    function getNextThursday() {
      const date = new Date()
      date.setDate(date.getDate() + (4 - date.getDay() + 7) % 7)
      date.setHours(18, 0, 0, 0)
      return date.toISOString()
    }

    function getNextLastFriday() {
      const date = new Date()
      const lastDay = new Date(date.getFullYear(), date.getMonth() + 1, 0)
      const lastFriday = new Date(lastDay)
      lastFriday.setDate(lastDay.getDate() - ((lastDay.getDay() + 2) % 7))
      lastFriday.setHours(22, 0, 0, 0)
      return lastFriday.toISOString()
    }

    function getNextSaturday() {
      const date = new Date()
      date.setDate(date.getDate() + (6 - date.getDay() + 7) % 7)
      date.setHours(15, 0, 0, 0)
      return date.toISOString()
    }

    function isSameDay(date1, date2) {
      return date1.getDate() === date2.getDate() &&
             date1.getMonth() === date2.getMonth() &&
             date1.getFullYear() === date2.getFullYear()
    }

    const fetchEvents = async () => {
      try {
        const response = await fetch('/api/events')
        if (response.ok) {
          events.value = await response.json()
        } else {
          // Fallback to sample data
          events.value = sampleEvents
        }
      } catch (error) {
        console.error('Error fetching events:', error)
        events.value = sampleEvents
      }
    }

    const viewEvent = (event) => {
      selectedEvent.value = event
    }

    const rsvpEvent = (event) => {
      rsvpEventData.value = event
      showRsvpModal.value = true
      
      // Pre-fill form if user is logged in
      const user = JSON.parse(localStorage.getItem('user') || '{}')
      if (user) {
        rsvpForm.value.name = user.full_name || ''
        rsvpForm.value.email = user.email || ''
        rsvpForm.value.phone = user.phone || ''
      }
    }

    const submitRsvp = async () => {
      submittingRsvp.value = true
      
      // Simulate RSVP submission
      setTimeout(() => {
        alert(`Thank you ${rsvpForm.value.name}! Your RSVP for "${rsvpEventData.value.title}" has been received.`)
        showRsvpModal.value = false
        submittingRsvp.value = false
        rsvpForm.value = { name: '', phone: '', email: '', guests: '0', requirements: '' }
      }, 1000)
    }

    const shareEvent = (event) => {
      if (navigator.share) {
        navigator.share({
          title: event.title,
          text: event.description,
          url: window.location.href
        })
      } else {
        navigator.clipboard.writeText(window.location.href)
        alert('Event link copied to clipboard!')
      }
    }

    const getEventDay = (dateString) => {
      return new Date(dateString).getDate()
    }

    const getEventMonth = (dateString) => {
      return new Date(dateString).toLocaleDateString('en-US', { month: 'short' })
    }

    const getEventMonthShort = (dateString) => {
      return new Date(dateString).toLocaleDateString('en-US', { month: 'short' })
    }

    const formatEventTime = (dateString) => {
      return new Date(dateString).toLocaleTimeString('en-US', {
        hour: 'numeric',
        minute: '2-digit',
        hour12: true
      })
    }

    const formatEventDateTime = (dateString) => {
      return new Date(dateString).toLocaleDateString('en-US', {
        weekday: 'long',
        year: 'numeric',
        month: 'long',
        day: 'numeric',
        hour: 'numeric',
        minute: '2-digit',
        hour12: true
      })
    }

    const formatDate = (dateString) => {
      return new Date(dateString).toLocaleDateString('en-US', {
        month: 'short',
        day: 'numeric',
        year: 'numeric'
      })
    }

    const truncateText = (text, length) => {
      if (!text) return ''
      return text.length > length ? text.substring(0, length) + '...' : text
    }

    const previousMonth = () => {
      if (currentMonth.value === 0) {
        currentMonth.value = 11
        currentYear.value--
      } else {
        currentMonth.value--
      }
    }

    const nextMonth = () => {
      if (currentMonth.value === 11) {
        currentMonth.value = 0
        currentYear.value++
      } else {
        currentMonth.value++
      }
    }

    const viewEventsOnDay = (date) => {
      const eventsOnDay = events.value.filter(event => 
        isSameDay(new Date(event.start_date), date)
      )
      if (eventsOnDay.length > 0) {
        selectedEvent.value = eventsOnDay[0]
      }
    }

    onMounted(() => {
      fetchEvents()
    })

    return {
      events,
      upcomingEvents,
      pastEvents,
      selectedEvent,
      showRsvpModal,
      rsvpEventData,
      viewMode,
      currentMonth: computed(() => new Date(currentYear.value, currentMonth.value).toLocaleDateString('en-US', { month: 'long' })),
      currentYear,
      weekdays,
      calendarDays,
      rsvpForm,
      submittingRsvp,
      viewEvent,
      rsvpEvent,
      submitRsvp,
      shareEvent,
      getEventDay,
      getEventMonth,
      getEventMonthShort,
      formatEventTime,
      formatEventDateTime,
      formatDate,
      truncateText,
      previousMonth,
      nextMonth,
      viewEventsOnDay
    }
  }
}
</script>

<style scoped>
.events-page {
  min-height: 100vh;
  background: linear-gradient(135deg, #FFF8DC 0%, #FFFFFF 50%, #F0E68C 100%);
  padding: 2rem 0;
  margin-top:50px;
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
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
}

.section-header h2 {
  color: #2C3E50;
}

.view-toggle {
  display: flex;
  gap: 0.5rem;
}

.view-btn {
  background: white;
  border: 2px solid #E8E8E8;
  padding: 0.5rem 1rem;
  border-radius: 6px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.view-btn.active {
  background: #FFD700;
  border-color: #FFD700;
  color: #2C3E50;
}

/* Grid View */
.events-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
  gap: 2rem;
  margin-bottom: 3rem;
}

.event-card {
  background: white;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
  transition: transform 0.3s ease;
}

.event-card:hover {
  transform: translateY(-5px);
}

.event-image {
  position: relative;
  height: 200px;
  overflow: hidden;
}

.event-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.event-badge {
  position: absolute;
  top: 1rem;
  left: 1rem;
  background: #FFD700;
  color: #2C3E50;
  padding: 0.5rem 1rem;
  border-radius: 20px;
  font-size: 0.8rem;
  font-weight: bold;
}

.event-date-badge {
  position: absolute;
  top: 1rem;
  right: 1rem;
  background: rgba(44, 62, 80, 0.9);
  color: white;
  padding: 0.75rem;
  border-radius: 8px;
  text-align: center;
  min-width: 60px;
}

.date-day {
  display: block;
  font-size: 1.5rem;
  font-weight: bold;
  line-height: 1;
}

.date-month {
  display: block;
  font-size: 0.8rem;
  text-transform: uppercase;
}

.event-content {
  padding: 1.5rem;
}

.event-content h3 {
  color: #2C3E50;
  margin-bottom: 1rem;
  font-size: 1.2rem;
}

.event-meta {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  margin-bottom: 1rem;
}

.meta-item {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  color: #34495E;
  font-size: 0.9rem;
}

.event-description {
  color: #555;
  line-height: 1.5;
  margin-bottom: 1.5rem;
  font-size: 0.9rem;
}

.event-actions {
  display: flex;
  gap: 0.5rem;
}

.btn-primary {
  background: linear-gradient(45deg, #FFD700, #FBC02D);
  color: #2C3E50;
  border: none;
  padding: 10px 16px;
  border-radius: 6px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  flex: 1;
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(255,215,0,0.3);
}

.btn-primary.large {
  padding: 12px 24px;
  font-size: 1.1rem;
}

.btn-secondary {
  background: white;
  color: #2C3E50;
  border: 2px solid #E8E8E8;
  padding: 10px 16px;
  border-radius: 6px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  flex: 1;
}

.btn-secondary:hover {
  border-color: #FFD700;
  color: #FFD700;
}

.btn-outline {
  background: transparent;
  color: #2C3E50;
  border: 2px solid #E8E8E8;
  padding: 8px 16px;
  border-radius: 6px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-outline:hover {
  border-color: #FFD700;
  color: #FFD700;
}

/* List View */
.events-list {
  display: flex;
  flex-direction: column;
  gap: 1rem;
  margin-bottom: 3rem;
}

.event-list-item {
  display: grid;
  grid-template-columns: auto 1fr auto;
  gap: 1.5rem;
  align-items: center;
  background: white;
  padding: 1.5rem;
  border-radius: 12px;
  box-shadow: 0 2px 10px rgba(0,0,0,0.1);
  transition: transform 0.3s ease;
}

.event-list-item:hover {
  transform: translateX(5px);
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

.event-info h3 {
  color: #2C3E50;
  margin-bottom: 0.5rem;
}

.event-meta {
  display: flex;
  gap: 1rem;
  margin-bottom: 0.5rem;
  font-size: 0.9rem;
  color: #34495E;
}

.event-excerpt {
  color: #555;
  font-size: 0.9rem;
}

.event-actions {
  display: flex;
  gap: 0.5rem;
}

/* Calendar View */
.calendar-view {
  background: white;
  border-radius: 12px;
  padding: 1.5rem;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
  margin-bottom: 3rem;
}

.calendar-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1.5rem;
}

.calendar-header h3 {
  color: #2C3E50;
  margin: 0;
}

.nav-btn {
  background: #FFD700;
  border: none;
  padding: 0.5rem 1rem;
  border-radius: 6px;
  cursor: pointer;
  font-size: 1.2rem;
  color: #2C3E50;
}

.calendar-grid {
  display: grid;
  grid-template-rows: auto 1fr;
}

.calendar-weekdays {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  gap: 1px;
  margin-bottom: 1px;
}

.weekday {
  background: #f8f9fa;
  padding: 1rem;
  text-align: center;
  font-weight: 600;
  color: #2C3E50;
  font-size: 0.9rem;
}

.calendar-days {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  gap: 1px;
}

.calendar-day {
  background: #f8f9fa;
  padding: 0.75rem;
  min-height: 80px;
  cursor: pointer;
  transition: all 0.3s ease;
  border: 2px solid transparent;
}

.calendar-day:hover {
  background: #e9ecef;
}

.calendar-day.other-month {
  background: #e9ecef;
  color: #adb5bd;
}

.calendar-day.has-event {
  background: #fff3cd;
  border-color: #FFD700;
}

.calendar-day.today {
  background: #FFD700;
  color: #2C3E50;
  font-weight: bold;
}

.day-number {
  display: block;
  font-size: 0.9rem;
  margin-bottom: 0.25rem;
}

.event-dots {
  display: flex;
  gap: 2px;
  justify-content: center;
}

.event-dot {
  width: 6px;
  height: 6px;
  background: #FFD700;
  border-radius: 50%;
}

/* Past Events */
.past-events {
  margin-top: 4rem;
}

.past-events h2 {
  color: #2C3E50;
  margin-bottom: 2rem;
  text-align: center;
}

.past-events-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1.5rem;
}

.past-event-card {
  background: white;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
  transition: transform 0.3s ease;
}

.past-event-card:hover {
  transform: translateY(-3px);
}

.past-event-card img {
  width: 100%;
  height: 120px;
  object-fit: cover;
}

.past-event-content {
  padding: 1rem;
}

.past-event-content h4 {
  color: #2C3E50;
  margin-bottom: 0.5rem;
  font-size: 0.9rem;
}

.event-date {
  color: #7F8C8D;
  font-size: 0.8rem;
}

/* Modals */
.event-modal,
.rsvp-modal {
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

.modal-content {
  background: white;
  border-radius: 12px;
  width: 100%;
  max-width: 600px;
  max-height: 90vh;
  overflow-y: auto;
  position: relative;
}

.close-btn {
  position: absolute;
  top: 1rem;
  right: 1rem;
  background: none;
  border: none;
  font-size: 2rem;
  color: #7F8C8D;
  cursor: pointer;
  z-index: 1001;
}

.event-hero {
  position: relative;
  height: 200px;
  overflow: hidden;
}

.event-hero img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.hero-content {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  background: linear-gradient(transparent, rgba(0,0,0,0.8));
  color: white;
  padding: 2rem;
}

.hero-content h2 {
  color: white;
  margin-bottom: 1rem;
}

.event-meta-large {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.event-details {
  padding: 2rem;
}

.detail-section {
  margin-bottom: 2rem;
}

.detail-section h3 {
  color: #2C3E50;
  margin-bottom: 1rem;
  border-bottom: 2px solid #FFD700;
  padding-bottom: 0.5rem;
}

.action-section {
  display: flex;
  gap: 1rem;
  justify-content: center;
}

/* RSVP Form */
.rsvp-form {
  margin-top: 1.5rem;
}

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem;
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
.form-group select,
.form-group textarea {
  width: 100%;
  padding: 12px 16px;
  border: 2px solid #E8E8E8;
  border-radius: 8px;
  font-size: 1rem;
  transition: all 0.3s ease;
}

.form-group input:focus,
.form-group select:focus,
.form-group textarea:focus {
  outline: none;
  border-color: #FFD700;
  box-shadow: 0 0 0 3px rgba(255,215,0,0.1);
}

@media (max-width: 768px) {
  .section-header {
    flex-direction: column;
    gap: 1rem;
    align-items: flex-start;
  }
  
  .events-grid {
    grid-template-columns: 1fr;
  }
  
  .event-list-item {
    grid-template-columns: 1fr;
    text-align: center;
  }
  
  .form-row {
    grid-template-columns: 1fr;
  }
  
  .action-section {
    flex-direction: column;
  }
  
  .calendar-day {
    min-height: 60px;
    padding: 0.5rem;
  }
}
</style>