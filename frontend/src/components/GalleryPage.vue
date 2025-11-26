<template>
  <div class="gallery-page">
    <div class="container">
      <div class="page-header">
        <h1>Church Gallery</h1>
        <p>Capturing moments of worship, fellowship, and God's work in our church</p>
      </div>

      <!-- Gallery Filters -->
      <div class="gallery-filters">
        <button :class="['filter-btn', activeFilter === 'all' ? 'active' : '']" 
                @click="activeFilter = 'all'">
          📷 All Photos
        </button>
        <button :class="['filter-btn', activeFilter === 'events' ? 'active' : '']" 
                @click="activeFilter = 'events'">
          🎪 Events
        </button>
        <button :class="['filter-btn', activeFilter === 'sundays' ? 'active' : '']" 
                @click="activeFilter = 'sundays'">
          🙏 Sunday Services
        </button>
        <button :class="['filter-btn', activeFilter === 'ministries' ? 'active' : '']" 
                @click="activeFilter = 'ministries'">
          👥 Ministries
        </button>
        <button :class="['filter-btn', activeFilter === 'special' ? 'active' : '']" 
                @click="activeFilter = 'special'">
          ⭐ Special Programs
        </button>
      </div>

      <!-- Gallery Grid -->
      <div class="gallery-grid">
        <div v-for="(image, index) in filteredImages" 
             :key="image.id" 
             class="gallery-item"
             @click="openLightbox(index)">
          <img :src="image.url" :alt="image.caption" loading="lazy">
          <div class="image-overlay">
            <div class="image-info">
              <h4>{{ image.caption }}</h4>
              <span class="image-date">{{ formatDate(image.date) }}</span>
            </div>
            <div class="image-actions">
              <button @click.stop="downloadImage(image)" class="action-btn">📥</button>
              <button @click.stop="shareImage(image)" class="action-btn">📤</button>
            </div>
          </div>
        </div>
      </div>

      <!-- Load More -->
      <div class="load-more">
        <button @click="loadMore" class="btn-secondary" :disabled="loading">
          {{ loading ? 'Loading...' : 'Load More Photos' }}
        </button>
      </div>
    </div>

    <!-- Lightbox -->
    <div v-if="lightboxOpen" class="lightbox" @click="closeLightbox">
      <button class="lightbox-close" @click="closeLightbox">×</button>
      <button class="lightbox-nav prev" @click.stop="prevImage">‹</button>
      <button class="lightbox-nav next" @click.stop="nextImage">›</button>
      
      <div class="lightbox-content" @click.stop>
        <img :src="currentImage.url" :alt="currentImage.caption">
        <div class="lightbox-info">
          <h3>{{ currentImage.caption }}</h3>
          <p class="lightbox-date">{{ formatDate(currentImage.date) }}</p>
          <p class="lightbox-description" v-if="currentImage.description">
            {{ currentImage.description }}
          </p>
          <div class="lightbox-actions">
            <button @click="downloadImage(currentImage)" class="btn-primary">
              📥 Download
            </button>
            <button @click="shareImage(currentImage)" class="btn-secondary">
              📤 Share
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'

export default {
  name: 'GalleryPage',
  setup() {
    const images = ref([])
    const activeFilter = ref('all')
    const lightboxOpen = ref(false)
    const currentImageIndex = ref(0)
    const loading = ref(false)

    // Sample gallery data
    const sampleImages = [
      {
        id: 1,
        url: '/gallery/sunday-service-1.jpg',
        caption: 'Sunday Worship Service',
        description: 'Powerful worship session during our Sunday service',
        date: new Date('2024-01-14'),
        category: 'sundays'
      },
      {
        id: 2,
        url: '/gallery/youth-explosion.jpg',
        caption: 'Youth Explosion 2024',
        description: 'Annual youth program with dynamic activities',
        date: new Date('2024-01-20'),
        category: 'events'
      },
      {
        id: 3,
        url: '/gallery/women-ministry.jpg',
        caption: 'Women Ministry Meeting',
        description: 'Monthly fellowship and Bible study',
        date: new Date('2024-01-16'),
        category: 'ministries'
      },
      {
        id: 4,
        url: '/gallery/night-vigil.jpg',
        caption: 'Last Friday Night Vigil',
        description: 'Powerful overnight prayer session',
        date: new Date('2024-01-26'),
        category: 'special'
      },
      {
        id: 5,
        url: '/gallery/choir-practice.jpg',
        caption: 'Choir Rehearsal',
        description: 'Weekly choir practice session',
        date: new Date('2024-01-18'),
        category: 'ministries'
      },
      {
        id: 6,
        url: '/gallery/baptism-service.jpg',
        caption: 'Baptism Service',
        description: 'New believers following Christ in baptism',
        date: new Date('2024-01-21'),
        category: 'special'
      },
      {
        id: 7,
        url: '/gallery/men-fellowship.jpg',
        caption: 'Men Fellowship Breakfast',
        description: 'Monthly men gathering for fellowship',
        date: new Date('2024-01-13'),
        category: 'ministries'
      },
      {
        id: 8,
        url: '/gallery/children-church.jpg',
        caption: 'Children Church',
        description: 'Fun and learning for our young ones',
        date: new Date('2024-01-14'),
        category: 'ministries'
      }
    ]

    const filteredImages = computed(() => {
      if (activeFilter.value === 'all') {
        return images.value
      }
      return images.value.filter(image => image.category === activeFilter.value)
    })

    const currentImage = computed(() => {
      return filteredImages.value[currentImageIndex.value] || {}
    })

    const fetchImages = async () => {
      loading.value = true
      try {
        const response = await fetch('/api/gallery')
        if (response.ok) {
          images.value = await response.json()
        } else {
          // Fallback to sample data
          images.value = sampleImages
        }
      } catch (error) {
        console.error('Error fetching gallery images:', error)
        images.value = sampleImages
      } finally {
        loading.value = false
      }
    }

    const openLightbox = (index) => {
      currentImageIndex.value = index
      lightboxOpen.value = true
      document.body.style.overflow = 'hidden'
    }

    const closeLightbox = () => {
      lightboxOpen.value = false
      document.body.style.overflow = 'auto'
    }

    const nextImage = () => {
      currentImageIndex.value = (currentImageIndex.value + 1) % filteredImages.value.length
    }

    const prevImage = () => {
      currentImageIndex.value = (currentImageIndex.value - 1 + filteredImages.value.length) % filteredImages.value.length
    }

    const downloadImage = (image) => {
      // Create a temporary link to download the image
      const link = document.createElement('a')
      link.href = image.url
      link.download = `fearofgod-${image.caption.toLowerCase().replace(/\s+/g, '-')}.jpg`
      link.click()
    }

    const shareImage = async (image) => {
      if (navigator.share) {
        try {
          await navigator.share({
            title: image.caption,
            text: image.description,
            url: window.location.href
          })
        } catch (error) {
          console.log('Sharing cancelled')
        }
      } else {
        // Fallback: copy to clipboard
        navigator.clipboard.writeText(window.location.href)
        alert('Image link copied to clipboard!')
      }
    }

    const loadMore = () => {
      // Simulate loading more images
      loading.value = true
      setTimeout(() => {
        const newImages = [...sampleImages].map((img, index) => ({
          ...img,
          id: images.value.length + index + 1,
          date: new Date(new Date().setDate(new Date().getDate() - index * 7))
        }))
        images.value = [...images.value, ...newImages]
        loading.value = false
      }, 1000)
    }

    const formatDate = (date) => {
      return new Date(date).toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'long',
        day: 'numeric'
      })
    }

    // Handle keyboard navigation in lightbox
    const handleKeydown = (event) => {
      if (!lightboxOpen.value) return
      
      switch (event.key) {
        case 'Escape':
          closeLightbox()
          break
        case 'ArrowLeft':
          prevImage()
          break
        case 'ArrowRight':
          nextImage()
          break
      }
    }

    onMounted(() => {
      fetchImages()
      window.addEventListener('keydown', handleKeydown)
    })

    return {
      images,
      activeFilter,
      filteredImages,
      lightboxOpen,
      currentImageIndex,
      currentImage,
      loading,
      openLightbox,
      closeLightbox,
      nextImage,
      prevImage,
      downloadImage,
      shareImage,
      loadMore,
      formatDate
    }
  }
}
</script>

<style scoped>
.gallery-page {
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

.gallery-filters {
  display: flex;
  justify-content: center;
  gap: 1rem;
  margin-bottom: 3rem;
  flex-wrap: wrap;
}

.filter-btn {
  background: white;
  border: 2px solid #E8E8E8;
  padding: 0.75rem 1.5rem;
  border-radius: 25px;
  cursor: pointer;
  transition: all 0.3s ease;
  font-weight: 500;
}

.filter-btn:hover {
  border-color: #FFD700;
  color: #FFD700;
}

.filter-btn.active {
  background: #FFD700;
  border-color: #FFD700;
  color: #2C3E50;
}

.gallery-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 1.5rem;
  margin-bottom: 3rem;
}

.gallery-item {
  position: relative;
  border-radius: 12px;
  overflow: hidden;
  cursor: pointer;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
  transition: transform 0.3s ease;
  aspect-ratio: 4/3;
}

.gallery-item:hover {
  transform: translateY(-5px);
}

.gallery-item img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.3s ease;
}

.gallery-item:hover img {
  transform: scale(1.05);
}

.image-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: linear-gradient(transparent, rgba(0,0,0,0.8));
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  padding: 1.5rem;
  opacity: 0;
  transition: opacity 0.3s ease;
}

.gallery-item:hover .image-overlay {
  opacity: 1;
}

.image-info h4 {
  color: white;
  margin-bottom: 0.5rem;
  font-size: 1.1rem;
}

.image-date {
  color: #FFD700;
  font-size: 0.9rem;
}

.image-actions {
  display: flex;
  gap: 0.5rem;
  justify-content: flex-end;
}

.action-btn {
  background: rgba(255,255,255,0.2);
  border: none;
  color: white;
  padding: 0.5rem;
  border-radius: 6px;
  cursor: pointer;
  backdrop-filter: blur(10px);
  transition: background 0.3s ease;
}

.action-btn:hover {
  background: rgba(255,255,255,0.3);
}

.load-more {
  text-align: center;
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

.btn-secondary:disabled {
  opacity: 0.7;
  cursor: not-allowed;
}

/* Lightbox */
.lightbox {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0,0,0,0.9);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  padding: 2rem;
}

.lightbox-close {
  position: absolute;
  top: 2rem;
  right: 2rem;
  background: none;
  border: none;
  color: white;
  font-size: 3rem;
  cursor: pointer;
  z-index: 1001;
}

.lightbox-nav {
  position: absolute;
  top: 50%;
  transform: translateY(-50%);
  background: rgba(255,255,255,0.2);
  border: none;
  color: white;
  font-size: 2rem;
  padding: 1rem;
  cursor: pointer;
  backdrop-filter: blur(10px);
  transition: background 0.3s ease;
  z-index: 1001;
}

.lightbox-nav:hover {
  background: rgba(255,255,255,0.3);
}

.lightbox-nav.prev {
  left: 2rem;
}

.lightbox-nav.next {
  right: 2rem;
}

.lightbox-content {
  display: grid;
  grid-template-columns: 2fr 1fr;
  max-width: 1200px;
  width: 100%;
  background: white;
  border-radius: 12px;
  overflow: hidden;
  max-height: 90vh;
}

.lightbox-content img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.lightbox-info {
  padding: 2rem;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}

.lightbox-info h3 {
  color: #2C3E50;
  margin-bottom: 1rem;
  font-size: 1.5rem;
}

.lightbox-date {
  color: #FFD700;
  font-weight: 600;
  margin-bottom: 1rem;
}

.lightbox-description {
  color: #555;
  line-height: 1.6;
  margin-bottom: 2rem;
}

.lightbox-actions {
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
  flex: 1;
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(255,215,0,0.3);
}

@media (max-width: 768px) {
  .gallery-grid {
    grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
  }
  
  .gallery-filters {
    flex-direction: column;
    align-items: center;
  }
  
  .lightbox-content {
    grid-template-columns: 1fr;
    max-height: 80vh;
  }
  
  .lightbox-info {
    padding: 1.5rem;
  }
  
  .lightbox-nav {
    padding: 0.5rem;
    font-size: 1.5rem;
  }
  
  .lightbox-nav.prev {
    left: 1rem;
  }
  
  .lightbox-nav.next {
    right: 1rem;
  }
  
  .lightbox-actions {
    flex-direction: column;
  }
}
</style>