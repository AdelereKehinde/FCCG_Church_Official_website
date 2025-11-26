<template>
  <div class="main-app">
    <!-- Main Content -->
    <main class="main-content">
      <!-- 🌟 HERO SECTION WITH PASTOR ADEMOLA -->
      <section class="hero-section">
        <div class="hero-background">
          <div class="church-bg-overlay"></div>
          <div class="floating-members"></div>
          <div class="light-rays"></div>
        </div>
        
        <div class="hero-container">
          <div class="hero-content">
            <div class="church-brand">
              <div class="church-logo-main">
                <img src="../assets/church-logo.png" alt="Church Logo" class="church-logo-large" />
                <h1 class="church-name-main">Fear God<br>Gospel Church</h1>
              </div>
              <p class="church-tagline">Where Faith Meets Miracle</p>
            </div>

            <div class="pastor-hero">
              <div class="pastor-image">
                <img src="../assets/pastor-ademola.jpg" alt="Pastor Ademola Adelere" />
                <div class="pastor-glow"></div>
              </div>
              <div class="pastor-message">
                <h2>Welcome Home</h2>
                <p class="pastor-quote">"For the Spirit God gave us does not make us timid, but gives us power, love and self-discipline."</p>
                <p class="pastor-reference">- 2 Timothy 1:7</p>
                <p class="pastor-signature">Pastor Ademola Adelere</p>
              </div>
            </div>

            <!-- 🎯 CALL TO ACTION -->
            <div class="cta-section">
              <div class="service-times">
                <div class="time-card">
                  <div class="time-icon">
                    <i class="fas fa-clock"></i>
                  </div>
                  <div class="time-details">
                    <h3>Sunday Service</h3>
                    <p>8:00 AM - 11:00 AM</p>
                  </div>
                </div>
                <div class="time-card">
                  <div class="time-icon">
                    <i class="fas fa-bible"></i>
                  </div>
                  <div class="time-details">
                    <h3>Wednesday Bible Study</h3>
                    <p>5:30 PM - 7:00 PM</p>
                  </div>
                </div>
                <div class="time-card">
                  <div class="time-icon">
                    <i class="fas fa-music"></i>
                  </div>
                  <div class="time-details">
                    <h3>Friday Youth Service</h3>
                    <p>3:00 PM - 5:00 PM</p>
                  </div>
                </div>
              </div>

              <div class="action-buttons">
                <button class="cta-btn primary" @click="joinService">
                  <i class="fas fa-heart"></i> Join Us This Sunday
                </button>
                <button class="cta-btn secondary" @click="watchLive">
                  <i class="fas fa-tv"></i> Watch Live Stream
                </button>
                <button class="cta-btn outline" @click="takeTour">
                  <i class="fas fa-church"></i> Take Virtual Tour
                </button>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- 🚀 LOGIN INVITATION SECTION -->
      <section class="login-invitation-section">
        <div class="container">
          <div class="login-invitation-content">
            <div class="invitation-text">
              <h2>Become Part of Our Spiritual Family</h2>
              <p class="invitation-subtitle">Your journey to deeper faith and meaningful connections starts here</p>
              <div class="invitation-features">
                <div class="feature-item">
                  <i class="fas fa-users"></i>
                  <span>Join our growing community of believers</span>
                </div>
                <div class="feature-item">
                  <i class="fas fa-praying-hands"></i>
                  <span>Access exclusive prayer resources</span>
                </div>
                <div class="feature-item">
                  <i class="fas fa-calendar-alt"></i>
                  <span>Stay updated with church events</span>
                </div>
                <div class="feature-item">
                  <i class="fas fa-hands-helping"></i>
                  <span>Connect with ministry opportunities</span>
                </div>
              </div>
              <p class="invitation-cta">Ready to take the next step in your spiritual walk?</p>
            </div>
            <div class="login-action">
              <div class="login-card">
                <div class="login-icon">
                  <i class="fas fa-door-open"></i>
                </div>
                <h3>Your Spiritual Home Awaits</h3>
                <p>Join our digital sanctuary and experience the warmth of our church family online</p>
                <button class="login-invitation-btn" @click="goToLogin">
                  <i class="fas fa-sign-in-alt"></i>
                  Enter God's Presence
                </button>
                <p class="login-note">New to our church? You're especially welcome!</p>
              </div>
            </div>
          </div>
        </div>
      </section>

      <section class="salvation-section">
        <div class="container">
          <div class="salvation-content">
            <div class="salvation-header">
              <h2>Do You Want To Give Your Life To Christ?</h2>
              <p class="salvation-subtitle">Please Follow The Steps Below</p>
            </div>

            <div class="salvation-steps">
              <!-- Step 1 -->
              <div class="step-card">
                <div class="step-number">1</div>
                <div class="step-content">
                  <h3>Acknowledge all your sins <span class="scripture-ref">Acts 2:36-38</span></h3>
                  <p class="scripture-text">
                    "Therefore let all the house of Israel know assuredly, that God hath made the same Jesus, 
                    whom ye have crucified, both Lord and Christ. Now when they heard this, they were pricked 
                    in their heart, and said unto Peter and to the rest of the apostles, Men and brethren, 
                    what shall we do? Then Peter said unto them Repent, and be baptized every one of you in 
                    the name of Jesus Christ for the remission of sins, and ye shall receive the gift of the Holy."
                  </p>
                </div>
              </div>

              <!-- Step 2 -->
              <div class="step-card">
                <div class="step-number">2</div>
                <div class="step-content">
                  <h3>Confess those sins <span class="scripture-ref">Galatians 5:19-21</span></h3>
                  <p class="step-description">
                    Open your heart to God and confess all your sins before Him. He is faithful and just to forgive.
                  </p>
                </div>
              </div>

              <!-- Step 3 -->
              <div class="step-card">
                <div class="step-number">3</div>
                <div class="step-content">
                  <h3>Ask for forgiveness of sin <span class="scripture-ref">1 John 1:9</span></h3>
                  <p class="step-description">
                    Humbly ask God for forgiveness through the blood of Jesus Christ. He promises to cleanse us from all unrighteousness.
                  </p>
                </div>
              </div>

              <!-- Step 4 -->
              <div class="step-card">
                <div class="step-number">4</div>
                <div class="step-content">
                  <h3>Repent of those sins <span class="scripture-ref">Acts 3:19</span></h3>
                  <p class="step-description">
                    Turn away from your sins and commit to following Jesus Christ with your whole heart.
                  </p>
                </div>
              </div>
            </div>

            <!-- Message and Action Area -->
            <div class="salvation-action">
              <div class="message-area">
                <div class="message-header">
                  <i class="fas fa-comment-alt"></i>
                  <h4>Need Help With Your Decision?</h4>
                </div>
                <div class="message-content">
                  <p>Our prayer team is available to guide you through this important step and answer any questions you may have.</p>
                  <div class="message-actions">
                    <button class="message-btn primary" @click="sendPrayerRequest">
                      <i class="fas fa-praying-hands"></i> Send Prayer Request
                    </button>
                    <button class="message-btn secondary" @click="goToContact">
                      <i class="fas fa-user-friends"></i> Talk to Someone
                    </button>
                  </div>
                </div>
              </div>

              <div class="salvation-prayer">
                <div class="prayer-card">
                  <h4>Prayer of Salvation</h4>
                  <p class="prayer-text">
                    "Heavenly Father, I come to You in the name of Jesus. 
                    I acknowledge that I am a sinner and I repent of all my sins. 
                    I believe that Jesus Christ died for my sins, was buried, and rose again. 
                    I confess Jesus as my Lord and Savior. 
                    Thank You for saving me and making me a new creation in Christ. Amen."
                  </p>
                  <button class="prayer-action-btn" @click="acceptChrist">
                    <i class="fas fa-cross"></i> I Accept Jesus As My Lord
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>


      <!-- 🌟 FEATURED SERMON - PASTOR ADEMOLA -->
      <section class="featured-sermon">
        <div class="container">
          <div class="section-header">
            <h2>Latest from Pastor Ademola</h2>
            <p>Fresh manna from God's servant</p>
          </div>
          
          <div class="sermon-highlight" v-if="latestSermon">
            <div class="sermon-media">
              <div class="video-container">
                <div class="video-placeholder" v-if="!latestSermon.video_url">
                  <div class="anniversary-banner">
                    <img src="../assets/church_banner_anniversary.jpg" alt="Church Anniversary Celebration" />
                    <div class="banner-overlay">
                      <h3 class="anniversary-title">Annual Church Anniversary</h3>
                      <p class="anniversary-date">Join us for our special celebration!</p>
                      <button class="anniversary-btn" @click="viewAnniversary">
                        <i class="fas fa-info-circle"></i> Learn More
                      </button>
                    </div>
                  </div>
                </div>
              </div>
            </div>
            <div class="sermon-details">
              <h3>{{ latestSermon.title || "The Power of Faith in Difficult Times" }}</h3>
              <div class="sermon-meta">
                <div class="meta-item">
                  <span class="meta-icon"><i class="fas fa-user-tie"></i></span>
                  <span>Pastor Ademola Adelere</span>
                </div>
                <div class="meta-item">
                  <span class="meta-icon"><i class="fas fa-calendar"></i></span>
                  <span>{{ formatDate(latestSermon.sermon_date) || "November 15, 2024" }}</span>
                </div>
                <div class="meta-item">
                  <span class="meta-icon"><i class="fas fa-book-bible"></i></span>
                  <span>{{ latestSermon.scripture_passage || "Hebrews 11:1-6" }}</span>
                </div>
              </div>
              <p class="sermon-excerpt">{{ latestSermon.sermon_summary || "Join Pastor Ademola as he explores the profound power of faith during life's most challenging moments. Discover how to stand firm in God's promises when circumstances seem overwhelming." }}</p>
              <div class="sermon-actions">
                <button class="watch-btn primary" @click="goToSermons">
                  <i class="fas fa-play-circle"></i> Watch Full Message
                </button>
                <button class="watch-btn secondary" @click="downloadSermon">
                  <i class="fas fa-download"></i> Download Audio
                </button>
              </div>
            </div>
          </div>
        </div>
      </section>
<!-- 🎪 UPCOMING EVENTS -->
<section class="upcoming-events christmas-bg-section">
  <div class="section-overlay"></div>
  <div class="container">
    <div class="section-header">
      <h2>Christmas Celebrations</h2>
      <p>Join us for wonderful Christmas events and celebrations</p>
    </div>
    
    <div class="events-grid">
      <!-- Christmas Carol Event -->
      <div class="event-card christmas-event">
        <div class="event-badge christmas-badge">
          <i class="fas fa-snowflake"></i>
        </div>
        <div class="event-image">
          <img src="../assets/connect-bg.jpg" />
          <div class="christmas-overlay">
            <i class="fas fa-tree"></i>
            <i class="fas fa-gift"></i>
            <i class="fas fa-star"></i>
          </div>
        </div>
        <div class="event-content christmas-content">
          <h3>Christmas Carol Night</h3>
          <p class="event-date">
            <i class="fas fa-sleigh"></i> Christmas Eve • 6:00 PM
          </p>
          <p class="event-venue">
            <i class="fas fa-church"></i> Main Sanctuary
          </p>
          <p class="event-desc">Join us for a magical evening of Christmas carols, candlelight, and celebration of the birth of our Savior Jesus Christ. Special performances by the choir and children's ministry.</p>
          <button class="event-btn christmas-btn" @click="viewChristmasEvent">
            <i class="fas fa-candy-cane"></i> Join Celebration
          </button>
        </div>
      </div>

      <!-- Christmas Day Service -->
      <div class="event-card christmas-event">
        <div class="event-badge christmas-badge">
          <i class="fas fa-star"></i>
        </div>
        <div class="event-image">
          <img src="../assets/gideon.jpg" alt="Christmas Day Service" />
          <div class="christmas-overlay">
            <i class="fas fa-bell"></i>
            <i class="fas fa-heart"></i>
            <i class="fas fa-music"></i>
          </div>
        </div>
        <div class="event-content christmas-content">
          <h3>Christmas Day Service</h3>
          <p class="event-date">
            <i class="fas fa-sleigh"></i> Christmas Day • 9:00 AM
          </p>
          <p class="event-venue">
            <i class="fas fa-church"></i> Main Sanctuary
          </p>
          <p class="event-desc">Celebrate the birth of Jesus with us on Christmas morning! Special message from Pastor Ademola, communion, and joyful worship service for the whole family.</p>
          <button class="event-btn christmas-btn" @click="viewChristmasService">
            <i class="fas fa-pray"></i> Join Service
          </button>
        </div>
      </div>

      <!-- Children's Christmas Party -->
      <div class="event-card christmas-event">
        <div class="event-badge christmas-badge">
          <i class="fas fa-gift"></i>
        </div>
        <div class="event-image">
          <img src="../assets/churhc.jpg" alt="Children's Christmas Party" />
          <div class="christmas-overlay">
            <i class="fas fa-candy-cane"></i>
            <i class="fas fa-snowman"></i>
            <i class="fas fa-reindeer"></i>
          </div>
        </div>
        <div class="event-content christmas-content">
          <h3>Children's Christmas Party</h3>
          <p class="event-date">
            <i class="fas fa-sleigh"></i> December 23 • 2:00 PM
          </p>
          <p class="event-venue">
            <i class="fas fa-church"></i> Children's Hall
          </p>
          <p class="event-desc">Special Christmas party for children with games, gifts, Christmas story, and lots of fun activities! All children are welcome to join the celebration.</p>
          <button class="event-btn christmas-btn" @click="viewChildrensParty">
            <i class="fas fa-child"></i> Register Kids
          </button>
        </div>
      </div>
    </div>
  </div>
</section>
      <!-- 🙏 QUICK PRAYER & CONNECT -->
      <section class="prayer-connect-section">
        <div class="container">
          <div class="connect-grid">
            <div class="prayer-card">
              <div class="background-image" :style="{ backgroundImage: 'url(' + prayerBgImage + ')' }"></div>
              <div class="card-overlay"></div>
              <div class="prayer-icon">
                <i class="fas fa-praying-hands"></i>
              </div>
              <div class="prayer-content">
                <h2>Need Prayer?</h2>
                <p>Our prayer warriors are standing by to intercede for you</p>
                <button class="prayer-btn" @click="goToPrayer">
                  <i class="fas fa-star-of-david"></i> Submit Prayer Request
                </button>
              </div>
            </div>
            
            <div class="connect-card">
              <div class="background-image" :style="{ backgroundImage: 'url(' + connectBgImage + ')' }"></div>
              <div class="card-overlay"></div>
              <div class="connect-icon">
                <i class="fas fa-hands-helping"></i>
              </div>
              <div class="connect-content">
                <h2>Get Connected</h2>
                <p>Join our life groups and grow in Christian community</p>
                <button class="connect-btn" @click="goToConnect">
                  <i class="fas fa-users"></i> Find a Group
                </button>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- 📞 CONTACT & VISIT -->
      <section class="contact-section">
        <div class="container">
          <div class="contact-grid">
            <div class="contact-info">
              <h2>Visit Us Today</h2>
              <div class="contact-item">
                <span class="contact-icon"><i class="fas fa-map-marker-alt"></i></span>
                <div>
                  <h4>Main Campus</h4>
                  <p>26 Over to God Street, Ilogbo, Ota, Ogun State, Nigeria</p>
                </div>
              </div>
              <div class="contact-item">
                <span class="contact-icon"><i class="fas fa-phone"></i></span>
                <div>
                  <h4>Contact Info</h4>
                  <p>Phone: (+234) 9052510910 <br>Email: adelerevictoriafog@gmail.com</p>
                </div>
              </div>
              <div class="contact-item">
                <span class="contact-icon"><i class="fas fa-clock"></i></span>
                <div>
                  <h4>Office Hours</h4>
                  <p>Monday - Friday: 9AM - 5PM<br>Saturday: 10AM - 2PM</p>
                </div>
              </div>
            </div>
            
            <div class="map-container">
              <div id="church-map" class="church-map"></div>
              <div class="map-overlay">
                <button class="map-btn" @click="openDirections">
                  <i class="fas fa-directions"></i> Get Directions
                </button>
              </div>
            </div>
          </div>
        </div>
      </section>
    </main>

    <!-- 🦶 FOOTER -->
    <footer class="main-footer">
      <div class="container">
        <div class="footer-content">
          <div class="footer-section">
            <div class="footer-logo">
              <img src="../assets/church-logo.png" alt="Church Logo" class="footer-logo-img" />
              <div class="footer-brand">
                <h3>Fear God Gospel Church</h3>
                <p>Center of fruitfulness</p>
              </div>
            </div>
            <p class="footer-description">A vibrant community of believers committed to spreading the Gospel and making disciples for Christ.</p>
          </div>
          
          <div class="footer-section">
            <h4>Quick Links</h4>
            <div class="footer-links">
              <router-link to="/about"><i class="fas fa-chevron-right"></i> About Us</router-link>
              <router-link to="/sermons"><i class="fas fa-chevron-right"></i> Sermons</router-link>
              <router-link to="/events"><i class="fas fa-chevron-right"></i> Events</router-link>
              <router-link to="/give"><i class="fas fa-chevron-right"></i> Give Online</router-link>
              <router-link to="/contact"><i class="fas fa-chevron-right"></i> Contact</router-link>
            </div>
          </div>
          
          <div class="footer-section">
            <h4>Ministries</h4>
            <div class="footer-links">
              <a href="#"><i class="fas fa-chevron-right"></i> Children's Ministry</a>
              <a href="#"><i class="fas fa-chevron-right"></i> Youth Ministry</a>
              <a href="#"><i class="fas fa-chevron-right"></i> Women's Fellowship</a>
              <a href="#"><i class="fas fa-chevron-right"></i> Men's Ministry</a>
              <a href="#"><i class="fas fa-chevron-right"></i> Prayer Ministry</a>
            </div>
          </div>
          
          <div class="footer-section">
            <h4>Connect With Us</h4>
            <div class="social-links">
              <a href="https://facebook.com/AdemolaAdelere" class="social-link">
                <i class="fab fa-facebook-f"></i> Facebook
              </a>
              <a href="https://instagram.com/AdelereKehinde" class="social-link">
                <i class="fab fa-instagram"></i> Instagram
              </a>
              <a href="https://x.com/AdelereKehinde" class="social-link">
                <i class="fab fa-twitter"></i> Twitter
              </a>
              <a href="https://youtube.com/live" class="social-link">
                <i class="fab fa-youtube"></i> YouTube
              </a>
            </div>
            <div class="newsletter">
              <p>Subscribe to our newsletter</p>
              <div class="newsletter-form">
                <input 
                  type="email" 
                  placeholder="Your email address" 
                  v-model="email"
                  @keyup.enter="subscribeNewsletter"
                />
                <button class="subscribe-btn" @click="subscribeNewsletter" :disabled="subscribing">
                  <i class="fas fa-envelope"></i> {{ subscribing ? 'Subscribing...' : 'Subscribe' }}
                </button>
              </div>
              <div v-if="subscriptionMessage" class="subscription-message" :class="{ success: subscriptionSuccess, error: !subscriptionSuccess }">
                {{ subscriptionMessage }}
              </div>
            </div>  
          </div>
        </div>
        
        <div class="footer-bottom">
          <p>&copy; 2025 Fear God Gospel Church. All rights reserved.</p>
          <div class="footer-bottom-links">
            <a href="#"><i class="fas fa-shield-alt"></i> Privacy Policy</a>
            <a href="#"><i class="fas fa-file-contract"></i> Terms of Service</a>
            <a href="#"><i class="fas fa-sitemap"></i> Sitemap</a>
          </div>
        </div>
      </div>
    </footer>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'

export default {
  name: 'LandingPage',
  setup() {
    const router = useRouter()
    const isScrolled = ref(false)
    const mobileMenuOpen = ref(false)
    const userMenuOpen = ref(false)
    const latestSermon = ref({})
    const featuredEvents = ref([])
    
    // Newsletter variables
    const email = ref('')
    const subscribing = ref(false)
    const subscriptionMessage = ref('')
    const subscriptionSuccess = ref(false)

    // Background images
    const prayerBgImage = ref('../assets/praye-bg.jpg')
    const connectBgImage = ref('../assets/connect-bg.jpg')
    const christmasBg = ref('../assets/bg.jpg')

    // Google Maps
    const map = ref(null)
    const marker = ref(null)

    const handleScroll = () => {
      isScrolled.value = window.scrollY > 20
    }

    const goToLogin = () => {
      router.push('/login')
    }

    const joinService = () => {
      router.push('/events')
    }

    const viewChristmasEvent = () => {
      router.push('/events')
    }

    const viewChristmasService = () => {
      router.push('/login')
    }

    const viewChildrensParty = () => {
      router.push('/events')
    }

    const watchLive = () => {
      window.open('https://youtube.com/live', '_blank')
    }

    const takeTour = () => {
      router.push('/virtual-tour')
    }

    const goToSermons = () => {
      router.push('/sermons')
    }

    const downloadSermon = () => {
      console.log('Download sermon')
    }

    const viewEvent = (eventId) => {
      router.push(`/events/${eventId}`)
    }

    const goToPrayer = () => {
      router.push('/prayer-request')
    }

    const goToConnect = () => {
      router.push('/connect')
    }

    const openDirections = () => {
      // Updated to Ilogbo, Ota, Ogun State
      const churchLocation = "Fear God Gospel Church, Ilogbo, Ota, Ogun State, Nigeria"
      const mapsUrl = `https://www.google.com/maps/dir/?api=1&destination=${encodeURIComponent(churchLocation)}`
      console.log('Opening directions to:', churchLocation)
      console.log('Maps URL:', mapsUrl)
      window.open(mapsUrl, '_blank')
    }

    // Add this function for the fallback button
    const setupFallbackDirections = () => {
      const fallbackBtn = document.querySelector('#church-map [onclick]')
      if (fallbackBtn) {
        fallbackBtn.addEventListener('click', openDirections)
      }
    }

    const viewAnniversary = () => {
      router.push('/about')
    }

    const acceptChrist = () => {
      // Show confirmation message
      alert('Praise God! Welcome to the family of God! We would love to connect with you and help you grow in your new faith.')
      // Optionally redirect to a welcome page or contact form
      router.push('/contact')
    }

    // ADD THESE MISSING FUNCTIONS:
    const sendPrayerRequest = () => {
      router.push('/prayer-request')
    }

    const goToContact = () => {
      router.push('/contact')
    }

    const subscribeNewsletter = async () => {
      if (!email.value) {
        subscriptionMessage.value = 'Please enter your email address'
        subscriptionSuccess.value = false
        setTimeout(() => {
          subscriptionMessage.value = ''
        }, 3000)
        return
      }

      if (!email.value.includes('@')) {
        subscriptionMessage.value = 'Please enter a valid email address'
        subscriptionSuccess.value = false
        setTimeout(() => {
          subscriptionMessage.value = ''
        }, 3000)
        return
      }

      subscribing.value = true
      subscriptionMessage.value = ''

      try {
        const response = await fetch('/api/newsletter/subscribe', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify({ email: email.value })
        })

        if (response.ok) {
          subscriptionMessage.value = 'Thank you for subscribing to our newsletter!'
          subscriptionSuccess.value = true
          email.value = ''
        } else {
          subscriptionMessage.value = 'Subscription failed. Please try again.'
          subscriptionSuccess.value = false
        }
      } catch (error) {
        subscriptionMessage.value = 'Network error. Please try again.'
        subscriptionSuccess.value = false
      } finally {
        subscribing.value = false
        setTimeout(() => {
          subscriptionMessage.value = ''
        }, 5000)
      }
    }

    const formatDate = (dateString) => {
      if (!dateString) return ''
      return new Date(dateString).toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'long',
        day: 'numeric'
      })
    }

    const formatEventDate = (dateString) => {
      if (!dateString) return ''
      const date = new Date(dateString)
      
      // Special formatting for Christmas Eve
      if (date.getMonth() === 11 && date.getDate() === 24) {
        return `Christmas Eve • ${date.toLocaleDateString('en-US', {
          hour: '2-digit',
          minute: '2-digit'
        })}`
      }
      
      return date.toLocaleDateString('en-US', {
        weekday: 'long',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
      })
    }

    const initMap = () => {
      try {
        // Updated coordinates for Ilogbo, Ota, Ogun State
        const churchLocation = { lat: 6.721674930719959, lng:3.1639530302157626 }
        
        // Create map
        const mapElement = document.getElementById('church-map')
        if (!mapElement) {
          console.error('Map element not found')
          return
        }

        map.value = new google.maps.Map(mapElement, {
          zoom: 15,
          center: churchLocation,
          mapTypeControl: true,
          streetViewControl: true,
          fullscreenControl: true,
          zoomControl: true,
          mapTypeId: google.maps.MapTypeId.ROADMAP,
          styles: [
            {
              featureType: 'poi',
              elementType: 'labels',
              stylers: [{ visibility: 'on' }]
            }
          ]
        })

        // Add marker
        marker.value = new google.maps.Marker({
          position: churchLocation,
          map: map.value,
          title: 'Fear God Gospel Church - Ilogbo, Ota',
          animation: google.maps.Animation.DROP,
          icon: {
            url: 'data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iNDAiIGhlaWdodD0iNDAiIHZpZXdCb3g9IjAgMCA0MCA0MCIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj4KPGNpcmNsZSBjeD0iMjAiIGN5PSIyMCIgcj0iMTgiIGZpbGw9IiNGRkQ3MDAiIHN0cm9rZT0iIzJDM0U1MCIgc3Ryb2tlLXdpZHRoPSIyIi8+CjxwYXRoIGQ9Ik0yMCAxMkMyMi4yMDkxIDEyIDI0IDEzLjc5MDkgMjQgMTZDMjQgMTguMjA5MSAyMi4yMDkxIDIwIDIwIDIwQzE3Ljc5MDkgMjAgMTYgMTguMjA5MSAxNiAxNkMxNiAxMy43OTA5IDE3Ljc5MDkgMTIgMjAgMTJaIiBmaWxsPSIjMkMzRTUwIi8+CjxwYXRoIGQ9Ik0yMCAyNkMyNS41MjIgMjYgMzAgMjcuNzkwOSAzMCAzMEMzMCAzMi4yMDkxIDI1LjUyMiAzNCAyMCAzNEMxNC40NzggMzQgMTAgMzIuMjA5MSAxMCAzMEMxMCAyNy43OTA5IDE0LjQ3OCAyNiAyMCAyNloiIGZpbGw9IiMyQzNFNTAiLz4KPC9zdmc+',
            scaledSize: new google.maps.Size(40, 40)
          }
        })

        // Add info window with updated location
        const infoWindow = new google.maps.InfoWindow({
          content: `
            <div style="padding: 10px; max-width: 250px;">
              <h3 style="margin: 0 0 8px 0; color: #2C3E50; font-size: 16px;">Fear God Gospel Church</h3>
              <p style="margin: 4px 0; font-weight: bold; color: #FFD700;">Ilogbo, Ota, Ogun State</p>
              <p style="margin: 4px 0; color: #666;">26 Over to God Street</p>
              <p style="margin: 4px 0; color: #666;">Ilogbo, Ota, Ogun State, Nigeria</p>
              <button onclick="window.open('https://www.google.com/maps/dir/?api=1&destination=${encodeURIComponent("Fear God Gospel Church, Ilogbo, Ota, Ogun State, Nigeria")}', '_blank')" 
                      style="background: #FFD700; color: #2C3E50; border: none; padding: 8px 16px; border-radius: 20px; font-weight: bold; cursor: pointer; margin-top: 8px; font-size: 12px;">
                <i class="fas fa-directions"></i> Get Directions
              </button>
            </div>
          `
        })

        marker.value.addListener('click', () => {
          infoWindow.open(map.value, marker.value)
        })

        // Auto-open info window after a delay
        setTimeout(() => {
          infoWindow.open(map.value, marker.value)
        }, 1000)

        console.log('Map initialized successfully for Ilogbo, Ota')

      } catch (error) {
        console.error('Error initializing map:', error)
      }
    }

    const loadGoogleMaps = () => {
      return new Promise((resolve, reject) => {
        if (window.google && window.google.maps) {
          resolve()
          return
        }

        // Remove any existing Google Maps script
        const existingScript = document.querySelector('script[src*="maps.googleapis.com"]')
        if (existingScript) {
          existingScript.remove()
        }

        const script = document.createElement('script')
        script.src = `https://maps.googleapis.com/maps/api/js?key=AIzaSyCuewNc9hyw1i61L7EXZDSWWAchOaR3O48&loading=async&libraries=places`
        script.async = true
        script.defer = true
        
        script.onload = () => {
          console.log('Google Maps loaded successfully')
          resolve()
        }
        
        script.onerror = () => {
          console.error('Failed to load Google Maps')
          reject(new Error('Failed to load Google Maps'))
        }
        
        document.head.appendChild(script)
      })
    }

    const handleClickOutside = (event) => {
      if (!event.target.closest('.user-menu')) {
        userMenuOpen.value = false
      }
      if (!event.target.closest('.nav-links') && !event.target.closest('.mobile-menu-btn')) {
        mobileMenuOpen.value = false
      }
    }

    onMounted(async () => {
      try {
        // Fetch latest sermon
        const sermonsResponse = await fetch('/api/sermons?limit=1')
        const sermons = await sermonsResponse.json()
        latestSermon.value = sermons[0] || {}

        // Fetch featured events
        const eventsResponse = await fetch('/api/events?featured=true&limit=3')
        featuredEvents.value = await eventsResponse.json()
      } catch (error) {
        console.error('Error fetching data:', error)
        // Set default values if fetch fails
        latestSermon.value = {
          title: "The Power of Faith in Difficult Times",
          sermon_date: "2024-11-15",
          scripture_passage: "Hebrews 11:1-6",
          sermon_summary: "Join Pastor Ademola as he explores the profound power of faith during life's most challenging moments. Discover how to stand firm in God's promises when circumstances seem overwhelming."
        }
        featuredEvents.value = [
          {
            id: 1,
            title: "Annual Church Convention",
            start_date: "2024-12-15T18:00:00",
            venue: "Main Sanctuary",
            description: "Join us for our powerful annual convention with guest speakers, worship nights, and fellowship."
          },
          {
            id: 2,
            title: "Night of Worship",
            start_date: "2024-12-20T19:00:00",
            venue: "Main Sanctuary",
            description: "An evening of powerful worship and prayer with our church family."
          },
          {
            id: 3,
            title: "Youth Revival",
            start_date: "2024-12-22T17:00:00",
            venue: "Youth Hall",
            description: "Special youth service with contemporary worship and relevant messages."
          }
        ]
      }

      // Load Google Maps with better error handling
      try {
        await loadGoogleMaps()
        // Small delay to ensure Google Maps is fully loaded
        setTimeout(() => {
          initMap()
        }, 500)
      } catch (error) {
        console.error('Failed to load Google Maps:', error)
        // Show fallback message with working directions button
        const mapElement = document.getElementById('church-map')
        if (mapElement) {
          mapElement.innerHTML = `
            <div style="display: flex; align-items: center; justify-content: center; height: 100%; flex-direction: column; color: white; text-align: center; padding: 2rem;">
              <i class="fas fa-map-marker-alt" style="font-size: 3rem; margin-bottom: 1rem; color: #FFD700;"></i>
              <h3 style="margin-bottom: 1rem; color: #FFD700;">Fear God Gospel Church</h3>
              <p style="margin-bottom: 0.5rem;">Ilogbo, Ota, Ogun State</p>
              <p style="margin-bottom: 1rem;">26 Over to God Street</p>
              <button id="fallback-directions-btn" style="background: #FFD700; color: #2C3E50; border: none; padding: 1rem 2rem; border-radius: 25px; font-weight: bold; cursor: pointer; display: flex; align-items: center; gap: 0.5rem;">
                <i class="fas fa-directions"></i> Get Directions to Ilogbo
              </button>
            </div>
          `
          
          // Add event listener to the fallback button
          const fallbackBtn = document.getElementById('fallback-directions-btn')
          if (fallbackBtn) {
            fallbackBtn.addEventListener('click', openDirections)
          }
        }
      }

      window.addEventListener('scroll', handleScroll)
      document.addEventListener('click', handleClickOutside)
    })

    return {
      isScrolled,
      mobileMenuOpen,
      userMenuOpen,
      latestSermon,
      featuredEvents,
      email,
      subscribing,
      subscriptionMessage,
      subscriptionSuccess,
      prayerBgImage,
      connectBgImage,
      christmasBg,
      goToLogin,
      joinService,
      viewChristmasEvent,
      viewChristmasService,
      viewChildrensParty,
      watchLive,
      takeTour,
      goToSermons,
      downloadSermon,
      viewEvent,
      goToPrayer,
      goToConnect,
      openDirections,
      viewAnniversary,
      subscribeNewsletter,
      formatDate,
      formatEventDate,
      sendPrayerRequest, // ADD THIS
      goToContact, // ADD THIS
      acceptChrist
    }
  }
}
</script>

<style scoped>
/* Import Font Awesome for icons */
@import url('https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css');

/* Reset and Base Styles */
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  line-height: 1.6;
  color: #333;
}

.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 2rem;
}

/* Main Content - Adjusted for Navbar */
.main-content {
  padding-top: 70px;
}

/* 🌟 HERO SECTION */
.hero-section {
  position: relative;
  min-height: 100vh;
  display: flex;
  align-items: center;
  background: 
    linear-gradient(135deg, rgba(44, 62, 80, 0.9) 0%, rgba(52, 73, 94, 0.8) 100%),
    url('https://images.unsplash.com/photo-1545235617-9465d2a55698?ixlib=rb-4.0.3&auto=format&fit=crop&w=2000&q=80') center/cover;
  overflow: hidden;
}

.hero-background {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
}

.church-bg-overlay {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: radial-gradient(circle at center, transparent 0%, rgba(44, 62, 80, 0.8) 100%);
}

.floating-members {
  position: absolute;
  width: 100%;
  height: 100%;
  background-image: 
    radial-gradient(circle at 10% 20%, rgba(255,255,255,0.1) 1%, transparent 2%),
    radial-gradient(circle at 90% 80%, rgba(255,255,255,0.1) 1%, transparent 2%),
    radial-gradient(circle at 30% 70%, rgba(255,255,255,0.1) 1%, transparent 2%),
    radial-gradient(circle at 70% 30%, rgba(255,255,255,0.1) 1%, transparent 2%);
  background-size: 200px 200px;
  animation: floatMembers 20s infinite linear;
}

.light-rays {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: linear-gradient(45deg, transparent 0%, rgba(255,215,0,0.1) 50%, transparent 100%);
  animation: lightSweep 8s infinite linear;
}

@keyframes floatMembers {
  0% { transform: translateY(0px) rotate(0deg); }
  100% { transform: translateY(-100px) rotate(360deg); }
}

@keyframes lightSweep {
  0% { transform: translateX(-100%) rotate(45deg); }
  100% { transform: translateX(100%) rotate(45deg); }
}

.hero-container {
  position: relative;
  z-index: 10;
  max-width: 1400px;
  margin: 0 auto;
  padding: 2rem;
  width: 100%;
}

.hero-content {
  color: white;
  text-align: center;
}

/* 🏛️ CHURCH BRANDING */
.church-brand {
  margin-bottom: 3rem;
}

.church-logo-main {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 1.5rem;
  margin-bottom: 1rem;
}

.church-logo-large {
  width: 80px;
  height: 80px;
  border-radius: 50%;
  object-fit: cover;
  border: 3px solid #FFD700;
  box-shadow: 0 10px 30px rgba(255,215,0,0.3);
}

.church-name-main {
  font-size: 3.5rem;
  font-weight: 900;
  line-height: 1.1;
  text-shadow: 3px 3px 0px rgba(0,0,0,0.5);
  background: linear-gradient(45deg, #FFD700, #FFF8DC);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

.church-tagline {
  font-size: 1.5rem;
  font-weight: 300;
  color: #BDC3C7;
  font-style: italic;
}

/* 👨‍🏫 PASTOR SECTION */
.pastor-hero {
  display: grid;
  grid-template-columns: 1fr 2fr;
  gap: 3rem;
  align-items: center;
  max-width: 1000px;
  margin: 0 auto 3rem;
  background: rgba(255,255,255,0.1);
  backdrop-filter: blur(10px);
  padding: 2rem;
  border-radius: 20px;
  border: 1px solid rgba(255,255,255,0.2);
}

.pastor-image {
  position: relative;
  text-align: center;
}

.pastor-image img {
  width: 250px;
  height: 250px;
  border-radius: 50%;
  object-fit: cover;
  border: 5px solid #FFD700;
  box-shadow: 0 10px 30px rgba(255,215,0,0.3);
}

.pastor-glow {
  position: absolute;
  top: -10px;
  left: -10px;
  right: -10px;
  bottom: -10px;
  border-radius: 50%;
  background: radial-gradient(circle, #FFD700 0%, transparent 70%);
  animation: glow 3s infinite alternate;
  z-index: -1;
}

@keyframes glow {
  from { opacity: 0.3; transform: scale(0.95); }
  to { opacity: 0.6; transform: scale(1.05); }
}

.pastor-message h2 {
  font-size: 2.5rem;
  color: #FFD700;
  margin-bottom: 1rem;
}

.pastor-quote {
  font-size: 1.3rem;
  font-style: italic;
  color: #FFF8DC;
  line-height: 1.6;
  margin-bottom: 0.5rem;
}

.pastor-reference {
  color: #FFD700;
  font-weight: bold;
  margin-bottom: 1rem;
}

.pastor-signature {
  font-size: 1.2rem;
  font-weight: bold;
  color: #FFD700;
  border-top: 2px solid #FFD700;
  padding-top: 0.5rem;
  display: inline-block;
}

/* ⏰ SERVICE TIMES */
.cta-section {
  max-width: 800px;
  margin: 0 auto;
}

.service-times {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1.5rem;
  margin-bottom: 2rem;
}

.time-card {
  display: flex;
  align-items: center;
  gap: 1rem;
  background: rgba(255,255,255,0.1);
  backdrop-filter: blur(10px);
  padding: 1.5rem;
  border-radius: 15px;
  border: 1px solid rgba(255,255,255,0.2);
  transition: transform 0.3s ease;
}

.time-card:hover {
  transform: translateY(-5px);
  background: rgba(255,255,255,0.15);
}

.time-icon {
  font-size: 2rem;
  color: #FFD700;
  width: 50px;
  height: 50px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.time-details h3 {
  color: #FFD700;
  margin-bottom: 0.5rem;
  font-size: 1.2rem;
}

.time-details p {
  color: #BDC3C7;
  font-weight: 500;
}

/* 🎯 ACTION BUTTONS */
.action-buttons {
  display: flex;
  gap: 1rem;
  justify-content: center;
  flex-wrap: wrap;
}

.cta-btn {
  padding: 1.2rem 2.5rem;
  border: none;
  border-radius: 50px;
  font-size: 1.1rem;
  font-weight: bold;
  cursor: pointer;
  transition: all 0.3s ease;
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
}

.cta-btn.primary {
  background: linear-gradient(45deg, #FFD700, #FBC02D);
  color: #2C3E50;
  box-shadow: 0 10px 25px rgba(255,215,0,0.3);
}

.cta-btn.primary:hover {
  transform: translateY(-3px) scale(1.05);
  box-shadow: 0 15px 35px rgba(255,215,0,0.4);
}

.cta-btn.secondary {
  background: rgba(255,255,255,0.9);
  color: #2C3E50;
}

.cta-btn.secondary:hover {
  background: white;
  transform: translateY(-3px);
}

.cta-btn.outline {
  background: transparent;
  color: white;
  border: 2px solid rgba(255,255,255,0.5);
}

.cta-btn.outline:hover {
  background: white;
  color: #2C3E50;
  transform: translateY(-3px);
}

/* 🚀 LOGIN INVITATION SECTION */
.login-invitation-section {
  padding: 5rem 0;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
}

.login-invitation-content {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 4rem;
  align-items: center;
}

.invitation-text h2 {
  font-size: 3rem;
  margin-bottom: 1rem;
  color: #FFD700;
}

.invitation-subtitle {
  font-size: 1.3rem;
  margin-bottom: 2rem;
  color: #FFF8DC;
}

.invitation-features {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem;
  margin-bottom: 2rem;
}

.feature-item {
  display: flex;
  align-items: center;
  gap: 1rem;
  font-size: 1.1rem;
}

.feature-item i {
  color: #FFD700;
  font-size: 1.2rem;
}

.invitation-cta {
  font-size: 1.2rem;
  font-weight: 600;
  color: #FFD700;
}

.login-card {
  background: rgba(255, 255, 255, 0.95);
  padding: 3rem 2rem;
  border-radius: 20px;
  text-align: center;
  box-shadow: 0 20px 40px rgba(0,0,0,0.2);
  color: #2C3E50;
}

.login-icon {
  font-size: 4rem;
  color: #FFD700;
  margin-bottom: 1rem;
}

.login-card h3 {
  font-size: 1.8rem;
  margin-bottom: 1rem;
  color: #2C3E50;
}

.login-card p {
  margin-bottom: 2rem;
  color: #34495E;
  line-height: 1.6;
}

.login-invitation-btn {
  background: linear-gradient(45deg, #FFD700, #FBC02D);
  color: #2C3E50;
  border: none;
  padding: 1.2rem 2.5rem;
  border-radius: 50px;
  font-size: 1.1rem;
  font-weight: bold;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  gap: 0.8rem;
  margin: 0 auto;
}

.login-invitation-btn:hover {
  transform: translateY(-3px) scale(1.05);
  box-shadow: 0 15px 35px rgba(255,215,0,0.4);
}

.login-note {
  margin-top: 1rem;
  font-size: 0.9rem;
  color: #7F8C8D;
  font-style: italic;
}

/* 🕊️ SALVATION SECTION */
.salvation-section {
  padding: 5rem 0;
  background: 
    linear-gradient(rgba(230, 221, 221, 0.9), rgba(207, 198, 198, 0.9)),
    url('../assets/churhc.jpg') center/cover;
  position: relative;
}

.salvation-content {
  max-width: 1000px;
  margin: 0 auto;
}

.salvation-header {
  text-align: center;
  margin-bottom: 3rem;
}

.salvation-header h2 {
  font-size: 2.8rem;
  color: #2C3E50;
  margin-bottom: 1rem;
  position: relative;
}

.salvation-header h2::after {
  content: '';
  position: absolute;
  bottom: -10px;
  left: 50%;
  transform: translateX(-50%);
  width: 100px;
  height: 4px;
  background: #FFD700;
  border-radius: 2px;
}

.salvation-subtitle {
  font-size: 1.3rem;
  color: #7F8C8D;
  font-style: italic;
}

/* Salvation Steps */
.salvation-steps {
  display: flex;
  flex-direction: column;
  gap: 2rem;
  margin-bottom: 3rem;
}

.step-card {
  display: flex;
  gap: 2rem;
  background: white;
  border-radius: 15px;
  padding: 2rem;
  box-shadow: 0 10px 30px rgba(0,0,0,0.1);
  border-left: 5px solid #FFD700;
  transition: transform 0.3s ease;
}

.step-card:hover {
  transform: translateY(-5px);
}

.step-number {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 60px;
  height: 60px;
  background: #FFD700;
  color: #2C3E50;
  border-radius: 50%;
  font-size: 1.5rem;
  font-weight: bold;
  flex-shrink: 0;
}

.step-content h3 {
  color: #2C3E50;
  margin-bottom: 1rem;
  font-size: 1.4rem;
}

.scripture-ref {
  color: #FFD700;
  font-weight: normal;
  font-size: 1rem;
}

.scripture-text {
  color: #7F8C8D;
  line-height: 1.7;
  font-style: italic;
  border-left: 3px solid #FFD700;
  padding-left: 1rem;
}

.step-description {
  color: #5a6c7d;
  line-height: 1.6;
}

/* Salvation Action Area */
.salvation-action {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2rem;
}

.message-area {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 15px;
  padding: 2rem;
  color: white;
  box-shadow: 0 15px 35px rgba(0,0,0,0.1);
}

.message-header {
  display: flex;
  align-items: center;
  gap: 1rem;
  margin-bottom: 1.5rem;
}

.message-header i {
  font-size: 2rem;
  color: #FFD700;
}

.message-header h4 {
  font-size: 1.5rem;
  margin: 0;
}

.message-content p {
  margin-bottom: 2rem;
  line-height: 1.6;
  color: #FFF8DC;
}

.message-actions {
  display: flex;
  gap: 1rem;
  flex-wrap: wrap;
}

.message-btn {
  padding: 1rem 1.5rem;
  border: none;
  border-radius: 25px;
  font-weight: bold;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 0.9rem;
}

.message-btn.primary {
  background: #FFD700;
  color: #2C3E50;
}

.message-btn.secondary {
  background: transparent;
  color: white;
  border: 2px solid rgba(255,255,255,0.5);
}

.message-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(0,0,0,0.2);
}

/* Salvation Prayer */
.salvation-prayer {
  display: flex;
  align-items: stretch;
}

.prayer-card {
  background: white;
  border-radius: 15px;
  padding: 2rem;
  box-shadow: 0 15px 35px rgba(0,0,0,0.1);
  display: flex;
  flex-direction: column;
  width: 100%;
}

.prayer-card h4 {
  color: #2C3E50;
  margin-bottom: 1.5rem;
  font-size: 1.5rem;
  text-align: center;
  border-bottom: 2px solid #FFD700;
  padding-bottom: 0.5rem;
}

.prayer-text {
  color: #5a6c7d;
  line-height: 1.7;
  font-style: italic;
  margin-bottom: 2rem;
  flex-grow: 1;
  text-align: center;
}

.prayer-action-btn {
  background: linear-gradient(45deg, #FFD700, #FBC02D);
  color: #2C3E50;
  border: none;
  padding: 1.2rem 2rem;
  border-radius: 25px;
  font-weight: bold;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  font-size: 1.1rem;
}

.prayer-action-btn:hover {
  transform: translateY(-3px);
  box-shadow: 0 10px 25px rgba(255,215,0,0.3);
}

/* 🌟 FEATURED SERMON */
.featured-sermon {
  padding: 5rem 0;
  background: white;
}

.section-header {
  text-align: center;
  margin-bottom: 4rem;
}

.section-header h2 {
  font-size: 3rem;
  color: #2C3E50;
  margin-bottom: 1rem;
  position: relative;
}

.section-header h2::after {
  content: '';
  position: absolute;
  bottom: -10px;
  left: 50%;
  transform: translateX(-50%);
  width: 80px;
  height: 4px;
  background: #FFD700;
  border-radius: 2px;
}

.section-header p {
  font-size: 1.2rem;
  color: #7F8C8D;
}

.sermon-highlight {
  display: grid;
  grid-template-columns: 2fr 1fr;
  gap: 3rem;
  background: #F8F9FA;
  border-radius: 20px;
  overflow: hidden;
  box-shadow: 0 20px 50px rgba(0,0,0,0.1);
}

.video-container {
  position: relative;
}

.video-placeholder {
  position: relative;
  height: 400px;
}

.anniversary-banner {
  position: relative;
  height: 400px;
  overflow: hidden;
}

.anniversary-banner img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.banner-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(44, 62, 80, 0.7);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  color: white;
  text-align: center;
}

.anniversary-title {
  font-size: 2.5rem;
  margin-bottom: 1rem;
  color: #FFD700;
}

.anniversary-date {
  font-size: 1.2rem;
  margin-bottom: 2rem;
}

.anniversary-btn {
  background: #FFD700;
  color: #2C3E50;
  border: none;
  padding: 1rem 2rem;
  border-radius: 25px;
  font-weight: bold;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.anniversary-btn:hover {
  background: #FBC02D;
  transform: translateY(-2px);
}

.sermon-details {
  padding: 3rem 2rem;
  position: relative;
}

.sermon-details h3 {
  font-size: 2rem;
  color: #2C3E50;
  margin-bottom: 1.5rem;
  line-height: 1.3;
}

.sermon-meta {
  display: flex;
  flex-direction: column;
  gap: 1rem;
  margin-bottom: 2rem;
}

.meta-item {
  display: flex;
  align-items: center;
  gap: 0.8rem;
  color: #34495E;
  font-weight: 500;
}

.meta-icon {
  color: #FFD700;
  font-size: 1.2rem;
  width: 20px;
}

.sermon-excerpt {
  color: #7F8C8D;
  line-height: 1.7;
  margin-bottom: 2.5rem;
}

.sermon-actions {
  display: flex;
  gap: 1rem;
  flex-wrap: wrap;
}

.watch-btn {
  padding: 1rem 2rem;
  border: none;
  border-radius: 25px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.watch-btn.primary {
  background: linear-gradient(45deg, #FFD700, #FBC02D);
  color: #2C3E50;
}

.watch-btn.secondary {
  background: transparent;
  color: #2C3E50;
  border: 2px solid #2C3E50;
}

.watch-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(0,0,0,0.2);
}

/* 🎪 UPCOMING EVENTS SECTION WITH BACKGROUND */
.upcoming-events {
  padding: 5rem 0;
  background: linear-gradient(rgba(44, 62, 80, 0.9), rgba(44, 62, 80, 0.9)), 
              url('https://images.unsplash.com/photo-1548222606-6c4f581fd09d?ixlib=rb-4.0.3&auto=format&fit=crop&w=2000&q=80') center/cover;
  color: white;
  position: relative;
  background-attachment: fixed;
}

.upcoming-events .container {
  position: relative;
  z-index: 2;
}

.upcoming-events .section-header h2 {
  color: #FFD700;
  font-size: 3.5rem;
  text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.5);
  margin-bottom: 1rem;
}

.upcoming-events .section-header p {
  color: #FFF8DC;
  font-size: 1.4rem;
  text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.5);
}

.events-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
  gap: 2rem;
}

.event-card {
  background: white;
  border-radius: 15px;
  overflow: hidden;
  box-shadow: 0 15px 35px rgba(0,0,0,0.2);
  transition: transform 0.3s ease;
  position: relative;
  color: #2C3E50;
}

.event-card:hover {
  transform: translateY(-10px);
}

.event-badge {
  position: absolute;
  top: 1rem;
  right: 1rem;
  background: #FFD700;
  color: #2C3E50;
  padding: 0.8rem;
  border-radius: 50%;
  font-size: 1.2rem;
  z-index: 2;
  width: 40px;
  height: 40px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.event-image img {
  width: 100%;
  height: 200px;
  object-fit: cover;
}

.event-content {
  padding: 1.5rem;
}

.event-content h3 {
  margin-bottom: 1rem;
  color: #2C3E50;
  font-size: 1.4rem;
}

.event-date, .event-venue {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  margin-bottom: 0.5rem;
  color: #34495E;
}

.event-date i, .event-venue i {
  color: #FFD700;
  width: 16px;
}

.event-desc {
  color: #7F8C8D;
  margin-bottom: 1.5rem;
  line-height: 1.5;
}

.event-btn {
  background: #FFD700;
  color: #2C3E50;
  border: none;
  padding: 0.8rem 1.5rem;
  border-radius: 20px;
  font-weight: bold;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.event-btn:hover {
  background: #FBC02D;
  transform: translateY(-2px);
}

/* 🎄 CHRISTMAS EVENT STYLES */
.christmas-event {
  background: linear-gradient(135deg, rgba(26, 42, 26, 0.9) 0%, rgba(45, 26, 26, 0.9) 100%) !important;
  border: 2px solid #c41e3a !important;
  position: relative;
  overflow: hidden;
  box-shadow: 0 15px 35px rgba(196, 30, 58, 0.3) !important;
  backdrop-filter: blur(10px);
}

.christmas-event::before {
  content: '';
  position: absolute;
  top: -50%;
  left: -50%;
  width: 200%;
  height: 200%;
  background: radial-gradient(circle, transparent 20%, rgba(255, 215, 0, 0.1) 20%, rgba(255, 215, 0, 0.1) 40%, transparent 40%);
  animation: snow 20s linear infinite;
  z-index: 1;
}

.christmas-event .event-image {
  position: relative;
  overflow: hidden;
}

.christmas-event .event-image img {
  filter: brightness(0.9) saturate(1.2);
  transition: transform 0.3s ease;
}

.christmas-event:hover .event-image img {
  transform: scale(1.05);
}

.christmas-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  display: flex;
  justify-content: space-around;
  align-items: flex-start;
  padding: 1rem;
  z-index: 2;
}

.christmas-overlay i {
  color: #FFD700;
  font-size: 1.5rem;
  text-shadow: 0 0 10px rgba(255, 215, 0, 0.5);
  animation: float 3s ease-in-out infinite;
}

.christmas-overlay i:nth-child(1) { animation-delay: 0s; }
.christmas-overlay i:nth-child(2) { animation-delay: 1s; }
.christmas-overlay i:nth-child(3) { animation-delay: 2s; }

.christmas-badge {
  background: linear-gradient(45deg, #c41e3a, #ff6b6b) !important;
  animation: christmas-glow 2s ease-in-out infinite alternate !important;
  border: 2px solid #FFD700 !important;
}

.christmas-content {
  background: linear-gradient(135deg, rgba(255, 255, 255, 0.95) 0%, rgba(255, 248, 225, 0.95) 100%) !important;
  position: relative;
  z-index: 3;
  border-top: 3px solid #c41e3a;
}

.christmas-content h3 {
  background: linear-gradient(45deg, #c41e3a, #228b22);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  font-size: 1.5rem !important;
  margin-bottom: 1rem !important;
}

.christmas-content .event-date,
.christmas-content .event-venue {
  color: #2C3E50 !important;
  font-weight: 600;
}

.christmas-content .event-date i,
.christmas-content .event-venue i {
  color: #c41e3a !important;
}

.christmas-content .event-desc {
  color: #5a6c7d !important;
  line-height: 1.6 !important;
}

.christmas-btn {
  background: linear-gradient(45deg, #c41e3a, #228b22) !important;
  color: white !important;
  box-shadow: 0 5px 15px rgba(196, 30, 58, 0.3) !important;
  border: none !important;
  padding: 1rem 2rem !important;
  border-radius: 25px !important;
  font-weight: bold !important;
  font-size: 1rem !important;
}

.christmas-btn:hover {
  background: linear-gradient(45deg, #a51c2a, #1e7b1e) !important;
  transform: translateY(-3px) scale(1.05) !important;
  box-shadow: 0 8px 25px rgba(196, 30, 58, 0.4) !important;
}

/* 🎄 CHRISTMAS BACKGROUND SECTION */
.christmas-bg-section {
  padding: 5rem 0;
  background: 
    linear-gradient(rgba(152, 176, 201, 0.8), rgba(176, 197, 218, 0.8)),
    url('../assets/bg.jpg') center/cover;
  color: white;
  position: relative;
  background-attachment: fixed;
}

/* Christmas Animations */
@keyframes snow {
  0% { transform: translateY(-100px) rotate(0deg); }
  100% { transform: translateY(100px) rotate(360deg); }
}

@keyframes float {
  0%, 100% { transform: translateY(0px) rotate(0deg); }
  50% { transform: translateY(-10px) rotate(10deg); }
}

@keyframes christmas-glow {
  from { 
    box-shadow: 0 0 5px #c41e3a, 0 0 10px #ff6b6b; 
    transform: scale(1);
  }
  to { 
    box-shadow: 0 0 15px #c41e3a, 0 0 25px #ff6b6b, 0 0 35px #ffd700; 
    transform: scale(1.1);
  }
}

.christmas-event:hover {
  transform: translateY(-10px) scale(1.02) !important;
  box-shadow: 0 20px 40px rgba(196, 30, 58, 0.4) !important;
}

/* 🙏 PRAYER & CONNECT SECTION */
.prayer-connect-section {
  padding: 5rem 0;
  background: linear-gradient(135deg, #F0E68C 0%, #FFD700 100%);
}

.connect-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 2rem;
}

.prayer-card, .connect-card {
  position: relative;
  display: flex;
  align-items: center;
  gap: 2rem;
  padding: 3rem;
  border-radius: 20px;
  box-shadow: 0 20px 40px rgba(0,0,0,0.1);
  transition: transform 0.3s ease;
  overflow: hidden;
  min-height: 300px;
}

.background-image {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-size: cover;
  background-position: center;
  z-index: 1;
}

.card-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(255, 255, 255, 0.9);
  z-index: 2;
}

.prayer-card:hover, .connect-card:hover {
  transform: translateY(-5px);
}

.prayer-icon, .connect-icon {
  font-size: 4rem;
  color: #FFD700;
  z-index: 3;
  position: relative;
}

.prayer-content, .connect-content {
  z-index: 3;
  position: relative;
}

.prayer-content h2, .connect-content h2 {
  color: #2C3E50;
  margin-bottom: 1rem;
  font-size: 2rem;
}

.prayer-content p, .connect-content p {
  color: #34495E;
  margin-bottom: 1.5rem;
  line-height: 1.6;
  font-size: 1.1rem;
}

.prayer-btn, .connect-btn {
  background: linear-gradient(45deg, #FFD700, #FBC02D);
  color: #2C3E50;
  border: none;
  padding: 1rem 2rem;
  border-radius: 25px;
  font-weight: bold;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  gap: 0.5rem;
  z-index: 3;
  position: relative;
}

.prayer-btn:hover, .connect-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 10px 25px rgba(255,215,0,0.3);
}

/* 📞 CONTACT SECTION */
.contact-section {
  padding: 5rem 0;
  background: white;
}

.contact-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 4rem;
  align-items: start;
}

.contact-info h2 {
  color: #2C3E50;
  margin-bottom: 2rem;
  font-size: 2.5rem;
}

.contact-item {
  display: flex;
  gap: 1rem;
  margin-bottom: 2rem;
  align-items: flex-start;
}

.contact-icon {
  font-size: 1.5rem;
  color: #FFD700;
  margin-top: 0.5rem;
  width: 24px;
}

.contact-item h4 {
  color: #2C3E50;
  margin-bottom: 0.5rem;
  font-size: 1.2rem;
}

.contact-item p {
  color: #7F8C8D;
  line-height: 1.6;
}

/* 🗺️ MAP SECTION */
.map-container {
  position: relative;
  border-radius: 15px;
  overflow: hidden;
  box-shadow: 0 20px 40px rgba(0,0,0,0.1);
  height: 500px;
  width: 700px;
}

.church-map {
  width: 100%;
  height: 100%;
  background: linear-gradient(135deg, #8b9fb4ff 0%, #9cacbdff 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-size: 1.1rem;
}

.church-map.loading::before {
  content: "Loading Fear God Gospel Church Map...";
  text-align: center;
  padding: 2rem;
}

.church-map.error::before {
  content: "Map unavailable - Click Get Directions below";
  text-align: center;
  padding: 2rem;
}

.map-btn {
  background: #FFD700;
  color: #2C3E50;
  border: none;
  padding: 1rem 2rem;
  border-radius: 25px;
  font-weight: bold;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  gap: 0.5rem;
  margin: 0 auto;
}

.map-btn:hover {
  background: #FBC02D;
  transform: translateY(-2px);
}

/* Ensure Google Maps controls are visible */
.gm-style-mtc button,
.gmnoprint .gm-style-mtc div {
  background: white !important;
  color: #2C3E50 !important;
}

/* 🦶 FOOTER */
.main-footer {
  background: linear-gradient(135deg, #2C3E50 0%, #34495E 100%);
  color: white;
  padding: 4rem 0 2rem;
}

.footer-content {
  display: grid;
  grid-template-columns: 2fr 1fr 1fr 1.5fr;
  gap: 3rem;
  margin-bottom: 3rem;
}

.footer-section h4 {
  color: #FFD700;
  margin-bottom: 1.5rem;
  font-size: 1.2rem;
}

.footer-logo {
  display: flex;
  align-items: center;
  gap: 1rem;
  margin-bottom: 1rem;
}

.footer-logo-img {
  width: 50px;
  height: 50px;
  border-radius: 50%;
  object-fit: cover;
  border: 2px solid #FFD700;
}

.footer-brand h3 {
  color: #FFD700;
  margin-bottom: 0.5rem;
  font-size: 1.3rem;
}

.footer-description {
  color: #BDC3C7;
  line-height: 1.6;
}

.footer-links {
  display: flex;
  flex-direction: column;
  gap: 0.8rem;
}

.footer-links a {
  color: #BDC3C7;
  text-decoration: none;
  transition: color 0.3s ease;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.footer-links a:hover {
  color: #FFD700;
}

.footer-links i {
  font-size: 0.8rem;
  color: #FFD700;
}

.social-links {
  display: flex;
  flex-direction: column;
  gap: 0.8rem;
  margin-bottom: 2rem;
}

.social-link {
  color: #BDC3C7;
  text-decoration: none;
  transition: color 0.3s ease;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.social-link:hover {
  color: #FFD700;
}

.newsletter p {
  color: #BDC3C7;
  margin-bottom: 1rem;
}

.newsletter-form {
  display: flex;
  gap: 0.5rem;
}

.newsletter-form input {
  flex: 1;
  padding: 0.8rem;
  border: 1px solid #BDC3C7;
  border-radius: 5px;
  background: rgba(255,255,255,0.1);
  color: white;
}

.newsletter-form input::placeholder {
  color: #BDC3C7;
}

.subscribe-btn {
  background: #FFD700;
  color: #2C3E50;
  border: none;
  padding: 0.8rem 1.5rem;
  border-radius: 5px;
  font-weight: bold;
  cursor: pointer;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.subscribe-btn:hover {
  background: #FBC02D;
}

.subscribe-btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.subscription-message {
  margin-top: 1rem;
  padding: 0.5rem;
  border-radius: 5px;
  text-align: center;
  font-size: 0.9rem;
}

.subscription-message.success {
  background: rgba(46, 204, 113, 0.2);
  color: #2ecc71;
  border: 1px solid #2ecc71;
}

.subscription-message.error {
  background: rgba(231, 76, 60, 0.2);
  color: #e74c3c;
  border: 1px solid #e74c3c;
}

.footer-bottom {
  border-top: 1px solid rgba(255,255,255,0.1);
  padding-top: 2rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  color: #BDC3C7;
  font-size: 0.9rem;
}

.footer-bottom-links {
  display: flex;
  gap: 2rem;
}

.footer-bottom-links a {
  color: #BDC3C7;
  text-decoration: none;
  transition: color 0.3s ease;
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 0.9rem;
}

.footer-bottom-links a:hover {
  color: #FFD700;
}

.footer-bottom-links i {
  font-size: 0.8rem;
}

/* 📱 RESPONSIVE DESIGN */
@media (max-width: 1024px) {
  .pastor-hero {
    grid-template-columns: 1fr;
    text-align: center;
  }
  
  .login-invitation-content {
    grid-template-columns: 1fr;
    gap: 2rem;
  }
  
  .footer-content {
    grid-template-columns: 1fr 1fr;
    gap: 2rem;
  }
}

@media (max-width: 768px) {
  .main-content {
    padding-top: 65px;
  }

  .church-name-main {
    font-size: 2.5rem;
  }
  
  .pastor-image img {
    width: 200px;
    height: 200px;
  }
  
  .sermon-highlight {
    grid-template-columns: 1fr;
  }
  
  .action-buttons {
    flex-direction: column;
    align-items: center;
  }
  
  .cta-btn {
    width: 100%;
    max-width: 300px;
    justify-content: center;
  }
  
  .connect-grid {
    grid-template-columns: 1fr;
  }
  
  .contact-grid {
    grid-template-columns: 1fr;
  }
  
  .map-container {
    width: 100%;
    height: 400px;
  }
  
  .footer-content {
    grid-template-columns: 1fr;
    gap: 2rem;
  }
  
  .footer-bottom {
    flex-direction: column;
    gap: 1rem;
    text-align: center;
  }

  .service-times {
    grid-template-columns: 1fr;
  }

  .events-grid {
    grid-template-columns: 1fr;
  }

  .invitation-text h2 {
    font-size: 2rem;
  }

  .invitation-features {
    grid-template-columns: 1fr;
  }

  .prayer-card, .connect-card {
    flex-direction: column;
    text-align: center;
    gap: 1.5rem;
  }

  /* Salvation Section Responsive */
  .salvation-action {
    grid-template-columns: 1fr;
  }
  
  .step-card {
    flex-direction: column;
    gap: 1rem;
    text-align: center;
  }
  
  .step-number {
    align-self: center;
  }
  
  .message-actions {
    flex-direction: column;
  }
  
  .message-btn {
    justify-content: center;
  }
}

@media (max-width: 480px) {
  .main-content {
    padding-top: 60px;
  }

  .church-name-main {
    font-size: 2rem;
  }

  .sermon-actions {
    flex-direction: column;
  }

  .newsletter-form {
    flex-direction: column;
  }

  .container {
    padding: 0 1rem;
  }

  .hero-container {
    padding: 1rem;
  }

  .pastor-hero {
    padding: 1.5rem;
  }

  .login-card {
    padding: 2rem 1rem;
  }

  /* Salvation Section Mobile */
  .salvation-header h2 {
    font-size: 2rem;
  }
  
  .step-card {
    padding: 1.5rem;
  }
  
  .step-content h3 {
    font-size: 1.2rem;
  }
}
</style>