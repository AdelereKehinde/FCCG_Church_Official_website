<template>
  <div class="announcements-tab">
    <div class="section-header">
      <h2>Church Announcements</h2>
      <button class="btn-primary" @click="showAnnouncementModal = true">
        📢 New Announcement
      </button>
    </div>

    <div class="announcements-grid">
      <div v-for="announcement in announcements" :key="announcement.id" class="announcement-card">
        <div class="announcement-header">
          <h3>{{ announcement.title }}</h3>
          <div class="announcement-actions">
            <button @click="editAnnouncement(announcement)" class="btn-edit">✏️</button>
            <button @click="deleteAnnouncement(announcement.id)" class="btn-delete">🗑️</button>
          </div>
        </div>
        <p class="announcement-content">{{ announcement.content }}</p>
        <div class="announcement-footer">
          <span class="announcement-date">{{ formatDate(announcement.created_at) }}</span>
          <span class="announcement-status" :class="{ active: announcement.is_active }">
            {{ announcement.is_active ? 'Active' : 'Inactive' }}
          </span>
        </div>
      </div>
    </div>

    <!-- Create/Edit Announcement Modal -->
    <div v-if="showAnnouncementModal" class="modal-overlay">
      <div class="modal">
        <div class="modal-header">
          <h3>{{ editingAnnouncement ? 'Edit Announcement' : 'Create Announcement' }}</h3>
          <button class="close-btn" @click="closeModal">×</button>
        </div>
        <div class="modal-body">
          <form @submit.prevent="saveAnnouncement">
            <div class="form-group">
              <label>Title</label>
              <input type="text" v-model="announcementForm.title" required 
                     placeholder="Enter announcement title">
            </div>
            <div class="form-group">
              <label>Message</label>
              <textarea v-model="announcementForm.content" required 
                        placeholder="Enter announcement message" rows="5"></textarea>
            </div>
            <div class="form-group">
              <label class="checkbox-label">
                <input type="checkbox" v-model="announcementForm.is_active">
                <span>Active (visible to members)</span>
              </label>
            </div>
            <div class="modal-actions">
              <button type="button" class="btn-secondary" @click="closeModal">Cancel</button>
              <button type="submit" class="btn-primary">
                {{ editingAnnouncement ? 'Update' : 'Publish' }} Announcement
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref } from 'vue'

export default {
  name: 'AnnouncementsTab',
  props: {
    announcements: {
      type: Array,
      default: () => []
    }
  },
  emits: ['refresh-data'],
  setup(props, { emit }) {
    const showAnnouncementModal = ref(false)
    const editingAnnouncement = ref(null)
    
    const announcementForm = ref({
      title: '',
      content: '',
      is_active: true
    })

    const formatDate = (dateString) => {
      return new Date(dateString).toLocaleDateString('en-NG', {
        year: 'numeric',
        month: 'long',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
      })
    }

    const createAnnouncement = async () => {
      try {
        const token = localStorage.getItem('token')
        const response = await fetch('/api/admin/announcements', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`
          },
          body: JSON.stringify(announcementForm.value)
        })

        if (response.ok) {
          closeModal()
          emit('refresh-data')
        }
      } catch (error) {
        console.error('Error creating announcement:', error)
      }
    }

    const editAnnouncement = (announcement) => {
      editingAnnouncement.value = announcement
      announcementForm.value = { ...announcement }
      showAnnouncementModal.value = true
    }

    const updateAnnouncement = async () => {
      try {
        const token = localStorage.getItem('token')
        const response = await fetch(`/api/admin/announcements/${editingAnnouncement.value.id}`, {
          method: 'PUT',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`
          },
          body: JSON.stringify(announcementForm.value)
        })

        if (response.ok) {
          closeModal()
          emit('refresh-data')
        }
      } catch (error) {
        console.error('Error updating announcement:', error)
      }
    }

    const deleteAnnouncement = async (id) => {
      if (confirm('Are you sure you want to delete this announcement?')) {
        try {
          const token = localStorage.getItem('token')
          const response = await fetch(`/api/admin/announcements/${id}`, {
            method: 'DELETE',
            headers: {
              'Authorization': `Bearer ${token}`
            }
          })

          if (response.ok) {
            emit('refresh-data')
          }
        } catch (error) {
          console.error('Error deleting announcement:', error)
        }
      }
    }

    const saveAnnouncement = () => {
      if (editingAnnouncement.value) {
        updateAnnouncement()
      } else {
        createAnnouncement()
      }
    }

    const closeModal = () => {
      showAnnouncementModal.value = false
      editingAnnouncement.value = null
      announcementForm.value = {
        title: '',
        content: '',
        is_active: true
      }
    }

    return {
      showAnnouncementModal,
      editingAnnouncement,
      announcementForm,
      formatDate,
      createAnnouncement,
      editAnnouncement,
      deleteAnnouncement,
      saveAnnouncement,
      closeModal
    }
  }
}
</script>

<style scoped>
.announcements-tab {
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

.announcements-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
  gap: 1.5rem;
}

.announcement-card {
  background: white;
  padding: 1.5rem;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
  border-left: 4px solid #FFD700;
}

.announcement-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 1rem;
}

.announcement-header h3 {
  color: #2C3E50;
  margin: 0;
  flex: 1;
}

.announcement-actions {
  display: flex;
  gap: 0.5rem;
}

.btn-edit, .btn-delete {
  background: none;
  border: none;
  font-size: 1.2rem;
  cursor: pointer;
  padding: 0.25rem;
  border-radius: 4px;
  transition: background 0.3s ease;
}

.btn-edit:hover {
  background: rgba(52, 152, 219, 0.1);
}

.btn-delete:hover {
  background: rgba(231, 76, 60, 0.1);
}

.announcement-content {
  color: #34495E;
  line-height: 1.6;
  margin-bottom: 1rem;
}

.announcement-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 0.8rem;
}

.announcement-date {
  color: #7F8C8D;
}

.announcement-status {
  padding: 0.25rem 0.5rem;
  border-radius: 12px;
  font-weight: 600;
  font-size: 0.7rem;
}

.announcement-status.active {
  background: #D4EDDA;
  color: #155724;
}

.announcement-status:not(.active) {
  background: #F8D7DA;
  color: #721C24;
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
  .announcements-grid {
    grid-template-columns: 1fr;
  }
  
  .section-header {
    flex-direction: column;
    gap: 1rem;
    align-items: flex-start;
  }
  
  .modal-actions {
    flex-direction: column;
  }
}
</style>