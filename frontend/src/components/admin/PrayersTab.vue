<template>
  <div class="prayers-tab">
    <div class="section-header">
      <h2>Prayer Requests</h2>
      <div class="header-stats">
        <div class="stat">
          <span class="stat-value">{{ totalPrayers }}</span>
          <span class="stat-label">Total Requests</span>
        </div>
        <div class="stat">
          <span class="stat-value">{{ pendingPrayers }}</span>
          <span class="stat-label">Pending</span>
        </div>
        <div class="stat">
          <span class="stat-value">{{ answeredPrayers }}</span>
          <span class="stat-label">Answered</span>
        </div>
      </div>
    </div>

    <!-- Prayer Filters -->
    <div class="prayer-filters">
      <div class="filter-group">
        <label>Filter by Status:</label>
        <select v-model="statusFilter" @change="filterPrayers">
          <option value="all">All Requests</option>
          <option value="pending">Pending</option>
          <option value="in_progress">In Progress</option>
          <option value="answered">Answered</option>
        </select>
      </div>
      <div class="filter-group">
        <label>Sort by:</label>
        <select v-model="sortBy" @change="sortPrayers">
          <option value="newest">Newest First</option>
          <option value="oldest">Oldest First</option>
          <option value="urgent">Most Urgent</option>
        </select>
      </div>
      <div class="search-box">
        <input type="text" v-model="searchQuery" placeholder="Search prayer requests..." 
               @input="filterPrayers">
        <span class="search-icon">🔍</span>
      </div>
    </div>

    <!-- Prayers Grid -->
    <div class="prayers-grid">
      <div v-for="prayer in filteredPrayers" :key="prayer.id" 
           :class="['prayer-card', prayer.status, { urgent: prayer.is_urgent }]">
        <div class="prayer-header">
          <div class="prayer-meta">
            <h3>{{ prayer.title }}</h3>
            <div class="prayer-tags">
              <span class="status-tag" :class="prayer.status">{{ prayer.status }}</span>
              <span v-if="prayer.is_urgent" class="urgent-tag">🚨 Urgent</span>
              <span v-if="prayer.is_anonymous" class="anonymous-tag">👤 Anonymous</span>
            </div>
          </div>
          <div class="prayer-date">
            {{ formatDate(prayer.created_at) }}
          </div>
        </div>

        <div class="prayer-content">
          <p>{{ prayer.description }}</p>
          
          <div v-if="prayer.contact_info && !prayer.is_anonymous" class="contact-info">
            <div class="contact-item" v-if="prayer.contact_info.name">
              <span class="label">Name:</span>
              <span>{{ prayer.contact_info.name }}</span>
            </div>
            <div class="contact-item" v-if="prayer.contact_info.phone">
              <span class="label">Phone:</span>
              <span>{{ prayer.contact_info.phone }}</span>
            </div>
            <div class="contact-item" v-if="prayer.contact_info.email">
              <span class="label">Email:</span>
              <span>{{ prayer.contact_info.email }}</span>
            </div>
          </div>

          <div v-if="prayer.prayer_focus" class="prayer-focus">
            <strong>Prayer Focus:</strong> {{ prayer.prayer_focus }}
          </div>
        </div>

        <div class="prayer-actions">
          <button @click="updatePrayerStatus(prayer, 'in_progress')" 
                  :class="['btn-action', 'btn-progress', { active: prayer.status === 'in_progress' }]"
                  :disabled="prayer.status === 'answered'">
            🙏 In Progress
          </button>
          <button @click="updatePrayerStatus(prayer, 'answered')" 
                  :class="['btn-action', 'btn-answered', { active: prayer.status === 'answered' }]">
            ✅ Answered
          </button>
          <button @click="toggleUrgent(prayer)" 
                  :class="['btn-action', 'btn-urgent', { active: prayer.is_urgent }]">
            {{ prayer.is_urgent ? '🚨 Urgent' : 'Mark Urgent' }}
          </button>
          <button @click="addPrayerNote(prayer)" class="btn-action btn-note">
            📝 Add Note
          </button>
          <button @click="deletePrayer(prayer.id)" class="btn-action btn-delete">
            🗑️ Delete
          </button>
        </div>

        <!-- Prayer Notes -->
        <div v-if="prayer.notes && prayer.notes.length > 0" class="prayer-notes">
          <h4>Prayer Notes</h4>
          <div v-for="note in prayer.notes" :key="note.id" class="prayer-note">
            <p>{{ note.content }}</p>
            <span class="note-date">{{ formatDate(note.created_at) }}</span>
          </div>
        </div>
      </div>

      <div v-if="filteredPrayers.length === 0" class="no-prayers">
        <p>No prayer requests found matching your criteria.</p>
      </div>
    </div>

    <!-- Add Note Modal -->
    <div v-if="showNoteModal" class="modal-overlay">
      <div class="modal">
        <div class="modal-header">
          <h3>Add Prayer Note</h3>
          <button class="close-btn" @click="closeModal">×</button>
        </div>
        <div class="modal-body">
          <form @submit.prevent="savePrayerNote">
            <div class="form-group">
              <label>Note Content</label>
              <textarea v-model="noteForm.content" required 
                        placeholder="Add your prayer note or update..."
                        rows="4"></textarea>
            </div>
            <div class="modal-actions">
              <button type="button" class="btn-secondary" @click="closeModal">Cancel</button>
              <button type="submit" class="btn-primary">Save Note</button>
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
  name: 'PrayersTab',
  props: {
    prayers: {
      type: Array,
      default: () => []
    }
  },
  emits: ['refresh-data'],
  setup(props, { emit }) {
    const showNoteModal = ref(false)
    const selectedPrayer = ref(null)
    const statusFilter = ref('all')
    const sortBy = ref('newest')
    const searchQuery = ref('')
    
    const noteForm = ref({
      content: ''
    })

    // Computed properties
    const totalPrayers = computed(() => props.prayers.length)
    const pendingPrayers = computed(() => props.prayers.filter(p => p.status === 'pending').length)
    const answeredPrayers = computed(() => props.prayers.filter(p => p.status === 'answered').length)

    const filteredPrayers = computed(() => {
      let filtered = [...props.prayers]

      // Status filtering
      if (statusFilter.value !== 'all') {
        filtered = filtered.filter(p => p.status === statusFilter.value)
      }

      // Search filtering
      if (searchQuery.value) {
        const query = searchQuery.value.toLowerCase()
        filtered = filtered.filter(p =>
          p.title.toLowerCase().includes(query) ||
          p.description.toLowerCase().includes(query) ||
          (p.contact_info?.name && p.contact_info.name.toLowerCase().includes(query)) ||
          (p.prayer_focus && p.prayer_focus.toLowerCase().includes(query))
        )
      }

      // Sorting
      filtered.sort((a, b) => {
        switch (sortBy.value) {
          case 'newest':
            return new Date(b.created_at) - new Date(a.created_at)
          case 'oldest':
            return new Date(a.created_at) - new Date(b.created_at)
          case 'urgent':
            if (a.is_urgent && !b.is_urgent) return -1
            if (!a.is_urgent && b.is_urgent) return 1
            return new Date(b.created_at) - new Date(a.created_at)
          default:
            return 0
        }
      })

      return filtered
    })

    // Methods
    const formatDate = (dateString) => {
      return new Date(dateString).toLocaleDateString('en-NG', {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
      })
    }

    const updatePrayerStatus = async (prayer, newStatus) => {
      try {
        const token = localStorage.getItem('token')
        const response = await fetch(`/api/prayer-requests/${prayer.id}`, {
          method: 'PATCH',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`
          },
          body: JSON.stringify({
            ...prayer,
            status: newStatus
          })
        })

        if (response.ok) {
          emit('refresh-data')
        }
      } catch (error) {
        console.error('Error updating prayer status:', error)
      }
    }

    const toggleUrgent = async (prayer) => {
      try {
        const token = localStorage.getItem('token')
        const response = await fetch(`/api/prayer-requests/${prayer.id}`, {
          method: 'PATCH',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`
          },
          body: JSON.stringify({
            ...prayer,
            is_urgent: !prayer.is_urgent
          })
        })

        if (response.ok) {
          emit('refresh-data')
        }
      } catch (error) {
        console.error('Error toggling urgent status:', error)
      }
    }

    const addPrayerNote = (prayer) => {
      selectedPrayer.value = prayer
      noteForm.value.content = ''
      showNoteModal.value = true
    }

    const savePrayerNote = async () => {
      if (!noteForm.value.content.trim()) {
        alert('Please enter note content.')
        return
      }

      try {
        const token = localStorage.getItem('token')
        const response = await fetch(`/api/prayer-requests/${selectedPrayer.value.id}/notes`, {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`
          },
          body: JSON.stringify(noteForm.value)
        })

        if (response.ok) {
          closeModal()
          emit('refresh-data')
        }
      } catch (error) {
        console.error('Error saving prayer note:', error)
        alert('Error saving note. Please try again.')
      }
    }

    const deletePrayer = async (id) => {
      if (confirm('Are you sure you want to delete this prayer request?')) {
        try {
          const token = localStorage.getItem('token')
          const response = await fetch(`/api/prayer-requests/${id}`, {
            method: 'DELETE',
            headers: {
              'Authorization': `Bearer ${token}`
            }
          })

          if (response.ok) {
            emit('refresh-data')
          }
        } catch (error) {
          console.error('Error deleting prayer request:', error)
        }
      }
    }

    const filterPrayers = () => {
      // Filtering is handled by computed property
    }

    const sortPrayers = () => {
      // Sorting is handled by computed property
    }

    const closeModal = () => {
      showNoteModal.value = false
      selectedPrayer.value = null
      noteForm.value = { content: '' }
    }

    return {
      showNoteModal,
      selectedPrayer,
      statusFilter,
      sortBy,
      searchQuery,
      noteForm,
      totalPrayers,
      pendingPrayers,
      answeredPrayers,
      filteredPrayers,
      formatDate,
      updatePrayerStatus,
      toggleUrgent,
      addPrayerNote,
      savePrayerNote,
      deletePrayer,
      filterPrayers,
      sortPrayers,
      closeModal
    }
  }
}
</script>

<style scoped>
.prayers-tab {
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

.header-stats {
  display: flex;
  gap: 2rem;
}

.stat {
  text-align: center;
}

.stat-value {
  display: block;
  font-size: 2rem;
  font-weight: bold;
  color: #FFD700;
  margin-bottom: 0.25rem;
}

.stat-label {
  color: #7F8C8D;
  font-size: 0.9rem;
}

/* Prayer Filters */
.prayer-filters {
  display: flex;
  gap: 2rem;
  align-items: center;
  margin-bottom: 2rem;
  padding: 1.5rem;
  background: white;
  border-radius: 12px;
  box-shadow: 0 2px 10px rgba(0,0,0,0.1);
}

.filter-group {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.filter-group label {
  font-weight: 600;
  color: #2C3E50;
  min-width: 100px;
}

.filter-group select {
  padding: 0.75rem;
  border: 2px solid #E8E8E8;
  border-radius: 8px;
  font-size: 0.9rem;
  cursor: pointer;
  min-width: 150px;
}

.search-box {
  position: relative;
  display: flex;
  align-items: center;
  margin-left: auto;
}

.search-box input {
  padding: 0.75rem 1rem 0.75rem 2.5rem;
  border: 2px solid #E8E8E8;
  border-radius: 8px;
  width: 250px;
  font-size: 0.9rem;
}

.search-icon {
  position: absolute;
  left: 0.75rem;
  color: #7F8C8D;
}

/* Prayers Grid */
.prayers-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(400px, 1fr));
  gap: 2rem;
}

.prayer-card {
  background: white;
  padding: 1.5rem;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
  border-left: 4px solid;
  transition: transform 0.3s ease;
}

.prayer-card:hover {
  transform: translateY(-5px);
}

.prayer-card.pending {
  border-left-color: #FFD700;
}

.prayer-card.in_progress {
  border-left-color: #3498DB;
}

.prayer-card.answered {
  border-left-color: #27AE60;
}

.prayer-card.urgent {
  border-left-color: #E74C3C;
  background: #FFF5F5;
}

.prayer-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 1rem;
}

.prayer-meta h3 {
  color: #2C3E50;
  margin-bottom: 0.5rem;
  font-size: 1.2rem;
}

.prayer-tags {
  display: flex;
  gap: 0.5rem;
  flex-wrap: wrap;
}

.status-tag {
  padding: 0.25rem 0.75rem;
  border-radius: 12px;
  font-size: 0.7rem;
  font-weight: 600;
  text-transform: capitalize;
}

.status-tag.pending {
  background: #FFF3CD;
  color: #856404;
}

.status-tag.in_progress {
  background: #CCE7FF;
  color: #004085;
}

.status-tag.answered {
  background: #D4EDDA;
  color: #155724;
}

.urgent-tag {
  background: #F8D7DA;
  color: #721C24;
  padding: 0.25rem 0.75rem;
  border-radius: 12px;
  font-size: 0.7rem;
  font-weight: 600;
}

.anonymous-tag {
  background: #E8E8E8;
  color: #6C757D;
  padding: 0.25rem 0.75rem;
  border-radius: 12px;
  font-size: 0.7rem;
  font-weight: 600;
}

.prayer-date {
  color: #7F8C8D;
  font-size: 0.8rem;
  min-width: 120px;
  text-align: right;
}

.prayer-content {
  margin-bottom: 1.5rem;
}

.prayer-content p {
  color: #34495E;
  line-height: 1.5;
  margin-bottom: 1rem;
}

.contact-info {
  background: #f8f9fa;
  padding: 1rem;
  border-radius: 8px;
  margin-bottom: 1rem;
}

.contact-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 0.5rem;
}

.contact-item:last-child {
  margin-bottom: 0;
}

.contact-item .label {
  font-weight: 600;
  color: #2C3E50;
  min-width: 60px;
}

.prayer-focus {
  background: #FFF8DC;
  padding: 0.75rem;
  border-radius: 6px;
  border-left: 3px solid #FFD700;
  font-size: 0.9rem;
  color: #856404;
}

.prayer-actions {
  display: flex;
  gap: 0.5rem;
  flex-wrap: wrap;
  margin-bottom: 1.5rem;
}

.btn-action {
  padding: 0.5rem 1rem;
  border: none;
  border-radius: 6px;
  font-size: 0.8rem;
  cursor: pointer;
  transition: all 0.3s ease;
  flex: 1;
  min-width: 120px;
}

.btn-progress {
  background: #CCE7FF;
  color: #004085;
  border: 1px solid #B3D9FF;
}

.btn-progress:hover:not(:disabled) {
  background: #B3D9FF;
}

.btn-progress.active {
  background: #3498DB;
  color: white;
  border-color: #3498DB;
}

.btn-answered {
  background: #D4EDDA;
  color: #155724;
  border: 1px solid #C3E6CB;
}

.btn-answered:hover {
  background: #C3E6CB;
}

.btn-answered.active {
  background: #27AE60;
  color: white;
  border-color: #27AE60;
}

.btn-urgent {
  background: #F8D7DA;
  color: #721C24;
  border: 1px solid #F1B0B7;
}

.btn-urgent:hover {
  background: #F1B0B7;
}

.btn-urgent.active {
  background: #E74C3C;
  color: white;
  border-color: #E74C3C;
}

.btn-note {
  background: #FFF3CD;
  color: #856404;
  border: 1px solid #FFEAA7;
}

.btn-note:hover {
  background: #FFEAA7;
}

.btn-delete {
  background: #F8D7DA;
  color: #721C24;
  border: 1px solid #F1B0B7;
}

.btn-delete:hover {
  background: #F1B0B7;
}

.btn-action:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

/* Prayer Notes */
.prayer-notes {
  border-top: 1px solid #E8E8E8;
  padding-top: 1rem;
}

.prayer-notes h4 {
  color: #2C3E50;
  margin-bottom: 1rem;
  font-size: 1rem;
}

.prayer-note {
  background: #f8f9fa;
  padding: 1rem;
  border-radius: 8px;
  margin-bottom: 0.5rem;
  border-left: 3px solid #FFD700;
}

.prayer-note:last-child {
  margin-bottom: 0;
}

.prayer-note p {
  color: #34495E;
  margin-bottom: 0.5rem;
  font-size: 0.9rem;
  line-height: 1.4;
}

.note-date {
  color: #7F8C8D;
  font-size: 0.7rem;
}

.no-prayers {
  grid-column: 1 / -1;
  text-align: center;
  padding: 3rem;
  color: #7F8C8D;
  background: white;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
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

.form-group {
  margin-bottom: 1.5rem;
}

.form-group label {
  display: block;
  margin-bottom: 0.5rem;
  color: #2C3E50;
  font-weight: 600;
}

.form-group textarea {
  width: 100%;
  padding: 12px 16px;
  border: 2px solid #E8E8E8;
  border-radius: 8px;
  font-size: 1rem;
  transition: all 0.3s ease;
  resize: vertical;
  min-height: 120px;
}

.form-group textarea:focus {
  outline: none;
  border-color: #FFD700;
  box-shadow: 0 0 0 3px rgba(255,215,0,0.1);
}

.modal-actions {
  display: flex;
  gap: 1rem;
  justify-content: flex-end;
  margin-top: 1.5rem;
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
  .section-header {
    flex-direction: column;
    gap: 1rem;
    align-items: flex-start;
  }
  
  .header-stats {
    width: 100%;
    justify-content: space-around;
  }
  
  .prayer-filters {
    flex-direction: column;
    align-items: flex-start;
    gap: 1rem;
  }
  
  .filter-group {
    width: 100%;
  }
  
  .search-box {
    width: 100%;
    margin-left: 0;
  }
  
  .search-box input {
    width: 100%;
  }
  
  .prayers-grid {
    grid-template-columns: 1fr;
  }
  
  .prayer-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 1rem;
  }
  
  .prayer-date {
    text-align: left;
  }
  
  .prayer-actions {
    flex-direction: column;
  }
  
  .btn-action {
    min-width: auto;
  }
  
  .contact-item {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.25rem;
  }
  
  .modal-actions {
    flex-direction: column;
  }
}
</style>