<template>
  <div class="signup-page">
    <div class="signup-container">
      <div class="signup-hero">
        <div class="church-brand">
          <img src="../assets/church-logo.png" class="logo">
          <h1>Join Our Family</h1>
          <p>Become part of The Fear of God Gospel Church</p>
        </div>
        
        <div class="benefits">
          <div class="benefit-item">
            <span class="benefit-icon">🙏</span>
            <span>Spiritual Growth</span>
          </div>
          <div class="benefit-item">
            <span class="benefit-icon">👥</span>
            <span>Community Support</span>
          </div>
          <div class="benefit-item">
            <span class="benefit-icon">📚</span>
            <span>Biblical Teaching</span>
          </div>
        </div>
      </div>

      <div class="signup-form">
        <div class="form-header">
          <h2>Create Account</h2>
          <p>Join our church family today</p>
        </div>

        <form @submit.prevent="handleSignup">
          <div class="form-row">
            <div class="form-group">
              <label>Full Name *</label>
              <input type="text" v-model="signupData.full_name" required placeholder="Enter your full name">
            </div>
            
            <div class="form-group">
              <label>Phone Number *</label>
              <input type="tel" v-model="signupData.phone" required placeholder="080xxxxxxxx">
            </div>
          </div>

          <div class="form-group">
            <label>Email Address *</label>
            <input type="email" v-model="signupData.email" required placeholder="Enter your email">
          </div>

          <div class="form-row">
            <div class="form-group">
              <label>Password *</label>
              <input type="password" v-model="signupData.password" required placeholder="Create password">
            </div>
            
            <div class="form-group">
              <label>Confirm Password *</label>
              <input type="password" v-model="confirmPassword" required placeholder="Confirm password">
            </div>
          </div>

          <div class="form-group">
            <label>Church Department</label>
            <select v-model="signupData.department" class="department-select">
              <option value="">Select Department</option>
              <option value="Youth">Youth Ministry</option>
              <option value="Women">Women Ministry</option>
              <option value="Men">Men Ministry</option>
              <option value="Choir">Choir</option>
              <option value="Children">Children Ministry</option>
              <option value="Ushering">Ushering</option>
              <option value="Media">Media Team</option>
              <option value="Prayer">Prayer Warriors</option>
              <option value="Evangelism">Evangelism</option>
              <option value="None">Not yet assigned</option>
            </select>
          </div>

          <div class="form-group">
            <label class="checkbox-label">
              <input type="checkbox" v-model="agreeTerms" required>
              <span>I agree to the <a href="#">Terms & Conditions</a> and <a href="#">Privacy Policy</a></span>
            </label>
          </div>

          <button type="submit" class="signup-btn" :disabled="loading || !agreeTerms">
            {{ loading ? 'Creating Account...' : 'Create Account' }}
          </button>

          <div class="login-link">
            <p>Already have an account? <a @click="goToLogin">Sign In</a></p>
          </div>

          <div v-if="error" class="error-message">
            {{ error }}
          </div>

          <div v-if="success" class="success-message">
            ✅ Account created successfully! Redirecting to login...
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, watch } from 'vue'
import { useRouter } from 'vue-router'

export default {
  name: 'SignupPage',
  setup() {
    const router = useRouter()
    const loading = ref(false)
    const error = ref('')
    const success = ref(false)
    const agreeTerms = ref(false)
    const confirmPassword = ref('')

    const signupData = ref({
      full_name: '',
      email: '',
      phone: '',
      password: '',
      department: '',
      role: 'member'
    })

    // Watch for password match
    watch([() => signupData.value.password, confirmPassword], () => {
      if (signupData.value.password && confirmPassword.value && 
          signupData.value.password !== confirmPassword.value) {
        error.value = 'Passwords do not match'
      } else {
        error.value = ''
      }
    })

    const handleSignup = async () => {
  loading.value = true
  error.value = ''

  // Validate passwords match
  if (signupData.value.password !== confirmPassword.value) {
    error.value = 'Passwords do not match'
    loading.value = false
    return
  }

  // Validate password length for bcrypt
  if (signupData.value.password.length > 72) {
    error.value = 'Password must be less than 72 characters'
    loading.value = false
    return
  }

  try {
    // ✅ FIXED: Added http:// protocol
    const response = await fetch('http://127.0.0.1:8000/api/auth/signup', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(signupData.value)
    })

    const data = await response.json() // Always parse JSON first

    if (!response.ok) {
      throw new Error(data.detail || 'Signup failed')
    }

    success.value = true
    
    // Redirect to login after success
    setTimeout(() => {
      router.push('/login')
    }, 2000)

  } catch (err) {
    error.value = err.message || 'Network error. Please try again.'
  } finally {
    loading.value = false
  }
}

    const goToLogin = () => {
      router.push('/login')
    }

    return {
      signupData,
      confirmPassword,
      loading,
      error,
      success,
      agreeTerms,
      handleSignup,
      goToLogin
    }
  }
}
</script>

<style scoped>
.signup-page {
  min-height: 100vh;
  background: linear-gradient(135deg, #FFD700 0%, #FFF8DC 50%, #F0E68C 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 2rem;
}

.signup-container {
  display: grid;
  grid-template-columns: 1fr 1.2fr;
  max-width: 1100px;
  width: 100%;
  background: white;
  border-radius: 20px;
  overflow: hidden;
  box-shadow: 0 25px 50px rgba(0,0,0,0.1);
}

.signup-hero {
  background: linear-gradient(135deg, #2C3E50 0%, #34495E 100%);
  color: white;
  padding: 3rem;
  display: flex;
  flex-direction: column;
  justify-content: center;
}

.church-brand .logo {
  height:110px;
  width:110px;
  border-radius:55px;
  margin-bottom: 1.2rem;
  animation: pulse 2s infinite;
  margin-left:70px;
}

.church-brand h1 {
  font-size: 2.5rem;
  line-height: 1.2;
  margin-bottom: 0.5rem;
  color: #FFD700;
}

.church-brand p {
  color: #BDC3C7;
  font-size: 1.1rem;
  margin-bottom: 2rem;
}

.benefits {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.benefit-item {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 1rem;
  background: rgba(255,255,255,0.1);
  border-radius: 10px;
  transition: transform 0.3s ease;
}

.benefit-item:hover {
  transform: translateX(10px);
}

.benefit-icon {
  font-size: 1.5rem;
}

.signup-form {
  padding: 3rem;
  display: flex;
  flex-direction: column;
  justify-content: center;
  max-height: 100vh;
  overflow-y: auto;
}

.form-header {
  text-align: center;
  margin-bottom: 2rem;
}

.form-header h2 {
  color: #2C3E50;
  font-size: 2rem;
  margin-bottom: 0.5rem;
}

.form-header p {
  color: #7F8C8D;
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
.form-group select {
  width: 100%;
  padding: 12px 16px;
  border: 2px solid #E8E8E8;
  border-radius: 10px;
  font-size: 1rem;
  transition: all 0.3s ease;
}

.form-group input:focus,
.form-group select:focus {
  outline: none;
  border-color: #FFD700;
  box-shadow: 0 0 0 3px rgba(255,215,0,0.1);
}

.department-select {
  background: white;
  cursor: pointer;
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

.checkbox-label a {
  color: #FFD700;
  text-decoration: none;
}

.checkbox-label a:hover {
  text-decoration: underline;
}

.signup-btn {
  width: 100%;
  padding: 14px;
  background: linear-gradient(45deg, #FFD700, #FBC02D);
  color: #2C3E50;
  border: none;
  border-radius: 10px;
  font-size: 1.1rem;
  font-weight: bold;
  cursor: pointer;
  transition: all 0.3s ease;
  margin-bottom: 1.5rem;
}

.signup-btn:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 10px 25px rgba(255,215,0,0.3);
}

.signup-btn:disabled {
  opacity: 0.7;
  cursor: not-allowed;
}

.login-link {
  text-align: center;
}

.login-link p {
  color: #7F8C8D;
}

.login-link a {
  color: #FFD700;
  text-decoration: none;
  font-weight: bold;
  cursor: pointer;
}

.login-link a:hover {
  text-decoration: underline;
}

.error-message {
  background: #FFEAA7;
  color: #E74C3C;
  padding: 12px;
  border-radius: 8px;
  margin-top: 1rem;
  text-align: center;
  font-weight: 500;
}

.success-message {
  background: #D4EDDA;
  color: #155724;
  padding: 12px;
  border-radius: 8px;
  margin-top: 1rem;
  text-align: center;
  font-weight: 500;
}

@keyframes pulse {
  0% { transform: scale(1); }
  50% { transform: scale(1.1); }
  100% { transform: scale(1); }
}

@media (max-width: 768px) {
  .signup-container {
    grid-template-columns: 1fr;
  }
  
  .form-row {
    grid-template-columns: 1fr;
  }
  
  .signup-hero {
    padding: 2rem;
  }
  
  .church-brand h1 {
    font-size: 2rem;
  }
}
</style>