import { createApp } from 'vue'
import { createPinia } from 'pinia'
import router from './router'
import App from './App.vue'

// Font Awesome imports
import { library } from '@fortawesome/fontawesome-svg-core'
import { FontAwesomeIcon } from '@fortawesome/vue-fontawesome'
import { 
  faUser, 
  faHandHoldingHeart, 
  faCoins, 
  faProjectDiagram, 
  faCreditCard, 
  faUniversity, 
  faMobileAlt, 
  faBank, 
  faHashtag, 
  faExclamationCircle, 
  faCheckCircle, 
  faShieldAlt, 
  faSimCard, 
  faListOl, 
  faReceipt, 
  faLock, 
  faBolt, 
  faMoneyBillWave, 
  faTag, 
  faCalendar, 
  faPrint, 
  faEnvelope, 
  faPlus,
  faChurch,
  faHandHoldingUsd,
  faHandsHelping,
  faHardHat
} from '@fortawesome/free-solid-svg-icons'

// Add icons to the library
library.add(
  faUser, 
  faHandHoldingHeart, 
  faCoins, 
  faProjectDiagram, 
  faCreditCard, 
  faUniversity, 
  faMobileAlt, 
  faBank, 
  faHashtag, 
  faExclamationCircle, 
  faCheckCircle, 
  faShieldAlt, 
  faSimCard, 
  faListOl, 
  faReceipt, 
  faLock, 
  faBolt, 
  faMoneyBillWave, 
  faTag, 
  faCalendar, 
  faPrint, 
  faEnvelope, 
  faPlus,
  faChurch,
  faHandHoldingUsd,
  faHandsHelping,
  faHardHat
)

// Create Vue app
const app = createApp(App)

// Register FontAwesomeIcon component globally
app.component('font-awesome-icon', FontAwesomeIcon)

// Use plugins
app.use(createPinia())
app.use(router)

// Mount app
app.mount('#app')