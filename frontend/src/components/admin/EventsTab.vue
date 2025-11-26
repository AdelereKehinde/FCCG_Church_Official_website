<template>
  <div class="events-tab">
    <div class="section-header">
      <h2>Event Management</h2>
      <button class="btn-primary" @click="showEventModal = true">
        📅 Create New Event
      </button>
    </div>

    <div class="events-container">
      <div class="events-calendar">
        <div class="calendar-header">
          <h3>Events Calendar</h3>
          <div class="calendar-nav">
            <button @click="previousMonth">←</button>
            <span class="current-month">{{ currentMonthYear }}</span>
            <button @click="nextMonth">→</button>
          </div>
        </div>
        <div class="calendar-grid">
          <div class="calendar-day" v-for="day in calendarDays" :key="day.date"
               :class="{ 
                 'other-month': !day.isCurrentMonth,
                 'has-event': day.hasEvent,
                 'today': day.isToday 
               }"
               @click="viewDayEvents(day)">
            <span class="day-number">{{ day.day }}</span>
            <div v-if="day.events && day.events.length > 0" class="event-indicators">
              <span v-for="event in day.events.slice(0, 2)" :key="event.id" 
                    class="event-indicator" :style="{ backgroundColor: event.color }"></span>
              <span v-if="day.events.length > 2" class="more-events">+{{ day.events.length - 2 }}</span>
            </div>
          </div>
        </div>
      </div>

      <div class="events-list">
        <h3>Upcoming Events</h3>
        <div class="events-grid">
          <div v-for="event in upcomingEvents" :key="event.id" class="event-card">
            <div class="event-image">
              <img v-if="event.image_url" :src="event.image_url" :alt="event.title">
              <div v-else class="image-placeholder">
                <span>📅</span>
              </div>
              <div class="event-featured" v-if="event.is_featured">⭐ Featured</div>
            </div>
            
            <div class="event-content">
              <h4>{{ event.title }}</h4>
              <p class="event-description">{{ truncateText(event.description, 80) }}</p>
              
              <div class="event-details">
                <div class="detail-item">
                  <span class="icon">📅</span>
                  <span>{{ formatDate(event.start_date) }}</span>
                </div>
                <div class="detail-item" v-if="event.end_date">
                  <span class="icon">⏰</span>
                  <span>{{ formatTime(event.start_date) }} - {{ formatTime(event.end_date) }}</span>
                </div>
                <div class="detail-item" v-if="event.venue">
                  <span class="icon">📍</span>
                  <span>{{ event.venue }}</span>
                </div>
              </div>

              <div class="event-actions">
                <button @click="editEvent(event)" class="btn-edit">✏️ Edit</button>
                <button @click="toggleFeatured(event)" 
                        :class="['btn-featured', event.is_featured ? 'featured' : '']">
                  {{ event.is_featured ? '★ Featured' : '☆ Feature' }}
                </button>
                <button @click="deleteEvent(event.id)" class="btn-delete">🗑️</button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Event Modal -->
    <div v-if="showEventModal" class="modal-overlay">
      <div class="modal large">
        <div class="modal-header">
          <h3>{{ editingEvent ? 'Edit Event' : 'Create New Event' }}</h3>
          <button class="close-btn" @click="closeModal">×</button>
        </div>
        <div class="modal-body">
          <form @submit.prevent="saveEvent">
            <div class="form-group">
              <label>Event Title *</label>
              <input type="text" v-model="eventForm.title" required 
                     placeholder="Enter event title">
            </div>

            <div class="form-group">
              <label>Event Description</label>
              <textarea v-model="eventForm.description" 
                        placeholder="Describe the event..."
                        rows="4"></textarea>
            </div>

            <div class="form-row">
              <div class="form-group">
                <label>Start Date & Time *</label>
                <input type="datetime-local" v-model="eventForm.start_date" required>
              </div>
              <div class="form-group">
                <label>End Date & Time</label>
                <input type="datetime-local" v-model="eventForm.end_date">
              </div>
            </div>

            <div class="form-group">
              <label>Venue</label>
              <input type="text" v-model="eventForm.venue" 
                     placeholder="Event location">
            </div>

            <div class="form-group">
              <label>Event Image URL</label>
              <input type="url" v-model="eventForm.image_url" 
                     placeholder="Image URL for the event">
            </div>

            <div class="form-group">
              <label class="checkbox-label">
                <input type="checkbox" v-model="eventForm.is_featured">
                <span>Feature this event (show on homepage)</span>
              </label>
            </div>

            <div class="modal-actions">
              <button type="button" class="btn-secondary" @click="closeModal">Cancel</button>
              <button type="submit" class="btn-primary">
                {{ editingEvent ? 'Update' : 'Create' }} Event
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'

export default {
  name: 'EventsTab',
  props: {
    events: {
      type: Array,
      default: () => []
    }
  },
  emits: ['refresh-data'],
  setup(props, { emit }) {
    const showEventModal = ref(false)
    const editingEvent = ref(null)
    const currentDate = ref(new Date())
    
    const eventForm = ref({
      title: '',
      description: '',
      start_date: '',
      end_date: '',
      venue: '',
      image_url: '',
      is_featured: false
    })

    const upcomingEvents = computed(() => {
      const now = new Date()
      return props.events
        .filter(event => new Date(event.start_date) >= now)
        .sort((a, b) => new Date(a.start_date) - new Date(b.start_date))
        .slice(0, 6)
    })

    const currentMonthYear = computed(() => {
      return currentDate.value.toLocaleDateString('en-NG', {
        year: 'numeric',
        month: 'long'
      })
    })

    const calendarDays = computed(() => {
      const year = currentDate.value.getFullYear()
      const month = currentDate.value.getMonth()
      
      // First day of the month
      const firstDay = new Date(year, month, 1)
      // Last day of the month
      const lastDay = new Date(year, month + 1, 0)
      
      // Start from the first Sunday of the week that contains the first day
      const startDate = new Date(firstDay)
      startDate.setDate(startDate.getDate() - startDate.getDay())
      
      // End at the last Saturday of the week that contains the last day
      const endDate = new Date(lastDay)
      endDate.setDate(endDate.getDate() + (6 - endDate.getDay()))
      
      const days = []
      const today = new Date()
      
      for (let date = new Date(startDate); date <= endDate; date.setDate(date.getDate() + 1)) {
        const dateStr = date.toISOString().split('T')[0]
        const dayEvents = props.events.filter(event => 
          event.start_date.startsWith(dateStr)
        )
        
        days.push({
          date: dateStr,
          day: date.getDate(),
          isCurrentMonth: date.getMonth() === month,
          isToday: date.toDateString() === today.toDateString(),
          hasEvent: dayEvents.length > 0,
          events: dayEvents
        })
      }
      
      return days
    })

    const formatDate = (dateString) => {
      return new Date(dateString).toLocaleDateString('en-NG', {
        weekday: 'long',
        year: 'numeric',
        month: 'long',
        day: 'numeric'
      })
    }

    const formatTime = (dateString) => {
      return new Date(dateString).toLocaleTimeString('en-NG', {
        hour: '2-digit',
        minute: '2-digit'
      })
    }

    const truncateText = (text, length) => {
      if (!text) return ''
      return text.length > length ? text.substring(0, length) + '...' : text
    }

    const previousMonth = () => {
      currentDate.value = new Date(currentDate.value.getFullYear(), currentDate.value.getMonth() - 1, 1)
    }

    const nextMonth = () => {
      currentDate.value = new Date(currentDate.value.getFullYear(), currentDate.value.getMonth() + 1, 1)
    }

    const viewDayEvents = (day) => {
      if (day.events && day.events.length > 0) {
        alert(`Events on ${day.date}:\n${day.events.map(e => e.title).join('\n')}`)
      }
    }

    const createEvent = async () => {
      try {
        const token = localStorage.getItem('token')
        const response = await fetch('/api/events', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`
          },
          body: JSON.stringify(eventForm.value)
        })

        if (response.ok) {
          closeModal()
          emit('refresh-data')
        }
      } catch (error) {
        console.error('Error creating event:', error)
      }
    }

    const editEvent = (event) => {
      editingEvent.value = event
      eventForm.value = { ...event }
      // Format dates for datetime-local inputs
      if (event.start_date) {
        eventForm.value.start_date = new Date(event.start_date).toISOString().slice(0, 16)
      }
      if (event.end_date) {
        eventForm.value.end_date = new Date(event.end_date).toISOString().slice(0, 16)
      }
      showEventModal.value = true
    }

    const updateEvent = async () => {
      try {
        const token = localStorage.getItem('token')
        const response = await fetch(`/api/events/${editingEvent.value.id}`, {
          method: 'PUT',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`
          },
          body: JSON.stringify(eventForm.value)
        })

        if (response.ok) {
          closeModal()
          emit('refresh-data')
        }
      } catch (error) {
        console.error('Error updating event:', error)
      }
    }

    const deleteEvent = async (id) => {
      if (confirm('Are you sure you want to delete this event?')) {
        try {
          const token = localStorage.getItem('token')
          const response = await fetch(`/api/events/${id}`, {
            method: 'DELETE',
            headers: {
              'Authorization': `Bearer ${token}`
            }
          })

          if (response.ok) {
            emit('refresh-data')
          }
        } catch (error) {
          console.error('Error deleting event:', error)
        }
      }
    }

    const toggleFeatured = async (event) => {
      try {
        const token = localStorage.getItem('token')
        const response = await fetch(`/api/events/${event.id}`, {
          method: 'PUT',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`
          },
          body: JSON.stringify({
            ...event,
            is_featured: !event.is_featured
          })
        })

        if (response.ok) {
          emit('refresh-data')
        }
      } catch (error) {
        console.error('Error toggling featured:', error)
      }
    }

    const saveEvent = () => {
      if (editingEvent.value) {
        updateEvent()
      } else {
        createEvent()
      }
    }

    const closeModal = () => {
      showEventModal.value = false
      editingEvent.value = null
      eventForm.value = {
        title: '',
        description: '',
        start_date: '',
        end_date: '',
        venue: '',
        image_url: '',
        is_featured: false
      }
    }

    return {
      showEventModal,
      editingEvent,
      currentDate,
      eventForm,
      upcomingEvents,
      currentMonthYear,
      calendarDays,
      formatDate,
      formatTime,
      truncateText,
      previousMonth,
      nextMonth,
      viewDayEvents,
      createEvent,
      editEvent,
      deleteEvent,
      toggleFeatured,
      saveEvent,
      closeModal
    }
  }
}
</script>

<style scoped>
.events-tab {
  display: flex;
  flex-direction: column;
  gap: 2rem;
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

.btn-primary {
  background: linear-gradient(45deg, #FFD700, #FBC02D);
  color: #2C3E50;
  border: none;
  padding: 0.75rem 1.5rem;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(255,215,0,0.3);
}

.events-container {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2rem;
}

.events-calendar {
  background: white;
  padding: 1.5rem;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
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

.calendar-nav {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.calendar-nav button {
  background: #f8f9fa;
  border: 1px solid #E8E8E8;
  padding: 0.5rem;
  border-radius: 4px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.calendar-nav button:hover {
  background: #FFD700;
  border-color: #FFD700;
}

.current-month {
  font-weight: 600;
  color: #2C3E50;
  min-width: 150px;
  text-align: center;
}

.calendar-grid {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  gap: 0.5rem;
}

.calendar-day {
  aspect-ratio: 1;
  padding: 0.5rem;
  border: 1px solid #f0f0f0;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: space-between;
}

.calendar-day:hover {
  background: #f8f9fa;
  transform: scale(1.05);
}

.calendar-day.other-month {
  color: #BDC3C7;
  background: #fafafa;
}

.calendar-day.today {
  background: #FFD700;
  color: #2C3E50;
  font-weight: bold;
}

.calendar-day.has-event {
  border-color: #FFD700;
}

.day-number {
  font-size: 0.9rem;
  font-weight: 600;
}

.event-indicators {
  display: flex;
  gap: 2px;
  flex-wrap: wrap;
  justify-content: center;
}

.event-indicator {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: #FFD700;
}

.more-events {
  font-size: 0.6rem;
  color: #7F8C8D;
}

.events-list {
  background: white;
  padding: 1.5rem;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
}

.events-list h3 {
  color: #2C3E50;
  margin-bottom: 1.5rem;
}

.events-grid {
  display: flex;
  flex-direction: column;
  gap: 1rem;
  max-height: 600px;
  overflow-y: auto;
}

.event-card {
  display: flex;
  gap: 1rem;
  padding: 1rem;
  border: 1px solid #E8E8E8;
  border-radius: 8px;
  transition: all 0.3s ease;
}

.event-card:hover {
  border-color: #FFD700;
  transform: translateX(5px);
}

.event-image {
  position: relative;
  min-width: 100px;
  height: 100px;
  border-radius: 8px;
  overflow: hidden;
}

.event-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.image-placeholder {
  width: 100%;
  height: 100%;
  background: linear-gradient(135deg, #FFD700, #FBC02D);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 2rem;
}

.event-featured {
  position: absolute;
  top: 0.5rem;
  left: 0.5rem;
  background: #FFD700;
  color: #2C3E50;
  padding: 0.25rem 0.5rem;
  border-radius: 12px;
  font-size: 0.7rem;
  font-weight: 600;
}

.event-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.event-content h4 {
  color: #2C3E50;
  margin: 0;
  font-size: 1.1rem;
}

.event-description {
  color: #7F8C8D;
  font-size: 0.9rem;
  margin: 0;
  line-height: 1.4;
}

.event-details {
  display: flex;
  flex-direction: column;
  gap: 0.25rem;
}

.detail-item {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 0.8rem;
  color: #34495E;
}

.detail-item .icon {
  font-size: 0.9rem;
}

.event-actions {
  display: flex;
  gap: 0.5rem;
  margin-top: auto;
}

.event-actions button {
  padding: 0.5rem 1rem;
  border: none;
  border-radius: 6px;
  font-size: 0.8rem;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-edit {
  background: #3498DB;
  color: white;
}

.btn-edit:hover {
  background: #2980B9;
}

.btn-featured {
  background: #f8f9fa;
  color: #2C3E50;
  border: 1px solid #E8E8E8;
}

.btn-featured.featured {
  background: #FFD700;
  border-color: #FFD700;
  color: #2C3E50;
}

.btn-featured:hover {
  background: #FFD700;
  border-color: #FFD700;
}

.btn-delete {
  background: #E74C3C;
  color: white;
}

.btn-delete:hover {
  background: #C0392B;
}

/* Modal Styles */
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

.modal {
  background: white;
  border-radius: 12px;
  width: 90%;
  max-width: 800px;
  max-height: 90vh;
  overflow-y: auto;
}

.modal.large {
  max-width: 900px;
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1.5rem;
  border-bottom: 1px solid #E8E8E8;
}

.modal-header h3 {
  color: #2C3E50;
  margin: 0;
}

.close-btn {
  background: none;
  border: none;
  font-size: 1.5rem;
  cursor: pointer;
  color: #7F8C8D;
}

.modal-body {
  padding: 1.5rem;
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
.form-group textarea {
  width: 100%;
  padding: 12px 16px;
  border: 2px solid #E8E8E8;
  border-radius: 8px;
  font-size: 1rem;
  transition: all 0.3s ease;
}

.form-group input:focus,
.form-group textarea:focus {
  outline: none;
  border-color: #FFD700;
  box-shadow: 0 0 0 3px rgba(255,215,0,0.1);
}

.checkbox-label {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-weight: normal;
  cursor: pointer;
}

.checkbox-label input {
  width: auto;
}

.modal-actions {
  display: flex;
  gap: 1rem;
  justify-content: flex-end;
  margin-top: 1.5rem;
}

.btn-secondary {
  background: white;
  color: #2C3E50;
  border: 2px solid #E8E8E8;
  padding: 0.75rem 1.5rem;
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
  .events-container {
    grid-template-columns: 1fr;
  }
  
  .section-header {
    flex-direction: column;
    gap: 1rem;
    align-items: flex-start;
  }
  
  .calendar-grid {
    gap: 0.25rem;
  }
  
  .event-card {
    flex-direction: column;
  }
  
  .event-image {
    min-width: 100%;
    height: 150px;
  }
  
  .form-row {
    grid-template-columns: 1fr;
  }
  
  .modal-actions {
    flex-direction: column;
  }
}
</style>