<template>
  <div class="ministries-tab">
    <div class="section-header">
      <h2>Ministry Management</h2>
      <button class="btn-primary" @click="showMinistryModal = true">
        🌼 Add New Ministry
      </button>
    </div>

    <div class="ministries-grid">
      <div v-for="ministry in ministries" :key="ministry.id" class="ministry-card">
        <div class="ministry-image">
          <img v-if="ministry.image_url" :src="ministry.image_url" :alt="ministry.name">
          <div v-else class="image-placeholder">
            <span>🌼</span>
          </div>
        </div>
        
        <div class="ministry-content">
          <h3>{{ ministry.name }}</h3>
          <p class="ministry-description">{{ truncateText(ministry.description, 100) }}</p>
          
          <div class="ministry-details">
            <div class="detail-item" v-if="ministry.leader">
              <span class="icon">👨‍💼</span>
              <span>Leader: {{ ministry.leader }}</span>
            </div>
            <div class="detail-item" v-if="ministry.contact_email">
              <span class="icon">📧</span>
              <span>{{ ministry.contact_email }}</span>
            </div>
            <div class="detail-item" v-if="ministry.meeting_times">
              <span class="icon">⏰</span>
              <span>{{ ministry.meeting_times }}</span>
            </div>
          </div>

          <div class="ministry-stats">
            <div class="stat">
              <span class="stat-value">{{ getMemberCount(ministry.id) }}</span>
              <span class="stat-label">Members</span>
            </div>
          </div>

          <div class="ministry-actions">
            <button @click="editMinistry(ministry)" class="btn-edit">✏️ Edit</button>
            <button @click="viewMembers(ministry)" class="btn-members">👥 Members</button>
            <button @click="deleteMinistry(ministry.id)" class="btn-delete">🗑️</button>
          </div>
        </div>
      </div>
    </div>

    <!-- Ministry Modal -->
    <div v-if="showMinistryModal" class="modal-overlay">
      <div class="modal">
        <div class="modal-header">
          <h3>{{ editingMinistry ? 'Edit Ministry' : 'Create New Ministry' }}</h3>
          <button class="close-btn" @click="closeModal">×</button>
        </div>
        <div class="modal-body">
          <form @submit.prevent="saveMinistry">
            <div class="form-group">
              <label>Ministry Name *</label>
              <input type="text" v-model="ministryForm.name" required 
                     placeholder="Enter ministry name">
            </div>

            <div class="form-group">
              <label>Description</label>
              <textarea v-model="ministryForm.description" 
                        placeholder="Describe the ministry's purpose and activities..."
                        rows="4"></textarea>
            </div>

            <div class="form-row">
              <div class="form-group">
                <label>Leader</label>
                <input type="text" v-model="ministryForm.leader" 
                       placeholder="Ministry leader's name">
              </div>
              <div class="form-group">
                <label>Contact Email</label>
                <input type="email" v-model="ministryForm.contact_email" 
                       placeholder="Contact email">
              </div>
            </div>

            <div class="form-group">
              <label>Meeting Times</label>
              <input type="text" v-model="ministryForm.meeting_times" 
                     placeholder="e.g., Every Tuesday 6:00 PM">
            </div>

            <div class="form-group">
              <label>Image URL</label>
              <input type="url" v-model="ministryForm.image_url" 
                     placeholder="Ministry image URL">
            </div>

            <div class="modal-actions">
              <button type="button" class="btn-secondary" @click="closeModal">Cancel</button>
              <button type="submit" class="btn-primary">
                {{ editingMinistry ? 'Update' : 'Create' }} Ministry
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>

    <!-- Members Modal -->
    <div v-if="showMembersModal" class="modal-overlay">
      <div class="modal large">
        <div class="modal-header">
          <h3>{{ selectedMinistry?.name }} - Members</h3>
          <button class="close-btn" @click="showMembersModal = false">×</button>
        </div>
        <div class="modal-body">
          <div class="members-list">
            <div v-for="user in ministryMembers" :key="user.id" class="member-item">
              <div class="member-avatar">
                {{ getUserInitials(user.full_name) }}
              </div>
              <div class="member-info">
                <strong>{{ user.full_name }}</strong>
                <span>{{ user.email }}</span>
              </div>
              <div class="member-contact">
                <span v-if="user.phone">{{ user.phone }}</span>
                <span v-else class="no-phone">No phone</span>
              </div>
              <button @click="removeFromMinistry(user)" class="btn-remove">Remove</button>
            </div>
            
            <div v-if="ministryMembers.length === 0" class="no-members">
              <p>No members assigned to this ministry yet.</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed } from 'vue'

export default {
  name: 'MinistriesTab',
  props: {
    ministries: {
      type: Array,
      default: () => []
    },
    users: {
      type: Array,
      default: () => []
    }
  },
  emits: ['refresh-data'],
  setup(props, { emit }) {
    const showMinistryModal = ref(false)
    const showMembersModal = ref(false)
    const editingMinistry = ref(null)
    const selectedMinistry = ref(null)
    
    const ministryForm = ref({
      name: '',
      description: '',
      leader: '',
      contact_email: '',
      meeting_times: '',
      image_url: ''
    })

    const ministryMembers = computed(() => {
      if (!selectedMinistry.value) return []
      return props.users.filter(user => user.department === selectedMinistry.value.name)
    })

    const truncateText = (text, length) => {
      if (!text) return ''
      return text.length > length ? text.substring(0, length) + '...' : text
    }

    const getMemberCount = (ministryId) => {
      const ministry = props.ministries.find(m => m.id === ministryId)
      if (!ministry) return 0
      return props.users.filter(user => user.department === ministry.name).length
    }

    const getUserInitials = (fullName) => {
      if (!fullName) return 'U'
      return fullName
        .split(' ')
        .map(name => name[0])
        .join('')
        .toUpperCase()
        .slice(0, 2)
    }

    const createMinistry = async () => {
      try {
        const token = localStorage.getItem('token')
        const response = await fetch('/api/ministries', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`
          },
          body: JSON.stringify(ministryForm.value)
        })

        if (response.ok) {
          closeModal()
          emit('refresh-data')
        }
      } catch (error) {
        console.error('Error creating ministry:', error)
      }
    }

    const editMinistry = (ministry) => {
      editingMinistry.value = ministry
      ministryForm.value = { ...ministry }
      showMinistryModal.value = true
    }

    const updateMinistry = async () => {
      try {
        const token = localStorage.getItem('token')
        const response = await fetch(`/api/ministries/${editingMinistry.value.id}`, {
          method: 'PUT',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`
          },
          body: JSON.stringify(ministryForm.value)
        })

        if (response.ok) {
          closeModal()
          emit('refresh-data')
        }
      } catch (error) {
        console.error('Error updating ministry:', error)
      }
    }

    const deleteMinistry = async (id) => {
      if (confirm('Are you sure you want to delete this ministry?')) {
        try {
          const token = localStorage.getItem('token')
          const response = await fetch(`/api/ministries/${id}`, {
            method: 'DELETE',
            headers: {
              'Authorization': `Bearer ${token}`
            }
          })

          if (response.ok) {
            emit('refresh-data')
          }
        } catch (error) {
          console.error('Error deleting ministry:', error)
        }
      }
    }

    const viewMembers = (ministry) => {
      selectedMinistry.value = ministry
      showMembersModal.value = true
    }

    const removeFromMinistry = async (user) => {
      if (confirm(`Remove ${user.full_name} from ${selectedMinistry.value.name}?`)) {
        try {
          const token = localStorage.getItem('token')
          const response = await fetch(`/api/admin/users/${user.id}`, {
            method: 'PATCH',
            headers: {
              'Content-Type': 'application/json',
              'Authorization': `Bearer ${token}`
            },
            body: JSON.stringify({
              department: 'Not assigned'
            })
          })

          if (response.ok) {
            emit('refresh-data')
          }
        } catch (error) {
          console.error('Error removing user from ministry:', error)
        }
      }
    }

    const saveMinistry = () => {
      if (editingMinistry.value) {
        updateMinistry()
      } else {
        createMinistry()
      }
    }

    const closeModal = () => {
      showMinistryModal.value = false
      editingMinistry.value = null
      ministryForm.value = {
        name: '',
        description: '',
        leader: '',
        contact_email: '',
        meeting_times: '',
        image_url: ''
      }
    }

    return {
      showMinistryModal,
      showMembersModal,
      editingMinistry,
      selectedMinistry,
      ministryForm,
      ministryMembers,
      truncateText,
      getMemberCount,
      getUserInitials,
      createMinistry,
      editMinistry,
      deleteMinistry,
      viewMembers,
      removeFromMinistry,
      saveMinistry,
      closeModal
    }
  }
}
</script>

<style scoped>
.ministries-tab {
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

.ministries-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
  gap: 2rem;
}

.ministry-card {
  background: white;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
  transition: transform 0.3s ease;
}

.ministry-card:hover {
  transform: translateY(-5px);
}

.ministry-image {
  height: 200px;
  overflow: hidden;
}

.ministry-image img {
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
  font-size: 3rem;
}

.ministry-content {
  padding: 1.5rem;
}

.ministry-content h3 {
  color: #2C3E50;
  margin-bottom: 1rem;
  font-size: 1.3rem;
}

.ministry-description {
  color: #34495E;
  line-height: 1.5;
  margin-bottom: 1.5rem;
  font-size: 0.9rem;
}

.ministry-details {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
  margin-bottom: 1.5rem;
}

.detail-item {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 0.9rem;
  color: #34495E;
}

.detail-item .icon {
  font-size: 1rem;
  min-width: 20px;
}

.ministry-stats {
  margin-bottom: 1.5rem;
  padding: 1rem;
  background: #f8f9fa;
  border-radius: 8px;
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

.ministry-actions {
  display: flex;
  gap: 0.5rem;
}

.ministry-actions button {
  padding: 0.75rem 1rem;
  border: none;
  border-radius: 6px;
  font-size: 0.8rem;
  cursor: pointer;
  transition: all 0.3s ease;
  flex: 1;
}

.btn-edit {
  background: #3498DB;
  color: white;
}

.btn-edit:hover {
  background: #2980B9;
}

.btn-members {
  background: #9B59B6;
  color: white;
}

.btn-members:hover {
  background: #8E44AD;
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
  max-width: 600px;
  max-height: 90vh;
  overflow-y: auto;
}

.modal.large {
  max-width: 800px;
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

/* Members List */
.members-list {
  display: flex;
  flex-direction: column;
  gap: 1rem;
  max-height: 400px;
  overflow-y: auto;
}

.member-item {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 1rem;
  background: #f8f9fa;
  border-radius: 8px;
}

.member-avatar {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  background: #FFD700;
  color: #2C3E50;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: bold;
  font-size: 0.8rem;
}

.member-info {
  flex: 1;
  display: flex;
  flex-direction: column;
}

.member-info strong {
  color: #2C3E50;
  margin-bottom: 0.25rem;
}

.member-info span {
  color: #7F8C8D;
  font-size: 0.8rem;
}

.member-contact {
  min-width: 100px;
  text-align: center;
}

.no-phone {
  color: #BDC3C7;
  font-style: italic;
}

.btn-remove {
  background: #E74C3C;
  color: white;
  border: none;
  padding: 0.5rem 1rem;
  border-radius: 6px;
  cursor: pointer;
  transition: background 0.3s ease;
}

.btn-remove:hover {
  background: #C0392B;
}

.no-members {
  text-align: center;
  padding: 2rem;
  color: #7F8C8D;
}

@media (max-width: 768px) {
  .ministries-grid {
    grid-template-columns: 1fr;
  }
  
  .section-header {
    flex-direction: column;
    gap: 1rem;
    align-items: flex-start;
  }
  
  .ministry-actions {
    flex-direction: column;
  }
  
  .form-row {
    grid-template-columns: 1fr;
  }
  
  .modal-actions {
    flex-direction: column;
  }
  
  .member-item {
    flex-direction: column;
    text-align: center;
    gap: 0.5rem;
  }
  
  .member-contact {
    min-width: auto;
  }
}
</style>