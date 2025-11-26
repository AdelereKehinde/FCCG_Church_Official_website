<template>
  <div class="prayer-page">
    <div class="container">
      <div class="page-header">
        <h1>Prayer Requests</h1>
        <p>"Do not be anxious about anything, but in every situation, by prayer and petition, with thanksgiving, present your requests to God." - Philippians 4:6</p>
      </div>

      <div class="prayer-container">
        <!-- Prayer Form -->
        <div class="prayer-form-section">
          <div class="form-card">
            <h2>Submit Prayer Request</h2>
            <p>Our prayer team is standing by to intercede for you</p>
            
            <form @submit.prevent="submitPrayerRequest" class="prayer-form">
              <div class="form-row">
                <div class="form-group">
                  <label>Your Name *</label>
                  <input type="text" v-model="prayerForm.name" required 
                         placeholder="Enter your full name">
                </div>
                <div class="form-group">
                  <label>Phone Number</label>
                  <input type="tel" v-model="prayerForm.phone" 
                         placeholder="Your contact number">
                </div>
              </div>

              <div class="form-group">
                <label>Email Address *</label>
                <input type="email" v-model="prayerForm.email" required 
                       placeholder="Your email address">
              </div>

              <div class="form-group">
                <label>Prayer Category</label>
                <select v-model="prayerForm.category" class="category-select">
                  <option value="general">General Prayer</option>
                  <option value="healing">Healing & Health</option>
                  <option value="financial">Financial Breakthrough</option>
                  <option value="family">Family & Relationships</option>
                  <option value="career">Career & Business</option>
                  <option value="salvation">Salvation of Loved Ones</option>
                  <option value="deliverance">Deliverance & Freedom</option>
                  <option value="guidance">Guidance & Direction</option>
                </select>
              </div>

              <div class="form-group">
                <label>Prayer Request *</label>
                <textarea v-model="prayerForm.request" required 
                          placeholder="Please share your prayer need in detail..."
                          rows="6"></textarea>
                <div class="char-count">{{ prayerForm.request.length }}/500</div>
              </div>

              <div class="form-group">
                <label class="checkbox-label">
                  <input type="checkbox" v-model="prayerForm.isAnonymous">
                  <span>Submit anonymously</span>
                </label>
              </div>

              <div class="form-group">
                <label class="checkbox-label">
                  <input type="checkbox" v-model="prayerForm.allowSharing" required>
                  <span>I give permission for this request to be shared with the prayer team *</span>
                </label>
              </div>

              <button type="submit" class="submit-btn" :disabled="submitting">
                {{ submitting ? 'Submitting...' : 'Submit Prayer Request' }}
              </button>
            </form>
          </div>
        </div>

        <!-- Prayer Wall -->
        <div class="prayer-wall-section">
          <div class="section-header">
            <h2>Prayer Wall</h2>
            <p>Join us in praying for these needs</p>
          </div>

          <div class="prayer-wall">
            <div v-for="prayer in publicPrayers" :key="prayer.id" class="prayer-card">
              <div class="prayer-header">
                <div class="prayer-meta">
                  <span class="prayer-category">{{ getCategoryLabel(prayer.category) }}</span>
                  <span class="prayer-date">{{ formatDate(prayer.created_at) }}</span>
                </div>
                <div class="prayer-actions">
                  <button @click="prayForRequest(prayer)" class="pray-btn">
                    🙏 Pray
                  </button>
                </div>
              </div>
              
              <div class="prayer-content">
                <p>{{ prayer.request }}</p>
              </div>

              <div class="prayer-footer">
                <div class="prayer-stats">
                  <span class="prayer-count">
                    💫 {{ prayer.prayer_count || 0 }} people prayed
                  </span>
                </div>
                <div class="prayer-response">
                  <button @click="showResponseForm(prayer)" class="response-btn">
                    💌 Encourage
                  </button>
                </div>
              </div>
            </div>
          </div>

          <div class="empty-state" v-if="publicPrayers.length === 0">
            <div class="empty-icon">🙏</div>
            <h3>No prayer requests yet</h3>
            <p>Be the first to share a prayer need</p>
          </div>
        </div>
      </div>

      <!-- Prayer Resources -->
      <div class="prayer-resources">
        <h2>Prayer Resources</h2>
        <div class="resources-grid">
          <div class="resource-card">
            <div class="resource-icon">⏰</div>
            <h3>Prayer Times</h3>
            <p>Join our daily prayer sessions</p>
            <ul>
              <li>Morning: 6:00 AM - 7:00 AM</li>
              <li>Noon: 12:00 PM - 1:00 PM</li>
              <li>Evening: 6:00 PM - 7:00 PM</li>
            </ul>
          </div>

          <div class="resource-card">
            <div class="resource-icon">📞</div>
            <h3>Prayer Hotline</h3>
            <p>Call for immediate prayer support</p>
            <p class="hotline-number">08082133527</p>
            <small>Available 24/7</small>
          </div>

          <div class="resource-card">
            <div class="resource-icon">👥</div>
            <h3>Prayer Warriors</h3>
            <p>Join our dedicated prayer team</p>
            <button class="btn-outline">Become a Prayer Warrior</button>
          </div>
        </div>
      </div>
    </div>

    <!-- Success Modal -->
    <div v-if="showSuccessModal" class="success-modal">
      <div class="modal-content">
        <div class="success-icon">✨</div>
        <h2>Prayer Request Submitted!</h2>
        <p>Your prayer request has been received. Our prayer team will begin interceding for you immediately.</p>
        <p><strong>Bible Promise:</strong> "And the prayer offered in faith will make the sick person well; the Lord will raise them up." - James 5:15</p>
        <button @click="showSuccessModal = false" class="btn-primary">Continue</button>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'

export default {
  name: 'PrayerRequestPage',
  setup() {
    const prayerForm = ref({
      name: '',
      phone: '',
      email: '',
      category: 'general',
      request: '',
      isAnonymous: false,
      allowSharing: false
    })

    const prayers = ref([])
    const submitting = ref(false)
    const showSuccessModal = ref(false)

    const samplePrayers = [
      {
        id: 1,
        name: 'Brother David',
        category: 'healing',
        request: 'Please pray for complete healing from chronic back pain. I believe God is my healer.',
        created_at: new Date('2024-01-20'),
        prayer_count: 12,
        isAnonymous: false,
        allowSharing: true
      },
      {
        id: 2,
        name: 'Sister Grace',
        category: 'financial',
        request: 'Praying for financial breakthrough to pay my children\'s school fees and settle outstanding debts.',
        created_at: new Date('2024-01-19'),
        prayer_count: 8,
        isAnonymous: false,
        allowSharing: true
      },
      {
        id: 3,
        name: 'Anonymous',
        category: 'family',
        request: 'Please pray for restoration in my marriage. We are going through difficult times and need God\'s intervention.',
        created_at: new Date('2024-01-18'),
        prayer_count: 15,
        isAnonymous: true,
        allowSharing: true
      }
    ]

    const publicPrayers = computed(() =>
      prayers.value.filter(prayer => prayer.allowSharing)
    )

    const submitPrayerRequest = async () => {
      if (prayerForm.value.request.length > 500) {
        alert('Prayer request must be 500 characters or less')
        return
      }

      submitting.value = true

      try {
        const payload = {
  title: prayerForm.value.name + "'s Prayer Request",  // or any title
  description: prayerForm.value.request,
  contact_info: {
    name: prayerForm.value.name,
    email: prayerForm.value.email,
    phone: prayerForm.value.phone
  },
  prayer_focus: prayerForm.value.category,
  is_anonymous: prayerForm.value.isAnonymous,
  is_urgent: false  // optional, or add a checkbox if needed
}

        const res = await fetch('http://127.0.0.1:8000/api/prayer-requests', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload)
        })

        if (!res.ok) throw new Error(`HTTP ${res.status}`)

        const newPrayer = await res.json()

        prayers.value.unshift({
          id: newPrayer.id,
          name: newPrayer.name,
          phone: newPrayer.phone,
          email: newPrayer.email,
          category: newPrayer.category,
          request: newPrayer.request,
          isAnonymous: newPrayer.is_anonymous,
          allowSharing: newPrayer.allow_sharing,
          created_at: newPrayer.created_at,
          prayer_count: 0
        })

        prayerForm.value = {
          name: '',
          phone: '',
          email: '',
          category: 'general',
          request: '',
          isAnonymous: false,
          allowSharing: false
        }

        showSuccessModal.value = true
      } catch (err) {
        console.error('Error submitting prayer request:', err)
        alert('Failed to submit prayer request. Please try again.')
      } finally {
        submitting.value = false
      }
    }

    const prayForRequest = (prayer) => {
      prayer.prayer_count = (prayer.prayer_count || 0) + 1
      alert(`Thank you for praying for ${prayer.isAnonymous ? 'this need' : prayer.name}!`)
    }

    const showResponseForm = (prayer) => {
      const message = prompt(`Write an encouraging message for ${prayer.isAnonymous ? 'this person' : prayer.name}:`)
      if (message) alert('Your encouraging message has been sent!')
    }

    const getCategoryLabel = (category) => {
      const categories = {
        general: 'General',
        healing: 'Healing',
        financial: 'Financial',
        family: 'Family',
        career: 'Career',
        salvation: 'Salvation',
        deliverance: 'Deliverance',
        guidance: 'Guidance'
      }
      return categories[category] || 'General'
    }

    const formatDate = (date) => {
      return new Date(date).toLocaleDateString('en-US', { month: 'short', day: 'numeric' })
    }

    onMounted(() => {
      prayers.value = samplePrayers

      const user = JSON.parse(localStorage.getItem('user') || '{}')
      if (user) {
        prayerForm.value.name = user.full_name || ''
        prayerForm.value.email = user.email || ''
        prayerForm.value.phone = user.phone || ''
      }
    })

    return {
      prayerForm,
      prayers,
      publicPrayers,
      submitting,
      showSuccessModal,
      submitPrayerRequest,
      prayForRequest,
      showResponseForm,
      getCategoryLabel,
      formatDate
    }
  }
}
</script>


<style scoped>
.prayer-page {
  min-height: 100vh;
  background: linear-gradient(135deg, #FFF8DC 0%, #FFFFFF 50%, #F0E68C 100%);
  padding: 2rem 0;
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
  font-style: italic;
}

.prayer-container {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 3rem;
  margin-bottom: 4rem;
}

.form-card {
  background: white;
  padding: 2rem;
  border-radius: 12px;
  box-shadow: 0 10px 30px rgba(0,0,0,0.1);
}

.form-card h2 {
  color: #2C3E50;
  margin-bottom: 0.5rem;
}

.form-card > p {
  color: #7F8C8D;
  margin-bottom: 2rem;
}

.prayer-form {
  display: flex;
  flex-direction: column;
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

.category-select {
  background: white;
  cursor: pointer;
}

.char-count {
  text-align: right;
  font-size: 0.8rem;
  color: #7F8C8D;
  margin-top: 0.25rem;
}

.checkbox-label {
  display: flex;
  align-items: flex-start;
  gap: 0.5rem;
  font-weight: normal;
  cursor: pointer;
}

.checkbox-label input {
  width: auto;
  margin-top: 0.25rem;
}

.submit-btn {
  background: linear-gradient(45deg, #FFD700, #FBC02D);
  color: #2C3E50;
  border: none;
  padding: 16px;
  border-radius: 8px;
  font-size: 1.1rem;
  font-weight: bold;
  cursor: pointer;
  transition: all 0.3s ease;
  margin-top: 1rem;
}

.submit-btn:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 10px 25px rgba(255,215,0,0.3);
}

.submit-btn:disabled {
  opacity: 0.7;
  cursor: not-allowed;
}

/* Prayer Wall */
.prayer-wall-section {
  background: white;
  padding: 2rem;
  border-radius: 12px;
  box-shadow: 0 10px 30px rgba(0,0,0,0.1);
  max-height: 600px;
  overflow-y: auto;
}

.section-header {
  text-align: center;
  margin-bottom: 2rem;
}

.section-header h2 {
  color: #2C3E50;
  margin-bottom: 0.5rem;
}

.section-header p {
  color: #7F8C8D;
}

.prayer-wall {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.prayer-card {
  background: #f8f9fa;
  padding: 1.5rem;
  border-radius: 8px;
  border-left: 4px solid #FFD700;
}

.prayer-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 1rem;
}

.prayer-meta {
  display: flex;
  flex-direction: column;
  gap: 0.25rem;
}

.prayer-category {
  background: #FFD700;
  color: #2C3E50;
  padding: 0.25rem 0.5rem;
  border-radius: 12px;
  font-size: 0.8rem;
  font-weight: 600;
  display: inline-block;
}

.prayer-date {
  color: #7F8C8D;
  font-size: 0.8rem;
}

.prayer-actions {
  display: flex;
  gap: 0.5rem;
}

.pray-btn {
  background: #FFD700;
  color: #2C3E50;
  border: none;
  padding: 0.5rem 1rem;
  border-radius: 6px;
  font-size: 0.8rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.pray-btn:hover {
  transform: translateY(-1px);
  box-shadow: 0 2px 8px rgba(255,215,0,0.3);
}

.prayer-content p {
  color: #2C3E50;
  line-height: 1.6;
  margin-bottom: 1rem;
}

.prayer-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.prayer-stats {
  color: #7F8C8D;
  font-size: 0.9rem;
}

.response-btn {
  background: transparent;
  color: #FFD700;
  border: 1px solid #FFD700;
  padding: 0.5rem 1rem;
  border-radius: 6px;
  font-size: 0.8rem;
  cursor: pointer;
  transition: all 0.3s ease;
}

.response-btn:hover {
  background: #FFD700;
  color: #2C3E50;
}

.empty-state {
  text-align: center;
  padding: 3rem 2rem;
  color: #7F8C8D;
}

.empty-icon {
  font-size: 4rem;
  margin-bottom: 1rem;
}

.empty-state h3 {
  color: #2C3E50;
  margin-bottom: 0.5rem;
}

/* Prayer Resources */
.prayer-resources {
  margin-top: 4rem;
}

.prayer-resources h2 {
  text-align: center;
  color: #2C3E50;
  margin-bottom: 2rem;
}

.resources-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 2rem;
}

.resource-card {
  background: white;
  padding: 2rem;
  border-radius: 12px;
  text-align: center;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
  transition: transform 0.3s ease;
}

.resource-card:hover {
  transform: translateY(-5px);
}

.resource-icon {
  font-size: 3rem;
  margin-bottom: 1rem;
}

.resource-card h3 {
  color: #2C3E50;
  margin-bottom: 1rem;
}

.resource-card p {
  color: #34495E;
  margin-bottom: 1.5rem;
}

.resource-card ul {
  text-align: left;
  color: #34495E;
  list-style: none;
  padding: 0;
}

.resource-card li {
  margin-bottom: 0.5rem;
  padding-left: 1.5rem;
  position: relative;
}

.resource-card li:before {
  content: '•';
  color: #FFD700;
  position: absolute;
  left: 0;
}

.hotline-number {
  font-size: 1.5rem;
  font-weight: bold;
  color: #FFD700;
  margin: 1rem 0;
}

.btn-outline {
  background: transparent;
  color: #FFD700;
  border: 2px solid #FFD700;
  padding: 0.75rem 1.5rem;
  border-radius: 6px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-outline:hover {
  background: #FFD700;
  color: #2C3E50;
}

/* Success Modal */
.success-modal {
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

.success-modal .modal-content {
  background: white;
  padding: 3rem;
  border-radius: 12px;
  text-align: center;
  max-width: 500px;
  width: 100%;
}

.success-icon {
  font-size: 4rem;
  margin-bottom: 1rem;
}

.success-modal h2 {
  color: #2C3E50;
  margin-bottom: 1rem;
}

.success-modal p {
  color: #34495E;
  margin-bottom: 1rem;
  line-height: 1.6;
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
  margin-top: 1rem;
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(255,215,0,0.3);
}

@media (max-width: 768px) {
  .prayer-container {
    grid-template-columns: 1fr;
  }
  
  .form-row {
    grid-template-columns: 1fr;
  }
  
  .resources-grid {
    grid-template-columns: 1fr;
  }
  
  .prayer-header {
    flex-direction: column;
    gap: 1rem;
  }
  
  .prayer-footer {
    flex-direction: column;
    gap: 1rem;
    align-items: flex-start;
  }
}
</style>