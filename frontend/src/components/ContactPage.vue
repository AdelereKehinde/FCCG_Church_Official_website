<template>
  <div class="contact-page">
    <div class="container">
      <div class="page-header">
        <h1>Contact Us</h1>
        <p>We'd love to hear from you. Get in touch with The Fear of God Gospel Church</p>
      </div>

      <div class="contact-container">
        <!-- Contact Information -->
        <div class="contact-info">
          <div class="info-card">
            <div class="info-icon">📍</div>
            <div class="info-content">
              <h3>Our Location</h3>
              <p>The Fear of God Gospel Church<br>Ilogbo Ota<br>Ogun State, Nigeria</p>
              <button @click="openMap" class="map-btn">View on Map</button>
            </div>
          </div>

          <div class="info-card">
            <div class="info-icon">📞</div>
            <div class="info-content">
              <h3>Phone Numbers</h3>
              <p>08082133527<br>08029566341</p>
              <button @click="callChurch" class="call-btn">Call Now</button>
            </div>
          </div>

          <div class="info-card">
            <div class="info-icon">⏰</div>
            <div class="info-content">
              <h3>Service Times</h3>
              <div class="service-times">
                <div class="service-item">
                  <strong>Sunday Service:</strong>
                  <span>8:00 AM - 11:30 AM</span>
                </div>
                <div class="service-item">
                  <strong>Divine Encounter (Tue):</strong>
                  <span>5:00 PM - 7:00 PM</span>
                </div>
                <div class="service-item">
                  <strong>Hour of Mercy (Thu):</strong>
                  <span>6:00 PM - 7:00 PM</span>
                </div>
                <div class="service-item">
                  <strong>Last Friday Vigil:</strong>
                  <span>10:00 PM - 5:00 AM</span>
                </div>
              </div>
            </div>
          </div>

          <div class="info-card">
            <div class="info-icon">👨‍💼</div>
            <div class="info-content">
              <h3>Pastor Ademola Adelere</h3>
              <p>General Overseer</p>
              <p>Contact for spiritual guidance and counseling</p>
            </div>
          </div>
        </div>

        <!-- Contact Form -->
        <div class="contact-form-section">
          <div class="form-card">
            <h2>Send Us a Message</h2>
            <p>Fill out the form below and we'll get back to you promptly</p>

            <form @submit.prevent="submitContactForm" class="contact-form">
              <div class="form-row">
                <div class="form-group">
                  <label>Full Name *</label>
                  <input type="text" v-model="contactForm.name" required 
                         placeholder="Your full name">
                </div>
                <div class="form-group">
                  <label>Phone Number</label>
                  <input type="tel" v-model="contactForm.phone" 
                         placeholder="Your phone number">
                </div>
              </div>

              <div class="form-group">
                <label>Email Address *</label>
                <input type="email" v-model="contactForm.email" required 
                       placeholder="Your email address">
              </div>

              <div class="form-group">
                <label>Subject *</label>
                <select v-model="contactForm.subject" required class="subject-select">
                  <option value="">Select a subject</option>
                  <option value="general">General Inquiry</option>
                  <option value="prayer">Prayer Request</option>
                  <option value="counseling">Spiritual Counseling</option>
                  <option value="membership">Church Membership</option>
                  <option value="ministry">Ministry Information</option>
                  <option value="event">Event Information</option>
                  <option value="giving">Giving & Donations</option>
                  <option value="other">Other</option>
                </select>
              </div>

              <div class="form-group">
                <label>Message *</label>
                <textarea v-model="contactForm.message" required 
                          placeholder="Please type your message here..."
                          rows="6"></textarea>
                <div class="char-count">{{ contactForm.message.length }}/1000</div>
              </div>

              <button type="submit" class="submit-btn" :disabled="submitting">
                {{ submitting ? 'Sending...' : 'Send Message' }}
              </button>
            </form>
          </div>
        </div>
      </div>

      <!-- Church Location Map -->
      <div class="map-section">
        <h2>Find Us</h2>
        <div class="map-container">
          <div class="map-placeholder">
            <div class="map-icon">🗺️</div>
            <h3>Church Location Map</h3>
            <p>The Fear of God Gospel Church, Ilogbo Ota, Ogun State</p>
            <button @click="openMap" class="btn-primary">Open in Google Maps</button>
          </div>
        </div>
      </div>

      <!-- Quick Actions -->
      <div class="quick-actions">
        <h2>Quick Connect</h2>
        <div class="action-buttons">
          <button @click="callChurch" class="action-btn call">
            <span class="icon">📞</span>
            <span>Call Church</span>
          </button>
          <button @click="openWhatsApp" class="action-btn whatsapp">
            <span class="icon">💬</span>
            <span>WhatsApp</span>
          </button>
          <button @click="sendEmail" class="action-btn email">
            <span class="icon">📧</span>
            <span>Send Email</span>
          </button>
          <button @click="getDirections" class="action-btn directions">
            <span class="icon">🧭</span>
            <span>Get Directions</span>
          </button>
        </div>
      </div>
    </div>

    <!-- Success Modal -->
    <div v-if="showSuccessModal" class="success-modal">
      <div class="modal-content">
        <div class="success-icon">✅</div>
        <h2>Message Sent Successfully!</h2>
        <p>Thank you for contacting The Fear of God Gospel Church. We have received your message and will get back to you within 24 hours.</p>
        <p>For urgent matters, please call us directly at <strong>08082133527</strong>.</p>
        <button @click="showSuccessModal = false" class="btn-primary">Continue</button>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'

export default {
  name: 'ContactPage',
  setup() {
    const contactForm = ref({
      name: '',
      phone: '',
      email: '',
      subject: '',
      message: ''
    })

    const submitting = ref(false)
    const showSuccessModal = ref(false)

    // 📨 Submit Contact Form
    const submitContactForm = async () => {
      // prevent spamming
      if (submitting.value) return 

      submitting.value = true

      if (contactForm.value.message.length > 1000) {
        alert('Message must be 1000 characters or less')
        submitting.value = false
        return
      }

      try {
        const res = await fetch("http://127.0.0.1:8000/contact/send", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(contactForm.value)
        })

        if (!res.ok) throw new Error("Failed to send message")

        // Reset fields after success
        contactForm.value = { name: '', phone: '', email: '', subject: '', message: '' }
        showSuccessModal.value = true
      } catch (err) {
        alert("Network error. Please try again.")
        console.error(err)
      } finally {
        submitting.value = false
      }
    }

    // 📌 Quick Action Buttons
    const openMap = () => {
      const address = encodeURIComponent('The Fear of God Gospel Church, Ilogbo Ota, Ogun State')
      window.open(`https://www.google.com/maps/search/?api=1&query=${address}`, '_blank')
    }

    const callChurch = () => window.open('tel:08082133527')

    const openWhatsApp = () => {
      const message = encodeURIComponent('Hello The Fear of God Gospel Church, I would like to get more information.')
      window.open(`https://wa.me/2348082133527?text=${message}`, '_blank')
    }

    const sendEmail = () => {
      window.location.href = 'mailto:info@fearofgodchurch.org?subject=Inquiry from Website'
    }

    const getDirections = () => {
      const address = encodeURIComponent('The Fear of God Gospel Church, Ilogbo Ota, Ogun State')
      window.open(`https://www.google.com/maps/dir/?api=1&destination=${address}`, '_blank')
    }

    // 🧾 Prefill if user logged in
    onMounted(() => {
      const user = JSON.parse(localStorage.getItem('user') || '{}')
      if (user) {
        contactForm.value.name = user.full_name || ''
        contactForm.value.email = user.email || ''
        contactForm.value.phone = user.phone || ''
      }
    })

    return {
      contactForm,
      submitting,
      showSuccessModal,
      submitContactForm,
      openMap,
      callChurch,
      openWhatsApp,
      sendEmail,
      getDirections
    }
  }
}
</script>

<style scoped>
.contact-page {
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

.contact-container {
  display: grid;
  grid-template-columns: 1fr 1.2fr;
  gap: 3rem;
  margin-bottom: 4rem;
}

.contact-info {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.info-card {
  background: white;
  padding: 2rem;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
  display: flex;
  align-items: flex-start;
  gap: 1.5rem;
  transition: transform 0.3s ease;
}

.info-card:hover {
  transform: translateY(-5px);
}

.info-icon {
  font-size: 2.5rem;
  background: #FFD700;
  color: #2C3E50;
  padding: 1rem;
  border-radius: 50%;
  min-width: 70px;
  height: 70px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.info-content h3 {
  color: #2C3E50;
  margin-bottom: 1rem;
}

.info-content p {
  color: #34495E;
  line-height: 1.6;
  margin-bottom: 1rem;
}

.service-times {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.service-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0.5rem 0;
  border-bottom: 1px solid #f0f0f0;
}

.service-item:last-child {
  border-bottom: none;
}

.service-item strong {
  color: #2C3E50;
}

.service-item span {
  color: #34495E;
  font-weight: 500;
}

.map-btn,
.call-btn {
  background: #FFD700;
  color: #2C3E50;
  border: none;
  padding: 0.75rem 1.5rem;
  border-radius: 6px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.map-btn:hover,
.call-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(255,215,0,0.3);
}

/* Contact Form */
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

.contact-form {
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

.subject-select {
  background: white;
  cursor: pointer;
}

.char-count {
  text-align: right;
  font-size: 0.8rem;
  color: #7F8C8D;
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

/* Map Section */
.map-section {
  margin-bottom: 4rem;
}

.map-section h2 {
  text-align: center;
  color: #2C3E50;
  margin-bottom: 2rem;
}

.map-container {
  background: white;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
  height: 400px;
}

.map-placeholder {
  height: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
  color: #6c757d;
}

.map-icon {
  font-size: 4rem;
  margin-bottom: 1rem;
}

.map-placeholder h3 {
  color: #2C3E50;
  margin-bottom: 0.5rem;
}

.map-placeholder p {
  margin-bottom: 1.5rem;
  text-align: center;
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

/* Quick Actions */
.quick-actions {
  margin-bottom: 4rem;
}

.quick-actions h2 {
  text-align: center;
  color: #2C3E50;
  margin-bottom: 2rem;
}

.action-buttons {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1rem;
}

.action-btn {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.5rem;
  padding: 2rem 1rem;
  border: none;
  border-radius: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  font-size: 1.1rem;
}

.action-btn .icon {
  font-size: 2rem;
}

.action-btn.call {
  background: #28a745;
  color: white;
}

.action-btn.whatsapp {
  background: #25D366;
  color: white;
}

.action-btn.email {
  background: #007bff;
  color: white;
}

.action-btn.directions {
  background: #6f42c1;
  color: white;
}

.action-btn:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 25px rgba(0,0,0,0.2);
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

@media (max-width: 768px) {
  .contact-container {
    grid-template-columns: 1fr;
  }
  
  .form-row {
    grid-template-columns: 1fr;
  }
  
  .action-buttons {
    grid-template-columns: 1fr 1fr;
  }
  
  .info-card {
    flex-direction: column;
    text-align: center;
  }
  
  .service-item {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.25rem;
  }
}
</style>