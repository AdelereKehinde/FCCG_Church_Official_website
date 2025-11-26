<template>
  <nav class="navbar" :class="{ scrolled: isScrolled }">
    <!-- Church Background Overlay -->
    <div class="nav-background"></div>
    
    <div class="nav-container">
      <!-- Logo Section -->
      <div class="nav-brand">
        <router-link to="/" class="brand-link">
          <div class="logo-container">
            <img src="../assets/church-logo.png" alt="Church Logo" class="church-logo" />
          </div>
          <div class="brand-text">
            <span class="church-name">The Fear of God</span>
            <span class="church-subtitle">Gospel Church</span>
          </div>
        </router-link>
      </div>

      <!-- Mobile Menu Button -->
      <button class="mobile-menu-btn" @click="toggleMobileMenu" :class="{ active: mobileMenuOpen }">
        <span></span>
        <span></span>
        <span></span>
      </button>

      <!-- Navigation Links -->
      <div class="nav-links" :class="{ active: mobileMenuOpen }">
        <router-link to="/" class="nav-link" @click="closeMobileMenu">
          <span class="nav-icon">🏠</span>
          Home
        </router-link>
        <router-link to="/sermons" class="nav-link" @click="closeMobileMenu">
          <span class="nav-icon">📖</span>
          Sermons
        </router-link>
        <router-link to="/ministries" class="nav-link" @click="closeMobileMenu">
          <span class="nav-icon">🎭</span>
          Ministries
        </router-link>
        <router-link to="/events" class="nav-link" @click="closeMobileMenu">
          <span class="nav-icon">📅</span>
          Events
        </router-link>
        <router-link to="/gallery" class="nav-link" @click="closeMobileMenu">
          <span class="nav-icon">🖼️</span>
          Gallery
        </router-link>
        <router-link to="/contact" class="nav-link" @click="closeMobileMenu">
          <span class="nav-icon">📞</span>
          Contact
        </router-link>
        
        <!-- Give Button -->
        <router-link to="/give" class="nav-link give-btn" @click="closeMobileMenu">
          <span class="nav-icon">💛</span>
          Give
        </router-link>

        <!-- User Menu -->
        <div class="user-menu" v-if="isLoggedIn">
          <button class="user-btn" @click="toggleUserMenu" router-link to="/dashboard">
            <div class="user-avatar">
              {{ userInitials }}
            </div>
            <span class="user-name">{{ user.full_name }}</span>
            <span class="dropdown-arrow">▼</span>
          </button>
          
          <div class="user-dropdown" v-if="userMenuOpen">
            <router-link to="/dashboard" class="dropdown-item" @click="closeMenus">
              <span class="dropdown-icon">📊</span>
              Dashboard
            </router-link>
            <router-link to="/transactions" class="dropdown-item" @click="closeMenus">
              <span class="dropdown-icon">💳</span>
              Giving History
            </router-link>
            <router-link to="/prayer-request" class="dropdown-item" @click="closeMenus">
              <span class="dropdown-icon">🙏</span>
              Prayer Requests
            </router-link>
            <div class="dropdown-divider"></div>
            <button @click="handleLogout" class="dropdown-item logout">
              <span class="dropdown-icon">🚪</span>
              Logout
            </button>
          </div>
        </div>

        <!-- Auth Buttons -->
        <div class="auth-buttons" v-else>
          <router-link to="/login" class="auth-btn login" @click="closeMobileMenu">
            <span class="btn-icon">🔑</span>
            Sign In
          </router-link>
          <router-link to="/about" class="auth-btn signup" @click="closeMobileMenu">
            <span class="btn-icon">👥</span>
            About us
          </router-link>
        </div>
      </div>
    </div>
  </nav>
</template>

<script>
import { ref, onMounted, onUnmounted, computed } from 'vue'
import { useRouter } from 'vue-router'

export default {
  name: 'Navigation',
  setup() {
    const router = useRouter()
    const isScrolled = ref(false)
    const mobileMenuOpen = ref(false)
    const userMenuOpen = ref(false)

    const user = computed(() => {
      const userData = JSON.parse(localStorage.getItem('user') || '{}')
      return userData
    })

    const isLoggedIn = computed(() => {
      return !!localStorage.getItem('token')
    })

    const userInitials = computed(() => {
      if (!user.value.full_name) return 'U'
      return user.value.full_name
        .split(' ')
        .map(name => name[0])
        .join('')
        .toUpperCase()
        .slice(0, 2)
    })

    const handleScroll = () => {
      isScrolled.value = window.scrollY > 20
    }

    const toggleMobileMenu = () => {
      mobileMenuOpen.value = !mobileMenuOpen.value
      userMenuOpen.value = false
    }

    const toggleUserMenu = () => {
      userMenuOpen.value = !userMenuOpen.value
    }

    const closeMobileMenu = () => {
      mobileMenuOpen.value = false
    }

    const closeMenus = () => {
      mobileMenuOpen.value = false
      userMenuOpen.value = false
    }

    const handleLogout = () => {
      localStorage.removeItem('token')
      localStorage.removeItem('user')
      closeMenus()
      router.push('/')
      setTimeout(() => window.location.reload(), 100)
    }

    const handleClickOutside = (event) => {
      if (!event.target.closest('.user-menu')) {
        userMenuOpen.value = false
      }
      if (!event.target.closest('.nav-links') && !event.target.closest('.mobile-menu-btn')) {
        mobileMenuOpen.value = false
      }
    }

    onMounted(() => {
      window.addEventListener('scroll', handleScroll)
      document.addEventListener('click', handleClickOutside)
    })

    onUnmounted(() => {
      window.removeEventListener('scroll', handleScroll)
      document.removeEventListener('click', handleClickOutside)
    })

    return {
      isScrolled,
      mobileMenuOpen,
      userMenuOpen,
      user,
      isLoggedIn,
      userInitials,
      toggleMobileMenu,
      toggleUserMenu,
      closeMobileMenu,
      closeMenus,
      handleLogout
    }
  }
}
</script>

<style scoped>
.navbar {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  height: 70px;
  background: rgba(44, 62, 80, 0.95);
  backdrop-filter: blur(20px);
  border-bottom: 2px solid rgba(255, 215, 0, 0.3);
  z-index: 1000;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  overflow: hidden;
}

.navbar.scrolled {
  background: rgba(44, 62, 80, 0.98);
  box-shadow: 0 4px 30px rgba(0, 0, 0, 0.2);
  height: 70px;
}

/* Church Background */
.nav-background {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: 
    linear-gradient(135deg, rgba(44, 62, 80, 0.9) 0%, rgba(52, 73, 94, 0.8) 100%),
    url('https://images.unsplash.com/photo-1545235617-9465d2a55698?ixlib=rb-4.0.3&auto=format&fit=crop&w=2000&q=80') center/cover;
  z-index: -1;
}

.nav-background::after {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: 
    radial-gradient(circle at 20% 80%, rgba(255,255,255,0.1) 0%, transparent 50%),
    radial-gradient(circle at 80% 20%, rgba(255,255,255,0.1) 0%, transparent 50%);
  animation: floatBackground 20s infinite linear;
}

@keyframes floatBackground {
  0% { transform: scale(1) rotate(0deg); }
  50% { transform: scale(1.1) rotate(180deg); }
  100% { transform: scale(1) rotate(360deg); }
}

.nav-container {
  max-width: 1400px;
  margin: 0 auto;
  padding: 0 2rem;
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 100%;
}

/* Brand Section - More Compact */
.nav-brand {
  display: flex;
  align-items: center;
}

.brand-link {
  display: flex;
  align-items: center;
  text-decoration: none;
  gap: 0.5rem;
  transition: transform 0.3s ease;
}

.brand-link:hover {
  transform: translateY(-1px);
}

.logo-container {
  width: 60px;
  height: 60px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(255, 215, 0, 0.2);
  border-radius: 50%;
  border: 2px solid #FFD700;
  padding: 2px;
}

.church-logo {
  width: 55px;
  height: 55px;
  border-radius: 50%;
  object-fit: cover;
}

.brand-text {
  display: flex;
  flex-direction: column;
  line-height: 1.2;
}

.church-name {
  font-size: 1.7rem;
  font-weight: 900;
  color: white;
  letter-spacing: -0.3px;
}

.church-subtitle {
  font-size: 0.96em;
  color: #FFD700;
  font-weight: 600;
  letter-spacing: 0.5px;
}

/* Mobile Menu Button */
.mobile-menu-btn {
  display: none;
  flex-direction: column;
  background: none;
  border: none;
  cursor: pointer;
  padding: 0.5rem;
  gap: 3px;
  z-index: 1002;
}

.mobile-menu-btn span {
  width: 20px;
  height: 2px;
  background: white;
  transition: all 0.3s ease;
  border-radius: 1px;
}

.mobile-menu-btn.active span:nth-child(1) {
  transform: rotate(45deg) translate(5px, 5px);
  background: #FFD700;
}

.mobile-menu-btn.active span:nth-child(2) {
  opacity: 0;
}

.mobile-menu-btn.active span:nth-child(3) {
  transform: rotate(-45deg) translate(5px, -5px);
  background: #FFD700;
}

/* Navigation Links - More Compact */
.nav-links {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.nav-link {
  color: white;
  text-decoration: none;
  font-weight: 600;
  padding: 0.4rem 0.8rem;
  border-radius: 6px;
  transition: all 0.3s ease;
  position: relative;
  display: flex;
  align-items: center;
  gap: 0.3rem;
  font-size: 0.9rem;
  white-space: nowrap;
}

.nav-link:hover {
  color: #FFD700;
  background: rgba(255, 215, 0, 0.1);
  transform: translateY(-1px);
}

.nav-link.router-link-active {
  color: #FFD700;
  background: rgba(255, 215, 0, 0.15);
}

.nav-link.router-link-active::after {
  content: '';
  position: absolute;
  bottom: -2px;
  left: 0.8rem;
  right: 0.8rem;
  height: 2px;
  background: #FFD700;
  border-radius: 1px;
}

.nav-icon {
  font-size: 0.9rem;
}

/* Give Button */
.give-btn {
  background: linear-gradient(45deg, #FFD700, #FBC02D);
  color: #2C3E50 !important;
  font-weight: 700;
  padding: 0.5rem 1rem;
  border-radius: 20px;
  transition: all 0.3s ease;
  margin-left: 0.5rem;
}

.give-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(255, 215, 0, 0.4);
  background: linear-gradient(45deg, #FBC02D, #FFD700);
}

/* User Menu - More Compact */
.user-menu {
  position: relative;
  margin-left: 0.5rem;
}

.user-btn {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  background: rgba(255, 215, 0, 0.15);
  border: none;
  padding: 0.4rem 0.8rem;
  border-radius: 20px;
  cursor: pointer;
  transition: all 0.3s ease;
  border: 1px solid rgba(255, 215, 0, 0.3);
}

.user-btn:hover {
  background: rgba(255, 215, 0, 0.25);
  transform: translateY(-1px);
}

.user-avatar {
  width: 28px;
  height: 28px;
  border-radius: 50%;
  background: #FFD700;
  color: #2C3E50;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 700;
  font-size: 0.7rem;
}

.user-name {
  color: white;
  font-weight: 600;
  font-size: 0.8rem;
}

.dropdown-arrow {
  color: #FFD700;
  font-size: 0.6rem;
  transition: transform 0.3s ease;
}

.user-menu:hover .dropdown-arrow {
  transform: rotate(180deg);
}

.user-dropdown {
  position: absolute;
  top: 100%;
  right: 0;
  background: rgba(44, 62, 80, 0.98);
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 215, 0, 0.2);
  border-radius: 8px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
  padding: 0.5rem;
  min-width: 180px;
  z-index: 1001;
  margin-top: 0.5rem;
}

.dropdown-item {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  width: 100%;
  padding: 0.6rem 0.8rem;
  text-decoration: none;
  color: white;
  border: none;
  background: none;
  text-align: left;
  cursor: pointer;
  border-radius: 4px;
  transition: all 0.3s ease;
  font-size: 0.8rem;
}

.dropdown-item:hover {
  background: rgba(255, 215, 0, 0.15);
  color: #FFD700;
}

.dropdown-item.logout {
  color: #FF6B6B;
}

.dropdown-item.logout:hover {
  background: rgba(255, 107, 107, 0.1);
  color: #FF6B6B;
}

.dropdown-icon {
  font-size: 0.8rem;
  width: 16px;
  text-align: center;
}

.dropdown-divider {
  height: 1px;
  background: rgba(255, 255, 255, 0.1);
  margin: 0.3rem 0;
}

/* Auth Buttons - More Compact */
.auth-buttons {
  display: flex;
  gap: 0.5rem;
  align-items: center;
  margin-left: 0.5rem;
}

.auth-btn {
  display: flex;
  align-items: center;
  gap: 0.3rem;
  padding: 0.5rem 1rem;
  border-radius: 20px;
  text-decoration: none;
  font-weight: 600;
  transition: all 0.3s ease;
  font-size: 0.8rem;
  white-space: nowrap;
}

.auth-btn.login {
  color: white;
  border: 1px solid rgba(255, 255, 255, 0.3);
  background: rgba(255, 255, 255, 0.1);
}

.auth-btn.login:hover {
  border-color: #FFD700;
  color: #FFD700;
  background: rgba(255, 215, 0, 0.1);
  transform: translateY(-1px);
}

.auth-btn.signup {
  background: #FFD700;
  color: #2C3E50;
  font-weight: 700;
}

.auth-btn.signup:hover {
  background: #FBC02D;
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(255, 215, 0, 0.3);
}

.btn-icon {
  font-size: 0.8rem;
}

/* Mobile Responsive */
@media (max-width: 1024px) {
  .nav-links {
    gap: 0.3rem;
  }
  
  .nav-link {
    padding: 0.3rem 0.6rem;
    font-size: 0.8rem;
  }
  
  .user-name {
    display: none;
  }
}

@media (max-width: 768px) {
  .navbar {
    height: 55px;
  }
  
  .nav-container {
    padding: 0 1rem;
  }

  .mobile-menu-btn {
    display: flex;
  }

  .nav-links {
    position: fixed;
    top: 55px;
    left: 0;
    right: 0;
    background: rgba(44, 62, 80, 0.98);
    backdrop-filter: blur(30px);
    flex-direction: column;
    padding: 1rem;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
    transform: translateY(-100%);
    opacity: 0;
    visibility: hidden;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    gap: 0.5rem;
    border-bottom: 2px solid rgba(255, 215, 0, 0.3);
  }

  .nav-links.active {
    transform: translateY(0);
    opacity: 1;
    visibility: visible;
  }

  .nav-link {
    width: 100%;
    text-align: left;
    padding: 0.8rem 1rem;
    border-radius: 8px;
    font-size: 0.9rem;
    justify-content: flex-start;
  }

  .user-menu {
    width: 100%;
    margin-left: 0;
  }

  .user-btn {
    width: 100%;
    justify-content: flex-start;
    padding: 0.8rem 1rem;
  }

  .user-name {
    display: block;
  }

  .user-dropdown {
    position: static;
    box-shadow: none;
    background: rgba(255, 255, 255, 0.05);
    margin-top: 0.5rem;
    border: 1px solid rgba(255, 255, 255, 0.1);
  }

  .auth-buttons {
    width: 100%;
    flex-direction: column;
    gap: 0.5rem;
    margin-left: 0;
  }

  .auth-btn {
    width: 100%;
    justify-content: center;
    padding: 0.8rem 1rem;
  }

  .give-btn {
    margin-left: 0;
    justify-content: center;
  }
}

@media (max-width: 480px) {
  .navbar {
    height: 50px;
  }
  
  .nav-links {
    top: 50px;
  }
  
  .brand-text {
    display: none;
  }
  
  .logo-container {
    width: 35px;
    height: 35px;
  }
  
  .church-logo {
    width: 28px;
    height: 28px;
  }
}

/* Smooth transitions for all interactive elements */
.nav-link,
.auth-btn,
.user-btn,
.give-btn,
.dropdown-item,
.mobile-menu-btn {
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

/* Focus states for accessibility */
.nav-link:focus,
.auth-btn:focus,
.user-btn:focus,
.give-btn:focus,
.mobile-menu-btn:focus {
  outline: 2px solid #FFD700;
  outline-offset: 2px;
}

/* Reduced motion for accessibility */
@media (prefers-reduced-motion: reduce) {
  .nav-background::after,
  .nav-link,
  .auth-btn,
  .user-btn,
  .give-btn,
  .dropdown-item,
  .mobile-menu-btn {
    animation: none;
    transition: none;
  }
}
</style>