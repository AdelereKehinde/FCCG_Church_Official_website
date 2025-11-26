<template>
  <div class="ministries-page">
    <div class="container">
      <div class="page-header">
        <h1>Church Ministries</h1>
        <p>Discover your place in God's family and serve with purpose</p>
      </div>

      <!-- Ministries Grid -->
      <div class="ministries-grid">
        <div v-for="ministry in ministries" :key="ministry.id" class="ministry-card">
          <div class="ministry-image">
            <img :src="ministry.image_url || '/default-ministry.jpg'" :alt="ministry.name">
            <div class="ministry-overlay">
              <button @click="viewMinistry(ministry)" class="view-btn">Learn More</button>
            </div>
          </div>
          <div class="ministry-content">
            <h3>{{ ministry.name }}</h3>
            <p class="ministry-leader">
              <span class="icon">👨‍💼</span>
              Leader: {{ ministry.leader }}
            </p>
            <p class="ministry-email">
              <span class="icon">📧</span>
              {{ ministry.contact_email }}
            </p>
            <p class="ministry-times">
              <span class="icon">⏰</span>
              {{ ministry.meeting_times }}
            </p>
            <p class="ministry-description">
              {{ truncateText(ministry.description, 120) }}
            </p>
            <div class="ministry-actions">
              <button @click="viewMinistry(ministry)" class="btn-primary">Join Ministry</button>
              <button @click="contactMinistry(ministry)" class="btn-secondary">Contact</button>
            </div>
          </div>
        </div>
      </div>

      <!-- Ministry Modal -->
      <div v-if="selectedMinistry" class="ministry-modal">
        <div class="modal-content">
          <button class="close-btn" @click="selectedMinistry = null">×</button>
          <div class="modal-body">
            <div class="ministry-hero">
              <img :src="selectedMinistry.image_url || '/default-ministry.jpg'" :alt="selectedMinistry.name">
              <div class="hero-content">
                <h2>{{ selectedMinistry.name }}</h2>
                <p class="ministry-tagline">Serving God through {{ selectedMinistry.name.toLowerCase() }}</p>
              </div>
            </div>
            
            <div class="ministry-details">
              <div class="detail-section">
                <h3>About This Ministry</h3>
                <p>{{ selectedMinistry.description }}</p>
              </div>

              <div class="detail-grid">
                <div class="detail-card">
                  <div class="detail-icon">👨‍💼</div>
                  <div class="detail-info">
                    <h4>Ministry Leader</h4>
                    <p>{{ selectedMinistry.leader }}</p>
                  </div>
                </div>

                <div class="detail-card">
                  <div class="detail-icon">📧</div>
                  <div class="detail-info">
                    <h4>Contact Email</h4>
                    <p>{{ selectedMinistry.contact_email }}</p>
                  </div>
                </div>

                <div class="detail-card">
                  <div class="detail-icon">⏰</div>
                  <div class="detail-info">
                    <h4>Meeting Times</h4>
                    <p>{{ selectedMinistry.meeting_times }}</p>
                  </div>
                </div>

                <div class="detail-card">
                  <div class="detail-icon">📍</div>
                  <div class="detail-info">
                    <h4>Meeting Location</h4>
                    <p>Church Premises</p>
                  </div>
                </div>
              </div>

              <div class="join-section">
                <h3>Join This Ministry</h3>
                <p>Interested in serving in the {{ selectedMinistry.name }}? Fill out the form below:</p>
                
                <form @submit.prevent="submitJoinForm" class="join-form">
                  <div class="form-row">
                    <div class="form-group">
                      <label>Full Name *</label>
                      <input type="text" v-model="joinForm.name" required>
                    </div>
                    <div class="form-group">
                      <label>Phone Number *</label>
                      <input type="tel" v-model="joinForm.phone" required>
                    </div>
                  </div>
                  
                  <div class="form-group">
                    <label>Email Address *</label>
                    <input type="email" v-model="joinForm.email" required>
                  </div>

                  <div class="form-group">
                    <label>Why do you want to join this ministry?</label>
                    <textarea v-model="joinForm.message" rows="4" 
                              placeholder="Share your passion and experience..."></textarea>
                  </div>

                  <button type="submit" class="btn-primary" :disabled="joining">
                    {{ joining ? 'Submitting...' : 'Submit Interest Form' }}
                  </button>
                </form>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'

export default {
  name: 'MinistriesPage',
  setup() {
    const ministries = ref([])
    const selectedMinistry = ref(null)
    const joining = ref(false)

    const joinForm = ref({
      name: '',
      phone: '',
      email: '',
      message: ''
    })

    const ministriesData = [
      {
        id: 1,
        name: 'Youth Ministry',
        description: 'A vibrant community for young people ages 13-35 to grow in faith, build relationships, and serve God. We meet weekly for Bible study, fellowship, and outreach activities.',
        leader: 'Bro. David Johnson',
        contact_email: 'youth@fearofgodchurch.org',
        meeting_times: 'Fridays 5:00 PM - 7:00 PM',
        image_url: '/youth-ministry.jpg'
      },
      {
        id: 2,
        name: 'Women Ministry',
        description: 'Empowering women of all ages through Bible study, prayer, and fellowship. We support each other in our spiritual journeys and serve our community together.',
        leader: 'Sis. Sarah Williams',
        contact_email: 'women@fearofgodchurch.org',
        meeting_times: 'Tuesdays 10:00 AM - 12:00 PM',
        image_url: '/women-ministry.jpg'
      },
      {
        id: 3,
        name: 'Men Ministry',
        description: 'Building godly men through accountability, discipleship, and service. We strive to be better husbands, fathers, and leaders in our community.',
        leader: 'Bro. Michael Brown',
        contact_email: 'men@fearofgodchurch.org',
        meeting_times: 'Saturdays 8:00 AM - 10:00 AM',
        image_url: '/men-ministry.jpg'
      },
      {
        id: 4,
        name: 'Choir & Worship',
        description: 'Leading the congregation in worship through music and praise. We use our talents to glorify God and create an atmosphere for His presence.',
        leader: 'Sis. Grace Thompson',
        contact_email: 'choir@fearofgodchurch.org',
        meeting_times: 'Thursdays 6:00 PM - 8:00 PM',
        image_url: '/choir-ministry.jpg'
      },
      {
        id: 5,
        name: 'Children Ministry',
        description: 'Nurturing the faith of our children through age-appropriate Bible teaching, activities, and worship. Building the next generation of believers.',
        leader: 'Sis. Elizabeth Davis',
        contact_email: 'children@fearofgodchurch.org',
        meeting_times: 'Sundays 8:00 AM - 11:30 AM',
        image_url: '/children-ministry.jpg'
      },
      {
        id: 6,
        name: 'Prayer Warriors',
        description: 'Dedicated to intercessory prayer for the church, community, and nations. We believe in the power of prayer to transform lives and situations.',
        leader: 'Bro. Daniel Wilson',
        contact_email: 'prayer@fearofgodchurch.org',
        meeting_times: 'Daily 6:00 AM - 7:00 AM',
        image_url: '/prayer-ministry.jpg'
      }
    ]

    const fetchMinistries = async () => {
      try {
        const response = await fetch('/api/ministries')
        if (response.ok) {
          ministries.value = await response.json()
        } else {
          // Fallback to local data
          ministries.value = ministriesData
        }
      } catch (error) {
        console.error('Error fetching ministries:', error)
        ministries.value = ministriesData
      }
    }

    const viewMinistry = (ministry) => {
      selectedMinistry.value = ministry
      // Reset form
      joinForm.value = { name: '', phone: '', email: '', message: '' }
    }

    const contactMinistry = (ministry) => {
      window.location.href = `mailto:${ministry.contact_email}`
    }

    const submitJoinForm = async () => {
      joining.value = true
      
      // Simulate form submission
      setTimeout(() => {
        alert(`Thank you ${joinForm.value.name}! Your interest in joining the ${selectedMinistry.value.name} has been submitted. We will contact you soon.`)
        selectedMinistry.value = null
        joining.value = false
      }, 1000)
    }

    const truncateText = (text, length) => {
      if (!text) return ''
      return text.length > length ? text.substring(0, length) + '...' : text
    }

    onMounted(() => {
      fetchMinistries()
    })

    return {
      ministries,
      selectedMinistry,
      joinForm,
      joining,
      viewMinistry,
      contactMinistry,
      submitJoinForm,
      truncateText
    }
  }
}
</script>

<style scoped>
.ministries-page {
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

.ministries-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
  gap: 2rem;
  margin-bottom: 3rem;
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
  position: relative;
  height: 200px;
  overflow: hidden;
}

.ministry-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.ministry-overlay {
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
}

.ministry-card:hover .ministry-overlay {
  opacity: 1;
}

.view-btn {
  background: #FFD700;
  color: #2C3E50;
  border: none;
  padding: 10px 20px;
  border-radius: 6px;
  font-weight: 600;
  cursor: pointer;
}

.ministry-content {
  padding: 1.5rem;
}

.ministry-content h3 {
  color: #2C3E50;
  margin-bottom: 1rem;
  font-size: 1.3rem;
}

.ministry-leader,
.ministry-email,
.ministry-times {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  margin-bottom: 0.5rem;
  color: #34495E;
  font-size: 0.9rem;
}

.ministry-description {
  color: #555;
  line-height: 1.5;
  margin: 1rem 0;
  font-size: 0.9rem;
}

.ministry-actions {
  display: flex;
  gap: 0.5rem;
  margin-top: 1.5rem;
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

/* Ministry Modal */
.ministry-modal {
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
  max-width: 800px;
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

.ministry-hero {
  position: relative;
  height: 200px;
  overflow: hidden;
}

.ministry-hero img {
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
  margin-bottom: 0.5rem;
}

.ministry-tagline {
  color: #FFD700;
  font-style: italic;
}

.ministry-details {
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

.detail-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1rem;
  margin: 2rem 0;
}

.detail-card {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 1rem;
  background: #f8f9fa;
  border-radius: 8px;
}

.detail-icon {
  font-size: 2rem;
}

.detail-info h4 {
  color: #2C3E50;
  margin-bottom: 0.25rem;
  font-size: 0.9rem;
}

.detail-info p {
  color: #34495E;
  font-weight: 600;
}

.join-section {
  background: #f8f9fa;
  padding: 2rem;
  border-radius: 12px;
  margin-top: 2rem;
}

.join-form {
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

@media (max-width: 768px) {
  .ministries-grid {
    grid-template-columns: 1fr;
  }
  
  .form-row {
    grid-template-columns: 1fr;
  }
  
  .detail-grid {
    grid-template-columns: 1fr;
  }
  
  .ministry-actions {
    flex-direction: column;
  }
}
</style>