<template>
  <div class="sermons-page">
    <div class="container">
      <div class="page-header">
        <h1>Messages & Teachings</h1>
        <p>Spiritual nourishment from Pastor Ademola Adelere and guest ministers</p>
      </div>

      <!-- Featured Sermon -->
      <div v-if="featuredSermon" class="featured-sermon">
        <div class="featured-content">
          <div class="sermon-media">
            <div class="video-container">
              <iframe :src="getEmbedUrl(featuredSermon.video_url)" 
                      frameborder="0" 
                      allowfullscreen>
              </iframe>
            </div>
          </div>
          <div class="sermon-details">
            <div class="sermon-badge">Featured</div>
            <h2>{{ featuredSermon.title }}</h2>
            <div class="sermon-meta">
              <div class="meta-item">
                <span class="icon">👨‍🏫</span>
                <span>{{ featuredSermon.preacher }}</span>
              </div>
              <div class="meta-item">
                <span class="icon">📅</span>
                <span>{{ formatDate(featuredSermon.sermon_date) }}</span>
              </div>
              <div class="meta-item">
                <span class="icon">📖</span>
                <span>{{ featuredSermon.scripture_passage }}</span>
              </div>
            </div>
            <p class="sermon-description">{{ featuredSermon.sermon_summary }}</p>
            <div class="sermon-actions">
              <button class="btn-primary" @click="playSermon(featuredSermon)">
                ▶ Watch Full Message
              </button>
              <button v-if="featuredSermon.audio_file_url" class="btn-secondary">
                🎧 Download Audio
              </button>
            </div>
          </div>
        </div>
      </div>

      <!-- Sermons Grid -->
      <div class="sermons-section">
        <div class="section-header">
          <h2>All Sermons</h2>
          <div class="filter-controls">
            <input type="text" v-model="searchQuery" placeholder="Search sermons..." class="search-input">
            <select v-model="selectedPreacher" class="filter-select">
              <option value="">All Preachers</option>
              <option value="Pastor Ademola Adelere">Pastor Ademola</option>
              <option value="Guest Minister">Guest Ministers</option>
            </select>
          </div>
        </div>

        <div class="sermons-grid">
          <div v-for="sermon in filteredSermons" :key="sermon.id" class="sermon-card">
            <div class="sermon-thumbnail">
              <img :src="sermon.thumbnail_url || '/default-sermon.jpg'" :alt="sermon.title">
              <div class="play-overlay" @click="playSermon(sermon)">
                <span>▶</span>
              </div>
            </div>
            <div class="sermon-info">
              <h3>{{ sermon.title }}</h3>
              <div class="sermon-meta-small">
                <span class="preacher">{{ sermon.preacher }}</span>
                <span class="date">{{ formatDateShort(sermon.sermon_date) }}</span>
              </div>
              <p class="scripture">{{ sermon.scripture_passage }}</p>
              <p class="excerpt">{{ truncateText(sermon.sermon_summary, 100) }}</p>
              <div class="sermon-actions-small">
                <button @click="playSermon(sermon)" class="watch-btn">Watch</button>
                <button v-if="sermon.audio_file_url" class="audio-btn">Audio</button>
              </div>
            </div>
          </div>
        </div>

        <!-- Load More -->
        <div class="load-more">
          <button @click="loadMore" class="btn-secondary" :disabled="loading">
            {{ loading ? 'Loading...' : 'Load More Sermons' }}
          </button>
        </div>
      </div>

      <!-- Sermon Modal -->
      <div v-if="selectedSermon" class="sermon-modal">
        <div class="modal-content">
          <button class="close-btn" @click="selectedSermon = null">×</button>
          <div class="modal-body">
            <div class="video-container-large">
              <iframe :src="getEmbedUrl(selectedSermon.video_url)" 
                      frameborder="0" 
                      allowfullscreen>
              </iframe>
            </div>
            <div class="modal-details">
              <h2>{{ selectedSermon.title }}</h2>
              <div class="sermon-meta">
                <div class="meta-item">
                  <span class="icon">👨‍🏫</span>
                  <span>{{ selectedSermon.preacher }}</span>
                </div>
                <div class="meta-item">
                  <span class="icon">📅</span>
                  <span>{{ formatDate(selectedSermon.sermon_date) }}</span>
                </div>
                <div class="meta-item">
                  <span class="icon">📖</span>
                  <span>{{ selectedSermon.scripture_passage }}</span>
                </div>
              </div>
              <div class="sermon-description-full">
                {{ selectedSermon.sermon_summary }}
              </div>
              <div class="sermon-actions">
                <button v-if="selectedSermon.audio_file_url" class="btn-primary">
                  🎧 Download Audio
                </button>
                <button class="btn-secondary" @click="shareSermon(selectedSermon)">
                  📤 Share Message
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted, computed } from 'vue'

export default {
  name: 'SermonsPage',
  setup() {
    const sermons = ref([])
    const featuredSermon = ref(null)
    const selectedSermon = ref(null)
    const searchQuery = ref('')
    const selectedPreacher = ref('')
    const loading = ref(false)
    const currentPage = ref(1)

    const filteredSermons = computed(() => {
      return sermons.value.filter(sermon => {
        const matchesSearch = sermon.title.toLowerCase().includes(searchQuery.value.toLowerCase()) ||
                            sermon.sermon_summary.toLowerCase().includes(searchQuery.value.toLowerCase())
        const matchesPreacher = !selectedPreacher.value || sermon.preacher === selectedPreacher.value
        return matchesSearch && matchesPreacher
      })
    })

    const fetchSermons = async () => {
      loading.value = true
      try {
        const response = await fetch(`/api/sermons?page=${currentPage.value}&limit=12`)
        if (response.ok) {
          const data = await response.json()
          sermons.value = [...sermons.value, ...data]
          
          // Set featured sermon (first one or marked as featured)
          if (data.length > 0 && !featuredSermon.value) {
            featuredSermon.value = data[0]
          }
        }
      } catch (error) {
        console.error('Error fetching sermons:', error)
      } finally {
        loading.value = false
      }
    }

    const loadMore = () => {
      currentPage.value++
      fetchSermons()
    }

    const playSermon = (sermon) => {
      selectedSermon.value = sermon
    }

    const getEmbedUrl = (url) => {
      if (!url) return ''
      // Convert YouTube URL to embed URL
      if (url.includes('youtube.com') || url.includes('youtu.be')) {
        const videoId = url.match(/(?:youtube\.com\/(?:[^\/]+\/.+\/|(?:v|e(?:mbed)?)\/|.*[?&]v=)|youtu\.be\/)([^"&?\/\s]{11})/)?.[1]
        return videoId ? `https://www.youtube.com/embed/${videoId}` : url
      }
      return url
    }

    const formatDate = (dateString) => {
      return new Date(dateString).toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'long',
        day: 'numeric'
      })
    }

    const formatDateShort = (dateString) => {
      return new Date(dateString).toLocaleDateString('en-US', {
        month: 'short',
        day: 'numeric'
      })
    }

    const truncateText = (text, length) => {
      if (!text) return ''
      return text.length > length ? text.substring(0, length) + '...' : text
    }

    const shareSermon = (sermon) => {
      if (navigator.share) {
        navigator.share({
          title: sermon.title,
          text: sermon.sermon_summary,
          url: window.location.href
        })
      } else {
        // Fallback: copy to clipboard
        navigator.clipboard.writeText(window.location.href)
        alert('Link copied to clipboard!')
      }
    }

    onMounted(() => {
      fetchSermons()
    })

    return {
      sermons,
      featuredSermon,
      selectedSermon,
      searchQuery,
      selectedPreacher,
      loading,
      filteredSermons,
      loadMore,
      playSermon,
      getEmbedUrl,
      formatDate,
      formatDateShort,
      truncateText,
      shareSermon
    }
  }
}
</script>

<style scoped>
.sermons-page {
  min-height: 100vh;
  background: linear-gradient(135deg, #FFF8DC 0%, #FFFFFF 50%, #F0E68C 100%);
  padding: 2rem 0;
  margin-top:50px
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

/* Featured Sermon */
.featured-sermon {
  background: white;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 10px 30px rgba(0,0,0,0.1);
  margin-bottom: 3rem;
}

.featured-content {
  display: grid;
  grid-template-columns: 2fr 1fr;
}

.video-container {
  position: relative;
  padding-bottom: 56.25%;
  height: 0;
}

.video-container iframe {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
}

.sermon-details {
  padding: 2rem;
  display: flex;
  flex-direction: column;
  justify-content: center;
}

.sermon-badge {
  background: #FFD700;
  color: #2C3E50;
  padding: 0.5rem 1rem;
  border-radius: 20px;
  font-size: 0.8rem;
  font-weight: bold;
  display: inline-block;
  margin-bottom: 1rem;
}

.sermon-details h2 {
  color: #2C3E50;
  margin-bottom: 1rem;
  font-size: 1.5rem;
}

.sermon-meta {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  margin-bottom: 1.5rem;
}

.meta-item {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  color: #34495E;
}

.meta-item .icon {
  font-size: 1.1rem;
}

.sermon-description {
  color: #555;
  line-height: 1.6;
  margin-bottom: 2rem;
}

.sermon-actions {
  display: flex;
  gap: 1rem;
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

/* Sermons Section */
.sermons-section {
  margin-bottom: 3rem;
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

.filter-controls {
  display: flex;
  gap: 1rem;
  align-items: center;
}

.search-input {
  padding: 0.75rem 1rem;
  border: 2px solid #E8E8E8;
  border-radius: 8px;
  width: 250px;
}

.filter-select {
  padding: 0.75rem 1rem;
  border: 2px solid #E8E8E8;
  border-radius: 8px;
  background: white;
}

/* Sermons Grid */
.sermons-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 2rem;
  margin-bottom: 2rem;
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
  padding-bottom: 56.25%;
  height: 0;
  overflow: hidden;
}

.sermon-thumbnail img {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.play-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0,0,0,0.7);
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0;
  transition: opacity 0.3s ease;
  cursor: pointer;
}

.sermon-thumbnail:hover .play-overlay {
  opacity: 1;
}

.play-overlay span {
  color: white;
  font-size: 3rem;
}

.sermon-info {
  padding: 1.5rem;
}

.sermon-info h3 {
  color: #2C3E50;
  margin-bottom: 1rem;
  font-size: 1.1rem;
  line-height: 1.4;
}

.sermon-meta-small {
  display: flex;
  justify-content: space-between;
  margin-bottom: 0.5rem;
  font-size: 0.9rem;
}

.preacher {
  color: #FFD700;
  font-weight: 600;
}

.date {
  color: #7F8C8D;
}

.scripture {
  color: #34495E;
  font-style: italic;
  margin-bottom: 1rem;
  font-size: 0.9rem;
}

.excerpt {
  color: #555;
  font-size: 0.9rem;
  line-height: 1.5;
  margin-bottom: 1.5rem;
}

.sermon-actions-small {
  display: flex;
  gap: 0.5rem;
}

.watch-btn, .audio-btn {
  padding: 0.5rem 1rem;
  border: none;
  border-radius: 6px;
  font-size: 0.8rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.watch-btn {
  background: #FFD700;
  color: #2C3E50;
}

.audio-btn {
  background: #E8E8E8;
  color: #2C3E50;
}

.watch-btn:hover, .audio-btn:hover {
  transform: translateY(-1px);
}

.load-more {
  text-align: center;
}

/* Sermon Modal */
.sermon-modal {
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
  max-width: 1000px;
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

.modal-body {
  display: grid;
  grid-template-columns: 2fr 1fr;
}

.video-container-large {
  position: relative;
  padding-bottom: 56.25%;
  height: 0;
}

.video-container-large iframe {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  border-radius: 12px 0 0 12px;
}

.modal-details {
  padding: 2rem;
}

.sermon-description-full {
  color: #555;
  line-height: 1.6;
  margin: 1.5rem 0;
}

@media (max-width: 768px) {
  .featured-content {
    grid-template-columns: 1fr;
  }
  
  .section-header {
    flex-direction: column;
    gap: 1rem;
    align-items: flex-start;
  }
  
  .filter-controls {
    width: 100%;
  }
  
  .search-input {
    width: 100%;
  }
  
  .sermons-grid {
    grid-template-columns: 1fr;
  }
  
  .modal-body {
    grid-template-columns: 1fr;
  }
  
  .video-container-large iframe {
    border-radius: 12px 12px 0 0;
  }
}
</style>