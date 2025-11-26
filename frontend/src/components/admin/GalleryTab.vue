<template>
  <div class="gallery-tab">
    <div class="section-header">
      <h2>Media Gallery</h2>
      <button class="btn-primary" @click="showUploadModal = true">
        🖼️ Upload Image
      </button>
    </div>

    <!-- Gallery Filters -->
    <div class="gallery-filters">
      <div class="filter-group">
        <label>Filter by Event:</label>
        <select v-model="eventFilter" @change="filterGallery">
          <option value="">All Events</option>
          <option v-for="event in events" :key="event.id" :value="event.id">
            {{ event.title }}
          </option>
        </select>
      </div>
      <div class="filter-group">
        <label>Sort by:</label>
        <select v-model="sortBy" @change="sortGallery">
          <option value="newest">Newest First</option>
          <option value="oldest">Oldest First</option>
        </select>
      </div>
    </div>

    <!-- Gallery Grid -->
    <div class="gallery-grid">
      <div v-for="image in filteredGallery" :key="image.id" class="gallery-item">
        <div class="image-container">
          <img :src="image.image_url" :alt="image.caption || 'Gallery image'" 
               @click="viewImage(image)" class="gallery-image">
          <div class="image-overlay">
            <button @click="viewImage(image)" class="btn-view" title="View">
              👁️
            </button>
            <button @click="editImage(image)" class="btn-edit" title="Edit">
              ✏️
            </button>
            <button @click="deleteImage(image.id)" class="btn-delete" title="Delete">
              🗑️
            </button>
          </div>
        </div>
        
        <div class="image-info">
          <p class="image-caption" v-if="image.caption">{{ image.caption }}</p>
          <p class="image-event" v-if="image.event">
            Event: {{ getEventName(image.event_id) }}
          </p>
          <p class="image-date">{{ formatDate(image.uploaded_at) }}</p>
        </div>
      </div>
    </div>

    <!-- Upload Modal -->
    <div v-if="showUploadModal" class="modal-overlay">
      <div class="modal">
        <div class="modal-header">
          <h3>Upload Image to Gallery</h3>
          <button class="close-btn" @click="closeModal">×</button>
        </div>
        <div class="modal-body">
          <form @submit.prevent="uploadImage">
            <!-- File Upload -->
            <div class="upload-area" @click="triggerFileInput" 
                 @drop="handleDrop" @dragover="handleDragOver"
                 :class="{ 'drag-over': isDragOver }">
              <input type="file" ref="fileInput" @change="handleFileSelect" 
                     accept="image/*" class="file-input" multiple>
              <div class="upload-content">
                <span class="upload-icon">📁</span>
                <p>Drop images here or click to browse</p>
                <span class="upload-hint">Supports JPG, PNG, GIF (Max 5MB each)</span>
              </div>
            </div>

            <!-- Selected Files Preview -->
            <div v-if="selectedFiles.length > 0" class="selected-files">
              <h4>Selected Files ({{ selectedFiles.length }})</h4>
              <div class="file-previews">
                <div v-for="(file, index) in selectedFiles" :key="index" class="file-preview">
                  <img :src="file.preview" :alt="file.name" class="preview-image">
                  <div class="file-info">
                    <span class="file-name">{{ file.name }}</span>
                    <span class="file-size">{{ formatFileSize(file.size) }}</span>
                  </div>
                  <button @click="removeFile(index)" class="btn-remove">×</button>
                </div>
              </div>
            </div>

            <!-- Image Details -->
            <div class="form-group">
              <label>Caption (Optional)</label>
              <input type="text" v-model="imageForm.caption" 
                     placeholder="Enter image caption">
            </div>

            <div class="form-group">
              <label>Associated Event (Optional)</label>
              <select v-model="imageForm.event_id">
                <option value="">No Event</option>
                <option v-for="event in events" :key="event.id" :value="event.id">
                  {{ event.title }}
                </option>
              </select>
            </div>

            <div class="modal-actions">
              <button type="button" class="btn-secondary" @click="closeModal">Cancel</button>
              <button type="submit" class="btn-primary" :disabled="uploading">
                {{ uploading ? 'Uploading...' : `Upload ${selectedFiles.length} Image${selectedFiles.length !== 1 ? 's' : ''}` }}
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>

    <!-- Image Viewer Modal -->
    <div v-if="selectedImage" class="modal-overlay image-viewer">
      <div class="modal large">
        <div class="modal-header">
          <h3>Image Preview</h3>
          <button class="close-btn" @click="selectedImage = null">×</button>
        </div>
        <div class="modal-body">
          <div class="image-viewer-content">
            <img :src="selectedImage.image_url" :alt="selectedImage.caption" class="viewer-image">
            <div class="image-details">
              <h4>Image Details</h4>
              <div class="detail-group">
                <label>Caption:</label>
                <span>{{ selectedImage.caption || 'No caption' }}</span>
              </div>
              <div class="detail-group" v-if="selectedImage.event_id">
                <label>Event:</label>
                <span>{{ getEventName(selectedImage.event_id) }}</span>
              </div>
              <div class="detail-group">
                <label>Uploaded:</label>
                <span>{{ formatDate(selectedImage.uploaded_at) }}</span>
              </div>
              <div class="detail-group">
                <label>Image URL:</label>
                <div class="url-container">
                  <input type="text" :value="selectedImage.image_url" readonly 
                         class="url-input">
                  <button @click="copyImageUrl" class="btn-copy">Copy</button>
                </div>
              </div>
            </div>
          </div>
        </div>
        <div class="modal-actions">
          <button @click="editImage(selectedImage)" class="btn-primary">Edit Image</button>
          <button @click="selectedImage = null" class="btn-secondary">Close</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'

export default {
  name: 'GalleryTab',
  props: {
    gallery: {
      type: Array,
      default: () => []
    },
    events: {
      type: Array,
      default: () => []
    }
  },
  emits: ['refresh-data'],
  setup(props, { emit }) {
    const showUploadModal = ref(false)
    const selectedImage = ref(null)
    const eventFilter = ref('')
    const sortBy = ref('newest')
    const isDragOver = ref(false)
    const uploading = ref(false)
    
    const fileInput = ref(null)
    const selectedFiles = ref([])
    
    const imageForm = ref({
      caption: '',
      event_id: ''
    })

    const filteredGallery = computed(() => {
      let filtered = [...props.gallery]

      // Filter by event
      if (eventFilter.value) {
        filtered = filtered.filter(image => image.event_id === parseInt(eventFilter.value))
      }

      // Sort images
      filtered.sort((a, b) => {
        const dateA = new Date(a.uploaded_at)
        const dateB = new Date(b.uploaded_at)
        return sortBy.value === 'newest' ? dateB - dateA : dateA - dateB
      })

      return filtered
    })

    const formatDate = (dateString) => {
      return new Date(dateString).toLocaleDateString('en-NG', {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
      })
    }

    const getEventName = (eventId) => {
      const event = props.events.find(e => e.id === eventId)
      return event ? event.title : 'Unknown Event'
    }

    const formatFileSize = (bytes) => {
      if (bytes === 0) return '0 Bytes'
      const k = 1024
      const sizes = ['Bytes', 'KB', 'MB', 'GB']
      const i = Math.floor(Math.log(bytes) / Math.log(k))
      return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i]
    }

    const triggerFileInput = () => {
      fileInput.value?.click()
    }

    const handleFileSelect = (event) => {
      const files = Array.from(event.target.files)
      processFiles(files)
    }

    const handleDragOver = (event) => {
      event.preventDefault()
      isDragOver.value = true
    }

    const handleDrop = (event) => {
      event.preventDefault()
      isDragOver.value = false
      const files = Array.from(event.dataTransfer.files)
      processFiles(files)
    }

    const processFiles = (files) => {
      const imageFiles = files.filter(file => file.type.startsWith('image/'))
      
      imageFiles.forEach(file => {
        if (file.size > 5 * 1024 * 1024) {
          alert(`File ${file.name} is too large. Maximum size is 5MB.`)
          return
        }

        const reader = new FileReader()
        reader.onload = (e) => {
          selectedFiles.value.push({
            file: file,
            name: file.name,
            size: file.size,
            preview: e.target.result
          })
        }
        reader.readAsDataURL(file)
      })
    }

    const removeFile = (index) => {
      selectedFiles.value.splice(index, 1)
    }

    const uploadImage = async () => {
      if (selectedFiles.value.length === 0) {
        alert('Please select at least one image to upload.')
        return
      }

      uploading.value = true

      try {
        const token = localStorage.getItem('token')
        
        for (const fileData of selectedFiles.value) {
          const formData = new FormData()
          formData.append('file', fileData.file)
          formData.append('caption', imageForm.value.caption)
          if (imageForm.value.event_id) {
            formData.append('event_id', imageForm.value.event_id)
          }

          const response = await fetch('/api/upload', {
            method: 'POST',
            headers: {
              'Authorization': `Bearer ${token}`
            },
            body: formData
          })

          if (!response.ok) {
            throw new Error(`Failed to upload ${fileData.name}`)
          }

          const result = await response.json()
          
          // Create gallery entry
          await fetch('/api/gallery', {
            method: 'POST',
            headers: {
              'Content-Type': 'application/json',
              'Authorization': `Bearer ${token}`
            },
            body: JSON.stringify({
              image_url: result.url,
              caption: imageForm.value.caption,
              event_id: imageForm.value.event_id || null
            })
          })
        }

        closeModal()
        emit('refresh-data')
        alert('Images uploaded successfully!')

      } catch (error) {
        console.error('Error uploading images:', error)
        alert('Error uploading images. Please try again.')
      } finally {
        uploading.value = false
      }
    }

    const viewImage = (image) => {
      selectedImage.value = image
    }

    const editImage = (image) => {
      // Implement edit functionality
      console.log('Edit image:', image)
    }

    const deleteImage = async (id) => {
      if (confirm('Are you sure you want to delete this image?')) {
        try {
          const token = localStorage.getItem('token')
          const response = await fetch(`/api/gallery/${id}`, {
            method: 'DELETE',
            headers: {
              'Authorization': `Bearer ${token}`
            }
          })

          if (response.ok) {
            emit('refresh-data')
          }
        } catch (error) {
          console.error('Error deleting image:', error)
        }
      }
    }

    const copyImageUrl = () => {
      navigator.clipboard.writeText(selectedImage.value.image_url)
      alert('Image URL copied to clipboard!')
    }

    const filterGallery = () => {
      // Filtering is handled by computed property
    }

    const sortGallery = () => {
      // Sorting is handled by computed property
    }

    const closeModal = () => {
      showUploadModal.value = false
      selectedFiles.value = []
      imageForm.value = {
        caption: '',
        event_id: ''
      }
      isDragOver.value = false
    }

    return {
      showUploadModal,
      selectedImage,
      eventFilter,
      sortBy,
      isDragOver,
      uploading,
      fileInput,
      selectedFiles,
      imageForm,
      filteredGallery,
      formatDate,
      getEventName,
      formatFileSize,
      triggerFileInput,
      handleFileSelect,
      handleDragOver,
      handleDrop,
      processFiles,
      removeFile,
      uploadImage,
      viewImage,
      editImage,
      deleteImage,
      copyImageUrl,
      filterGallery,
      sortGallery,
      closeModal
    }
  }
}
</script>

<style scoped>
.gallery-tab {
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

/* Gallery Filters */
.gallery-filters {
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
  min-width: 200px;
}

/* Gallery Grid */
.gallery-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 2rem;
}

.gallery-item {
  background: white;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
  transition: transform 0.3s ease;
}

.gallery-item:hover {
  transform: translateY(-5px);
}

.image-container {
  position: relative;
  aspect-ratio: 4/3;
  overflow: hidden;
}

.gallery-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.3s ease;
}

.gallery-item:hover .gallery-image {
  transform: scale(1.05);
}

.image-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0,0,0,0.7);
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 1rem;
  opacity: 0;
  transition: opacity 0.3s ease;
}

.gallery-item:hover .image-overlay {
  opacity: 1;
}

.image-overlay button {
  background: rgba(255,255,255,0.9);
  border: none;
  padding: 0.75rem;
  border-radius: 50%;
  cursor: pointer;
  transition: all 0.3s ease;
  font-size: 1.1rem;
}

.btn-view:hover {
  background: #3498DB;
  color: white;
}

.btn-edit:hover {
  background: #FFD700;
  color: #2C3E50;
}

.btn-delete:hover {
  background: #E74C3C;
  color: white;
}

.image-info {
  padding: 1rem;
}

.image-caption {
  color: #2C3E50;
  font-weight: 600;
  margin-bottom: 0.5rem;
  line-height: 1.4;
}

.image-event {
  color: #3498DB;
  font-size: 0.9rem;
  margin-bottom: 0.25rem;
}

.image-date {
  color: #7F8C8D;
  font-size: 0.8rem;
  margin: 0;
}

/* Upload Modal */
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

/* Upload Area */
.upload-area {
  border: 2px dashed #BDC3C7;
  border-radius: 12px;
  padding: 3rem 2rem;
  text-align: center;
  cursor: pointer;
  transition: all 0.3s ease;
  margin-bottom: 2rem;
}

.upload-area:hover,
.upload-area.drag-over {
  border-color: #FFD700;
  background: rgba(255,215,0,0.05);
}

.file-input {
  display: none;
}

.upload-content {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 1rem;
}

.upload-icon {
  font-size: 3rem;
}

.upload-content p {
  color: #2C3E50;
  font-weight: 600;
  margin: 0;
}

.upload-hint {
  color: #7F8C8D;
  font-size: 0.9rem;
}

/* Selected Files */
.selected-files {
  margin-bottom: 2rem;
}

.selected-files h4 {
  color: #2C3E50;
  margin-bottom: 1rem;
}

.file-previews {
  display: flex;
  flex-direction: column;
  gap: 1rem;
  max-height: 200px;
  overflow-y: auto;
}

.file-preview {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 1rem;
  background: #f8f9fa;
  border-radius: 8px;
}

.preview-image {
  width: 60px;
  height: 60px;
  object-fit: cover;
  border-radius: 6px;
}

.file-info {
  flex: 1;
  display: flex;
  flex-direction: column;
}

.file-name {
  color: #2C3E50;
  font-weight: 600;
  margin-bottom: 0.25rem;
}

.file-size {
  color: #7F8C8D;
  font-size: 0.8rem;
}

.btn-remove {
  background: #E74C3C;
  color: white;
  border: none;
  width: 30px;
  height: 30px;
  border-radius: 50%;
  cursor: pointer;
  font-size: 1.2rem;
  display: flex;
  align-items: center;
  justify-content: center;
}

/* Form Styles */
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

/* Image Viewer */
.image-viewer .modal {
  max-width: 900px;
}

.image-viewer-content {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 2rem;
}

.viewer-image {
  width: 100%;
  max-height: 500px;
  object-fit: contain;
  border-radius: 8px;
  background: #f8f9fa;
}

.image-details {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.image-details h4 {
  color: #2C3E50;
  margin-bottom: 1rem;
}

.detail-group {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.detail-group label {
  font-weight: 600;
  color: #2C3E50;
  font-size: 0.9rem;
}

.detail-group span {
  color: #34495E;
}

.url-container {
  display: flex;
  gap: 0.5rem;
}

.url-input {
  flex: 1;
  padding: 0.75rem;
  border: 1px solid #E8E8E8;
  border-radius: 6px;
  background: #f8f9fa;
  font-size: 0.9rem;
  color: #7F8C8D;
}

.btn-copy {
  background: #3498DB;
  color: white;
  border: none;
  padding: 0.75rem 1rem;
  border-radius: 6px;
  cursor: pointer;
  font-size: 0.9rem;
  transition: background 0.3s ease;
}

.btn-copy:hover {
  background: #2980B9;
}

@media (max-width: 768px) {
  .gallery-filters {
    flex-direction: column;
    align-items: flex-start;
    gap: 1rem;
  }
  
  .filter-group {
    width: 100%;
  }
  
  .filter-group select {
    min-width: auto;
    flex: 1;
  }
  
  .gallery-grid {
    grid-template-columns: 1fr;
  }
  
  .image-viewer-content {
    grid-template-columns: 1fr;
  }
  
  .modal-actions {
    flex-direction: column;
  }
  
  .upload-area {
    padding: 2rem 1rem;
  }
  
  .file-preview {
    flex-direction: column;
    text-align: center;
    gap: 0.5rem;
  }
}
</style>