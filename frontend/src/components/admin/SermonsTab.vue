<template>
  <div class="sermons-tab">
    <div class="section-header">
      <h2>Sermon Management</h2>
      <button class="btn-primary" @click="showSermonModal = true">
        ⚡ Add New Sermon
      </button>
    </div>

    <div class="sermons-grid">
      <div v-for="sermon in sermons" :key="sermon.id" class="sermon-card">
        <div class="sermon-thumbnail">
          <img v-if="sermon.thumbnail_url" :src="sermon.thumbnail_url" :alt="sermon.title">
          <div v-else class="thumbnail-placeholder">
            <span>📖</span>
          </div>
          <div class="sermon-actions">
            <button @click="editSermon(sermon)" class="btn-edit">✏️</button>
            <button @click="deleteSermon(sermon.id)" class="btn-delete">🗑️</button>
          </div>
        </div>
        
        <div class="sermon-content">
          <h3>{{ sermon.title }}</h3>
          <p class="preacher">By {{ sermon.preacher }}</p>
          <p class="scripture" v-if="sermon.scripture_passage">
            📖 {{ sermon.scripture_passage }}
          </p>
          <p class="sermon-summary">{{ truncateText(sermon.sermon_summary, 100) }}</p>
          
          <div class="sermon-meta">
            <span class="sermon-date">{{ formatDate(sermon.sermon_date) }}</span>
            <span class="sermon-status" :class="{ published: sermon.is_published }">
              {{ sermon.is_published ? 'Published' : 'Draft' }}
            </span>
          </div>

          <div class="sermon-media">
            <button v-if="sermon.video_url" @click="playVideo(sermon)" class="media-btn video">
              ▶️ Video
            </button>
            <button v-if="sermon.audio_file_url" @click="playAudio(sermon)" class="media-btn audio">
              🔈 Audio
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Add/Edit Sermon Modal -->
    <div v-if="showSermonModal" class="modal-overlay">
      <div class="modal large">
        <div class="modal-header">
          <h3>{{ editingSermon ? 'Edit Sermon' : 'Add New Sermon' }}</h3>
          <button class="close-btn" @click="closeModal">×</button>
        </div>
        <div class="modal-body">
          <form @submit.prevent="saveSermon">
            <div class="form-row">
              <div class="form-group">
                <label>Sermon Title *</label>
                <input type="text" v-model="sermonForm.title" required 
                       placeholder="Enter sermon title">
              </div>
              <div class="form-group">
                <label>Preacher *</label>
                <input type="text" v-model="sermonForm.preacher" required 
                       placeholder="Enter preacher's name">
              </div>
            </div>

            <div class="form-row">
              <div class="form-group">
                <label>Scripture Passage</label>
                <input type="text" v-model="sermonForm.scripture_passage" 
                       placeholder="e.g., John 3:16">
              </div>
              <div class="form-group">
                <label>Sermon Date *</label>
                <input type="datetime-local" v-model="sermonForm.sermon_date" required>
              </div>
            </div>

            <div class="form-group">
              <label>Sermon Summary</label>
              <textarea v-model="sermonForm.sermon_summary" 
                        placeholder="Brief summary of the sermon..."
                        rows="4"></textarea>
            </div>

            <div class="form-row">
              <div class="form-group">
                <label>Video URL</label>
                <input type="url" v-model="sermonForm.video_url" 
                       placeholder="YouTube or video link">
              </div>
              <div class="form-group">
                <label>Audio File URL</label>
                <input type="url" v-model="sermonForm.audio_file_url" 
                       placeholder="Audio file link">
              </div>
            </div>

            <div class="form-group">
              <label>Thumbnail URL</label>
              <input type="url" v-model="sermonForm.thumbnail_url" 
                     placeholder="Image URL for thumbnail">
            </div>

            <div class="form-group">
              <label class="checkbox-label">
                <input type="checkbox" v-model="sermonForm.is_published">
                <span>Publish immediately (visible to members)</span>
              </label>
            </div>

            <div class="modal-actions">
              <button type="button" class="btn-secondary" @click="closeModal">Cancel</button>
              <button type="submit" class="btn-primary">
                {{ editingSermon ? 'Update' : 'Create' }} Sermon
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
  name: 'SermonsTab',
  props: {
    sermons: {
      type: Array,
      default: () => []
    }
  },
  emits: ['refresh-data'],
  setup(props, { emit }) {
    const showSermonModal = ref(false)
    const editingSermon = ref(null)
    
    const sermonForm = ref({
      title: '',
      preacher: '',
      scripture_passage: '',
      sermon_date: '',
      sermon_summary: '',
      video_url: '',
      audio_file_url: '',
      thumbnail_url: '',
      is_published: false
    })

    const formatDate = (dateString) => {
      return new Date(dateString).toLocaleDateString('en-NG', {
        year: 'numeric',
        month: 'long',
        day: 'numeric'
      })
    }

    const truncateText = (text, length) => {
      if (!text) return ''
      return text.length > length ? text.substring(0, length) + '...' : text
    }

    const createSermon = async () => {
      try {
        const token = localStorage.getItem('token')
        const response = await fetch('/api/sermons', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`
          },
          body: JSON.stringify(sermonForm.value)
        })

        if (response.ok) {
          closeModal()
          emit('refresh-data')
        }
      } catch (error) {
        console.error('Error creating sermon:', error)
      }
    }

    const editSermon = (sermon) => {
      editingSermon.value = sermon
      sermonForm.value = { ...sermon }
      // Format date for datetime-local input
      if (sermon.sermon_date) {
        sermonForm.value.sermon_date = new Date(sermon.sermon_date).toISOString().slice(0, 16)
      }
      showSermonModal.value = true
    }

    const updateSermon = async () => {
      try {
        const token = localStorage.getItem('token')
        const response = await fetch(`/api/sermons/${editingSermon.value.id}`, {
          method: 'PUT',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`
          },
          body: JSON.stringify(sermonForm.value)
        })

        if (response.ok) {
          closeModal()
          emit('refresh-data')
        }
      } catch (error) {
        console.error('Error updating sermon:', error)
      }
    }

    const deleteSermon = async (id) => {
      if (confirm('Are you sure you want to delete this sermon?')) {
        try {
          const token = localStorage.getItem('token')
          const response = await fetch(`/api/sermons/${id}`, {
            method: 'DELETE',
            headers: {
              'Authorization': `Bearer ${token}`
            }
          })

          if (response.ok) {
            emit('refresh-data')
          }
        } catch (error) {
          console.error('Error deleting sermon:', error)
        }
      }
    }

    const playVideo = (sermon) => {
      window.open(sermon.video_url, '_blank')
    }

    const playAudio = (sermon) => {
      const audio = new Audio(sermon.audio_file_url)
      audio.play()
    }

    const saveSermon = () => {
      if (editingSermon.value) {
        updateSermon()
      } else {
        createSermon()
      }
    }

    const closeModal = () => {
      showSermonModal.value = false
      editingSermon.value = null
      sermonForm.value = {
        title: '',
        preacher: '',
        scripture_passage: '',
        sermon_date: '',
        sermon_summary: '',
        video_url: '',
        audio_file_url: '',
        thumbnail_url: '',
        is_published: false
      }
    }

    return {
      showSermonModal,
      editingSermon,
      sermonForm,
      formatDate,
      truncateText,
      createSermon,
      editSermon,
      deleteSermon,
      playVideo,
      playAudio,
      saveSermon,
      closeModal
    }
  }
}
</script>

<style scoped>
.sermons-tab {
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

.sermons-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
  gap: 2rem;
}

.sermon-card {
  background: white;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
  transition: transform 0.3s ease;
}

.sermon-card:hover {
  transform: translateY(-5px);
}

.sermon-thumbnail {
  position: relative;
  height: 200px;
  overflow: hidden;
}

.sermon-thumbnail img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.thumbnail-placeholder {
  width: 100%;
  height: 100%;
  background: linear-gradient(135deg, #FFD700, #FBC02D);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 3rem;
}

.sermon-actions {
  position: absolute;
  top: 1rem;
  right: 1rem;
  display: flex;
  gap: 0.5rem;
  opacity: 0;
  transition: opacity 0.3s ease;
}

.sermon-card:hover .sermon-actions {
  opacity: 1;
}

.sermon-actions button {
  background: rgba(255,255,255,0.9);
  border: none;
  padding: 0.5rem;
  border-radius: 4px;
  cursor: pointer;
  transition: background 0.3s ease;
}

.btn-edit:hover {
  background: #FFD700;
}

.btn-delete:hover {
  background: #E74C3C;
  color: white;
}

.sermon-content {
  padding: 1.5rem;
}

.sermon-content h3 {
  color: #2C3E50;
  margin-bottom: 0.5rem;
  font-size: 1.2rem;
}

.preacher {
  color: #7F8C8D;
  font-weight: 600;
  margin-bottom: 0.5rem;
}

.scripture {
  color: #FFD700;
  font-weight: 600;
  margin-bottom: 1rem;
  font-size: 0.9rem;
}

.sermon-summary {
  color: #34495E;
  line-height: 1.5;
  margin-bottom: 1rem;
  font-size: 0.9rem;
}

.sermon-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1rem;
  padding-top: 1rem;
  border-top: 1px solid #f0f0f0;
}

.sermon-date {
  color: #7F8C8D;
  font-size: 0.8rem;
}

.sermon-status {
  padding: 0.25rem 0.75rem;
  border-radius: 12px;
  font-size: 0.8rem;
  font-weight: 600;
}

.sermon-status.published {
  background: #D4EDDA;
  color: #155724;
}

.sermon-status:not(.published) {
  background: #FFF3CD;
  color: #856404;
}

.sermon-media {
  display: flex;
  gap: 0.5rem;
}

.media-btn {
  background: #f8f9fa;
  border: 1px solid #E8E8E8;
  padding: 0.5rem 1rem;
  border-radius: 6px;
  font-size: 0.8rem;
  cursor: pointer;
  transition: all 0.3s ease;
}

.media-btn:hover {
  transform: translateY(-1px);
  box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

.media-btn.video:hover {
  background: #FFD700;
  border-color: #FFD700;
}

.media-btn.audio:hover {
  background: #3498DB;
  color: white;
  border-color: #3498DB;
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
  .sermons-grid {
    grid-template-columns: 1fr;
  }
  
  .section-header {
    flex-direction: column;
    gap: 1rem;
    align-items: flex-start;
  }
  
  .form-row {
    grid-template-columns: 1fr;
  }
  
  .modal-actions {
    flex-direction: column;
  }
}
</style>