<template>
  <div class="login-page">
    <div class="login-container">
      <div class="login-hero">
        <div class="church-brand">
          <img src="../assets/church-logo.png" class="logo">
          <h1>The Fear of God<br>Gospel Church</h1>
          <p>Ilogbo Ota, Ogun State</p>
        </div>
        
        <div class="pastor-welcome">
          <div class="pastor-avatar">
            <img src="../assets/pastor-ademola.jpg" alt="Pastor Ademola Adelere">
          </div>
          <p>"Welcome to God's presence"</p>
          <span>- Pastor Ademola Adelere</span>
        </div>
      </div>

      <div class="login-form">
        <div class="form-header">
          <h2>Welcome Back</h2>
          <p>Sign in to your account</p>
        </div>

        <form @submit.prevent="handleLogin">
          <div class="form-group">
            <label>Email Address</label>
            <input type="email" v-model="loginData.email" required placeholder="Enter your email">
          </div>

          <div class="form-group">
            <label>Password</label>
            <input type="password" v-model="loginData.password" required placeholder="Enter your password">
          </div>

          <div class="form-group">
            <label>Login As</label>
            <select v-model="loginData.role" class="role-select">
              <option value="member">Church Member</option>
              <option value="admin">Administrator</option>
            </select>
          </div>

          <button type="submit" class="login-btn" :disabled="loading">
            {{ loading ? 'Signing In...' : 'Sign In' }}
          </button>

          <div class="signup-link">
            <p>Don't have an account? <a @click="goToSignup">Sign Up</a></p>
          </div>

          <div v-if="error" class="error-message">
            {{ error }}
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script>
import { ref } from 'vue'
import { useRouter } from 'vue-router'

export default {
  name: 'LoginPage',
  setup() {
    const router = useRouter()
    const loading = ref(false)
    const error = ref('')

    const loginData = ref({
      email: '',
      password: '',
      role: 'member'
    })

    const handleLogin = async () => {
      loading.value = true
      error.value = ''

      try {
        const response = await fetch('http://127.0.0.1:8000/api/auth/login', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/x-www-form-urlencoded',
          },
          body: new URLSearchParams({
            username: loginData.value.email,
            password: loginData.value.password
          })
        })

        if (!response.ok) {
          throw new Error('Invalid credentials')
        }

        const data = await response.json()
        
        // Store token and user data
        localStorage.setItem('token', data.access_token)
        localStorage.setItem('user', JSON.stringify(data.user))

        // Redirect based on role
        if (data.user.role === 'admin') {
          router.push('/admin/dashboard')
        } else {
          router.push('/dashboard')
        }

      } catch (err) {
        error.value = err.message
      } finally {
        loading.value = false
      }
    }

    const goToSignup = () => {
      router.push('/signup')
    }

    return {
      loginData,
      loading,
      error,
      handleLogin,
      goToSignup
    }
  }
}
</script>

<style scoped>
.login-page {
  min-height: 100vh;
  background: linear-gradient(135deg, #FFD700 0%, #FFF8DC 50%, #F0E68C 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 2rem;
}

.login-container {
  display: grid;
  grid-template-columns: 1fr 1fr;
  max-width: 1000px;
  width: 100%;
  background: white;
  border-radius: 20px;
  overflow: hidden;
  box-shadow: 0 25px 50px rgba(0,0,0,0.1);
}

.login-hero {
  background: linear-gradient(135deg, #2C3E50 0%, #34495E 100%);
  color: white;
  padding: 3rem;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  text-align: center;
}

.church-brand .logo {
  font-size: 4rem;
  margin-bottom: 1rem;
  animation: pulse 2s infinite;
  width:100px;
  height:100px;
  border-radius:50px;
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
}

.pastor-welcome {
  margin-top: 2rem;
}

.pastor-avatar img {
  width: 100px;
  height: 100px;
  border-radius: 50%;
  border: 3px solid #FFD700;
  margin-bottom: 1rem;
}

.pastor-welcome p {
  font-style: italic;
  margin-bottom: 0.5rem;
  color: #FFF8DC;
}

.pastor-welcome span {
  color: #FFD700;
  font-weight: bold;
}

.login-form {
  padding: 3rem;
  display: flex;
  flex-direction: column;
  justify-content: center;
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

.role-select {
  background: white;
  cursor: pointer;
}

.login-btn {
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

.login-btn:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 10px 25px rgba(255,215,0,0.3);
}

.login-btn:disabled {
  opacity: 0.7;
  cursor: not-allowed;
}

.signup-link {
  text-align: center;
}

.signup-link p {
  color: #7F8C8D;
}

.signup-link a {
  color: #FFD700;
  text-decoration: none;
  font-weight: bold;
  cursor: pointer;
}

.signup-link a:hover {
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

@keyframes pulse {
  0% { transform: scale(1); }
  50% { transform: scale(1.1); }
  100% { transform: scale(1); }
}

@media (max-width: 768px) {
  .login-container {
    grid-template-columns: 1fr;
  }
  
  .login-hero {
    padding: 2rem;
  }
  
  .church-brand h1 {
    font-size: 2rem;
  }
}
</style>