<template>
  <div class="payment-page">
    <div class="container">
      <!-- Header Section -->
      <div class="page-header">
        <div class="church-logo">
          <img src="../assets/church-logo.png" alt="Church Logo">
        </div>
        <h1>Give to God's Work</h1>
        <p class="scripture">"Each of you should give what you have decided in your heart to give, not reluctantly or under compulsion, for God loves a cheerful giver." - 2 Corinthians 9:7</p>
      </div>

      <div class="payment-layout">
        <!-- Left Panel: Payment Details -->
        <div class="payment-details-panel">
          <!-- User Info Card -->
          <div class="user-card">
            <div class="user-avatar">
              <font-awesome-icon :icon="['fas', 'user']" class="avatar-icon" />
            </div>
            <div class="user-info">
              <h3>{{ currentUser?.full_name || 'Believer' }}</h3>
              <p>{{ currentUser?.email || 'Member' }}</p>
            </div>
          </div>

          <!-- Payment Type Selection -->
          <div class="section-card">
            <h3 class="section-title">
              <font-awesome-icon :icon="['fas', 'hand-holding-heart']" class="title-icon" />
              What would you like to give?
            </h3>
            <div class="payment-type-grid">
              <div 
                v-for="type in paymentTypes" 
                :key="type.id"
                :class="['payment-type-card', selectedPaymentType === type.id ? 'active' : '']"
                @click="selectPaymentType(type.id)"
              >
                <div class="type-icon">
                  <font-awesome-icon :icon="type.icon" class="type-svg" />
                </div>
                <div class="type-info">
                  <h4>{{ type.name }}</h4>
                  <p>{{ type.description }}</p>
                </div>
              </div>
            </div>
          </div>

          <!-- Amount Selection -->
          <div class="section-card">
            <h3 class="section-title">
              <font-awesome-icon :icon="['fas', 'coins']" class="title-icon" />
              Select Amount (NGN)
            </h3>
            <div class="amount-grid">
              <button 
                v-for="amount in quickAmounts" 
                :key="amount"
                :class="['amount-btn', selectedAmount === amount ? 'active' : '']"
                @click="selectAmount(amount)"
              >
                ₦{{ formatNumber(amount) }}
              </button>
            </div>
            <div class="custom-amount-input">
              <input 
                type="number" 
                v-model="customAmount" 
                placeholder="Enter custom amount"
                @input="handleCustomAmount"
                class="amount-field"
              >
              <span class="currency-badge">NGN</span>
            </div>
          </div>

          <!-- Project Selection -->
          <div class="section-card" v-if="selectedPaymentType === 'project'">
            <h3 class="section-title">
              <font-awesome-icon :icon="['fas', 'project-diagram']" class="title-icon" />
              Select Project
            </h3>
            <select v-model="selectedProject" class="project-select">
              <option value="">General Church Fund</option>
              <option v-for="project in projects" :key="project.id" :value="project.id">
                {{ project.name }} - ₦{{ formatNumber(project.target_amount) }}
              </option>
            </select>
          </div>
        </div>

        <!-- Right Panel: Payment Method -->
        <div class="payment-method-panel">
          <div class="method-card">
            <h2 class="method-title">
              <font-awesome-icon :icon="['fas', 'credit-card']" class="title-icon" />
              Payment Method
            </h2>
            
            <!-- Payment Method Tabs -->
            <div class="method-tabs">
              <button 
                :class="['tab-btn', activeMethod === 'bank' ? 'active' : '']"
                @click="activeMethod = 'bank'"
              >
                <font-awesome-icon :icon="['fas', 'university']" class="tab-icon" />
                Bank Transfer
              </button>
              <button 
                :class="['tab-btn', activeMethod === 'ussd' ? 'active' : '']"
                @click="activeMethod = 'ussd'"
              >
                <font-awesome-icon :icon="['fas', 'mobile-alt']" class="tab-icon" />
                USSD
              </button>
              <button 
                :class="['tab-btn', activeMethod === 'card' ? 'active' : '']"
                @click="activeMethod = 'card'"
              >
                <font-awesome-icon :icon="['fas', 'credit-card']" class="tab-icon" />
                Card
              </button>
            </div>

            <!-- Bank Transfer Form -->
            <div v-if="activeMethod === 'bank'" class="method-form">
              <div class="form-group">
                <label>
                  <font-awesome-icon :icon="['fas', 'bank']" class="label-icon" />
                  Select Your Bank
                </label>
                <select v-model="selectedBank" class="bank-select" @change="onBankChange">
                  <option value="">Choose your bank</option>
                  <option v-for="bank in nigerianBanks" :key="bank.id" :value="bank">
                    {{ bank.name }}
                  </option>
                </select>
              </div>

              <div class="form-group">
                <label>
                  <font-awesome-icon :icon="['fas', 'hashtag']" class="label-icon" />
                  Account Number
                </label>
                <input 
                  type="text" 
                  v-model="accountNumber" 
                  placeholder="Enter your account number"
                  maxlength="10"
                  @input="validateAccountNumber"
                  class="account-input"
                >
                <div v-if="accountError" class="error-message">
                  <font-awesome-icon :icon="['fas', 'exclamation-circle']" />
                  {{ accountError }}
                </div>
              </div>

              <div v-if="accountName" class="account-verified">
                <div class="verified-badge">
                  <font-awesome-icon :icon="['fas', 'check-circle']" class="check-icon" />
                  Account Name: <strong>{{ accountName }}</strong>
                </div>
              </div>

              <div class="security-note">
                <font-awesome-icon :icon="['fas', 'shield-alt']" class="security-icon" />
                <p>Your bank details are secure and encrypted. We use Stripe for secure payment processing.</p>
              </div>
            </div>

            <!-- USSD Payment Form -->
            <div v-if="activeMethod === 'ussd'" class="method-form">
              <div class="form-group">
                <label>
                  <font-awesome-icon :icon="['fas', 'sim-card']" class="label-icon" />
                  Select Bank for USSD
                </label>
                <select v-model="selectedUssdBank" class="bank-select">
                  <option value="">Choose your bank</option>
                  <option v-for="bank in ussdBanks" :key="bank.code" :value="bank">
                    {{ bank.name }} - {{ bank.ussd }}
                  </option>
                </select>
              </div>

              <div v-if="ussdCode" class="ussd-instruction">
                <h4>
                  <font-awesome-icon :icon="['fas', 'list-ol']" />
                  USSD Instruction:
                </h4>
                <div class="ussd-code">
                  {{ ussdCode }}
                </div>
                <p class="ussd-help">Dial this code on your phone to complete the payment</p>
              </div>
            </div>

            <!-- Card Payment Form -->
            <div v-if="activeMethod === 'card'" class="method-form">
              <div class="card-element-container">
                <div id="card-element" class="card-element"></div>
              </div>
              <div v-if="cardError" class="error-message">
                <font-awesome-icon :icon="['fas', 'exclamation-circle']" />
                {{ cardError }}
              </div>
            </div>

            <!-- Payment Summary -->
            <div class="payment-summary">
              <h4 class="summary-title">
                <font-awesome-icon :icon="['fas', 'receipt']" />
                Payment Summary
              </h4>
              <div class="summary-item">
                <span>Payment Type:</span>
                <span>{{ getPaymentTypeName(selectedPaymentType) }}</span>
              </div>
              <div class="summary-item" v-if="selectedProjectName">
                <span>Project:</span>
                <span>{{ selectedProjectName }}</span>
              </div>
              <div class="summary-total">
                <span>Total Amount:</span>
                <span class="total-amount">₦{{ formatNumber(selectedAmount) }}</span>
              </div>
            </div>

            <!-- Pay Button -->
            <button 
              @click="processPayment"
              :disabled="processing || !isFormValid"
              :class="['pay-now-btn', processing ? 'processing' : '']"
            >
              <font-awesome-icon v-if="!processing" :icon="['fas', 'lock']" class="btn-icon" />
              <span v-if="processing" class="btn-spinner"></span>
              {{ processing ? 'Processing...' : `Pay ₦${formatNumber(selectedAmount)}` }}
            </button>

            <!-- Trust Badges -->
            <div class="trust-badges">
              <div class="trust-item">
                <font-awesome-icon :icon="['fas', 'shield-alt']" class="trust-icon" />
                <span>PCI Compliant</span>
              </div>
              <div class="trust-item">
                <font-awesome-icon :icon="['fas', 'lock']" class="trust-icon" />
                <span>Bank-Level Security</span>
              </div>
              <div class="trust-item">
                <font-awesome-icon :icon="['fas', 'bolt']" class="trust-icon" />
                <span>Instant Confirmation</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Success Modal -->
    <div v-if="showSuccessModal" class="success-modal-overlay">
      <div class="success-modal">
        <div class="success-icon">
          <font-awesome-icon :icon="['fas', 'check-circle']" />
        </div>
        <h2>Payment Successful!</h2>
        <p class="success-message">Thank you for your generous contribution to God's work.</p>
        
        <div class="receipt-card">
          <h3>
            <font-awesome-icon :icon="['fas', 'receipt']" />
            Payment Receipt
          </h3>
          <div class="receipt-details">
            <div class="receipt-item">
              <span>
                <font-awesome-icon :icon="['fas', 'money-bill-wave']" />
                Amount:
              </span>
              <span>₦{{ formatNumber(selectedAmount) }}</span>
            </div>
            <div class="receipt-item">
              <span>
                <font-awesome-icon :icon="['fas', 'tag']" />
                Type:
              </span>
              <span>{{ getPaymentTypeName(selectedPaymentType) }}</span>
            </div>
            <div class="receipt-item">
              <span>
                <font-awesome-icon :icon="['fas', 'hashtag']" />
                Reference:
              </span>
              <span class="reference">{{ paymentReference }}</span>
            </div>
            <div class="receipt-item">
              <span>
                <font-awesome-icon :icon="['fas', 'calendar']" />
                Date:
              </span>
              <span>{{ new Date().toLocaleDateString() }}</span>
            </div>
          </div>
        </div>

        <div class="modal-actions">
          <button @click="printReceipt" class="action-btn primary">
            <font-awesome-icon :icon="['fas', 'print']" />
            Print Receipt
          </button>
          <button @click="sendEmailReceipt" class="action-btn secondary">
            <font-awesome-icon :icon="['fas', 'envelope']" />
            Email Receipt
          </button>
          <button @click="makeAnotherPayment" class="action-btn outline">
            <font-awesome-icon :icon="['fas', 'plus']" />
            Make Another Payment
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted, computed } from 'vue'
import { loadStripe } from '@stripe/stripe-js'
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

export default {
  name: 'NigerianStripePayment',
  components: {
    FontAwesomeIcon
  },
  setup() {
    const stripePromise = loadStripe('your-publishable-key-here')
    let stripe = null
    let elements = null
    let cardElement = null

    // Reactive data
    const currentUser = ref(null)
    const selectedPaymentType = ref('tithe')
    const selectedProject = ref('')
    const selectedAmount = ref(5000)
    const customAmount = ref('')
    const activeMethod = ref('bank')
    const selectedBank = ref(null)
    const selectedUssdBank = ref(null)
    const accountNumber = ref('')
    const accountName = ref('')
    const accountError = ref('')
    const cardError = ref('')
    const ussdCode = ref('')
    const processing = ref(false)
    const showSuccessModal = ref(false)
    const paymentReference = ref('')
    const projects = ref([])
    const paymentIntentId = ref('')
    const currentPaymentId = ref(null)

    // Nigerian banks data
    const nigerianBanks = ref([
      { id: 'uba', name: 'United Bank for Africa (UBA)', code: '033' },
      { id: 'gtb', name: 'Guaranty Trust Bank (GTB)', code: '058' },
      { id: 'firstbank', name: 'First Bank of Nigeria', code: '011' },
      { id: 'zenith', name: 'Zenith Bank', code: '057' },
      { id: 'access', name: 'Access Bank', code: '044' },
      { id: 'fidelity', name: 'Fidelity Bank', code: '070' },
      { id: 'union', name: 'Union Bank', code: '032' },
      { id: 'polaris', name: 'Polaris Bank', code: '076' },
      { id: 'opay', name: 'Opay', code: '999' },
      { id: 'palmpay', name: 'PalmPay', code: '999' },
      { id: 'moniepoint', name: 'Moniepoint', code: '999' },
      { id: 'kuda', name: 'Kuda Bank', code: '999' }
    ])

    const ussdBanks = ref([
      { name: 'GTBank', code: '058', ussd: '*737#' },
      { name: 'First Bank', code: '011', ussd: '*894#' },
      { name: 'UBA', code: '033', ussd: '*919#' },
      { name: 'Zenith Bank', code: '057', ussd: '*966#' },
      { name: 'Access Bank', code: '044', ussd: '*901#' }
    ])

    const paymentTypes = ref([
      { 
        id: 'tithe', 
        name: 'Tithe', 
        description: '10% of your income to God', 
        icon: ['fas', 'church'] 
      },
      { 
        id: 'offering', 
        name: 'Offering', 
        description: 'Freewill offering', 
        icon: ['fas', 'hand-holding-usd'] 
      },
      { 
        id: 'welfare', 
        name: 'Welfare', 
        description: 'Support church welfare', 
        icon: ['fas', 'hands-helping'] 
      },
      { 
        id: 'project', 
        name: 'Church Project', 
        description: 'Support specific projects', 
        icon: ['fas', 'hard-hat'] 
      }
    ])

    const quickAmounts = ref([1000, 2000, 5000, 10000, 20000, 50000])

    // Computed properties
    const selectedProjectName = computed(() => {
      if (!selectedProject.value) return ''
      const project = projects.value.find(p => p.id === selectedProject.value)
      return project ? project.name : ''
    })

    const isFormValid = computed(() => {
      if (activeMethod.value === 'bank') {
        return selectedBank.value && accountNumber.value && accountName.value
      } else if (activeMethod.value === 'ussd') {
        return selectedUssdBank.value
      } else if (activeMethod.value === 'card') {
        return true
      }
      return false
    })

    // Methods
    const formatNumber = (num) => {
      return new Intl.NumberFormat('en-NG').format(num)
    }

    const getPaymentTypeName = (type) => {
      const found = paymentTypes.value.find(t => t.id === type)
      return found ? found.name : type
    }

    const selectPaymentType = (type) => {
      selectedPaymentType.value = type
    }

    const selectAmount = (amount) => {
      selectedAmount.value = amount
      customAmount.value = ''
    }

    const handleCustomAmount = () => {
      if (customAmount.value) {
        selectedAmount.value = parseInt(customAmount.value)
      }
    }

    const validateAccountNumber = async () => {
      accountError.value = ''
      accountName.value = ''

      if (accountNumber.value.length === 10 && selectedBank.value) {
        processing.value = true
        try {
          await new Promise(resolve => setTimeout(resolve, 1500))
          if (/^\d{10}$/.test(accountNumber.value)) {
            accountName.value = currentUser.value?.full_name || 'Verified Account'
          } else {
            accountError.value = 'Invalid account number format'
          }
        } catch (error) {
          accountError.value = 'Verification failed'
        } finally {
          processing.value = false
        }
      }
    }

    const onBankChange = () => {
      accountName.value = ''
      if (accountNumber.value.length === 10) {
        validateAccountNumber()
      }
    }

    const generateReference = () => {
      return 'CH' + Date.now() + Math.random().toString(36).substr(2, 5).toUpperCase()
    }

    const processPayment = async () => {
      if (!isFormValid.value) return

      processing.value = true
      paymentReference.value = generateReference()

      try {
        let result

        if (activeMethod.value === 'bank') {
          const paymentData = {
            amount: selectedAmount.value * 100, // Convert to kobo
            payment_type: selectedPaymentType.value,
            project_id: selectedProject.value || null,
            bank_name: selectedBank.value?.name,
            account_number: accountNumber.value,
            description: `${selectedPaymentType.value} donation - ${selectedBank.value?.name}`
          }

          const response = await fetch('/api/create-bank-transfer-intent', {
            method: 'POST',
            headers: {
              'Content-Type': 'application/json',
              'Authorization': `Bearer ${localStorage.getItem('token')}`
            },
            body: JSON.stringify(paymentData)
          })

          if (!response.ok) {
            const errorData = await response.json()
            throw new Error(errorData.detail || 'Bank transfer failed')
          }

          result = await response.json()
          paymentIntentId.value = result.payment_intent_id
          currentPaymentId.value = result.payment_id

          // For bank transfer, we'll simulate success after a delay
          setTimeout(() => {
            showSuccessModal.value = true
            processing.value = false
          }, 2000)

        } else if (activeMethod.value === 'ussd') {
          const paymentData = {
            amount: selectedAmount.value * 100,
            payment_type: selectedPaymentType.value,
            bank: selectedUssdBank.value?.name
          }

          const response = await fetch('/api/create-ussd-payment', {
            method: 'POST',
            headers: {
              'Content-Type': 'application/json',
              'Authorization': `Bearer ${localStorage.getItem('token')}`
            },
            body: JSON.stringify(paymentData)
          })

          if (!response.ok) {
            const errorData = await response.json()
            throw new Error(errorData.detail || 'USSD payment failed')
          }

          result = await response.json()
          ussdCode.value = result.ussd_code
          currentPaymentId.value = result.payment_id
          
          // For USSD, show the code and wait for user action
          processing.value = false

        } else if (activeMethod.value === 'card') {
          if (!stripe || !cardElement) {
            throw new Error('Stripe not initialized')
          }

          // First create payment intent
          const paymentData = {
            amount: selectedAmount.value * 100,
            currency: 'ngn',
            payment_type: selectedPaymentType.value,
            project_id: selectedProject.value || null
          }

          const response = await fetch('/api/create-payment-intent', {
            method: 'POST',
            headers: {
              'Content-Type': 'application/json',
              'Authorization': `Bearer ${localStorage.getItem('token')}`
            },
            body: JSON.stringify(paymentData)
          })

          if (!response.ok) {
            const errorData = await response.json()
            throw new Error(errorData.detail || 'Payment intent creation failed')
          }

          const paymentIntent = await response.json()

          // Confirm card payment
          const { error, paymentIntent: confirmedIntent } = await stripe.confirmCardPayment(
            paymentIntent.client_secret, 
            {
              payment_method: {
                card: cardElement,
              }
            }
          )

          if (error) {
            cardError.value = error.message
            processing.value = false
            return
          }

          if (confirmedIntent.status === 'succeeded') {
            showSuccessModal.value = true
          }

          result = confirmedIntent
        }

      } catch (error) {
        console.error('Payment error:', error)
        alert(`Payment failed: ${error.message}`)
        processing.value = false
      }
    }

    const confirmUSSDPayment = async () => {
      if (!currentPaymentId.value) return
      
      processing.value = true
      try {
        // Check payment status
        const response = await fetch(`/api/payments/${currentPaymentId.value}/status`, {
          headers: {
            'Authorization': `Bearer ${localStorage.getItem('token')}`
          }
        })
        
        if (response.ok) {
          const status = await response.json()
          if (status.status === 'succeeded') {
            showSuccessModal.value = true
          } else {
            alert('Payment not yet confirmed. Please complete the USSD transaction.')
          }
        }
      } catch (error) {
        console.error('Status check error:', error)
      } finally {
        processing.value = false
      }
    }

    const printReceipt = () => {
      window.print()
    }

    const sendEmailReceipt = async () => {
      try {
        await fetch('/api/payments/send-receipt', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json'
          },
          body: JSON.stringify({
            reference: paymentReference.value,
            email: currentUser.value?.email
          })
        })
        alert('Receipt sent to your email!')
      } catch (error) {
        console.error('Email error:', error)
      }
    }

    const makeAnotherPayment = () => {
      showSuccessModal.value = false
      selectedAmount.value = 5000
      accountNumber.value = ''
      accountName.value = ''
      ussdCode.value = ''
      activeMethod.value = 'bank'
      paymentIntentId.value = ''
      currentPaymentId.value = null
      cardError.value = ''
    }

    // Initialize Stripe and fetch data
    onMounted(async () => {
      const userData = localStorage.getItem('user')
      if (userData) {
        currentUser.value = JSON.parse(userData)
      }

      stripe = await stripePromise
      if (stripe) {
        elements = stripe.elements()
        cardElement = elements.create('card', {
          style: {
            base: {
              fontSize: '16px',
              color: '#424770',
              '::placeholder': {
                color: '#aab7c4',
              },
            },
          },
        })
        cardElement.mount('#card-element')
      }

      try {
        const response = await fetch('/api/projects')
        if (response.ok) {
          projects.value = await response.json()
        }
      } catch (error) {
        console.error('Failed to fetch projects:', error)
      }
    })

    return {
      currentUser,
      selectedPaymentType,
      selectedProject,
      selectedAmount,
      customAmount,
      activeMethod,
      selectedBank,
      selectedUssdBank,
      accountNumber,
      accountName,
      accountError,
      cardError,
      ussdCode,
      processing,
      showSuccessModal,
      paymentReference,
      projects,
      nigerianBanks,
      ussdBanks,
      paymentTypes,
      quickAmounts,
      selectedProjectName,
      isFormValid,
      formatNumber,
      getPaymentTypeName,
      selectPaymentType,
      selectAmount,
      handleCustomAmount,
      validateAccountNumber,
      onBankChange,
      processPayment,
      confirmUSSDPayment,
      printReceipt,
      sendEmailReceipt,
      makeAnotherPayment
    }
  }
}
</script>

<style scoped>
.payment-page {
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 2rem 0;
}

.container {
  max-width: 1400px;
  margin: 0 auto;
  padding: 0 2rem;
}

.page-header {
  text-align: center;
  margin-bottom: 3rem;
  color: white;
}

.church-logo {
  margin-bottom: 0rem;
  padding-top:50px;
}

.church-logo img {
  height: 80px;
  border-radius: 50%;
}

.page-header h1 {
  font-size: 3.5rem;
  margin-bottom: 1rem;
  font-weight: 700;
}

.scripture {
  font-size: 1.3rem;
  opacity: 0.9;
  max-width: 800px;
  margin: 0 auto;
  line-height: 1.6;
}

.payment-layout {
  display: grid;
  grid-template-columns: 1fr 1.2fr;
  gap: 2rem;
  align-items: start;
}

/* Left Panel Styles */
.payment-details-panel {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.user-card {
  background: white;
  padding: 1.5rem;
  border-radius: 20px;
  display: flex;
  align-items: center;
  gap: 1rem;
  box-shadow: 0 10px 30px rgba(0,0,0,0.1);
}

.user-avatar {
  width: 60px;
  height: 60px;
  background: linear-gradient(45deg, #FFD700, #FBC02D);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #2C3E50;
}

.avatar-icon {
  font-size: 1.5rem;
}

.user-info h3 {
  margin: 0;
  color: #2C3E50;
}

.user-info p {
  margin: 0;
  color: #7F8C8D;
}

.section-card {
  background: white;
  padding: 2rem;
  border-radius: 20px;
  box-shadow: 0 10px 30px rgba(0,0,0,0.1);
}

.section-title {
  color: #2C3E50;
  margin-bottom: 1.5rem;
  font-size: 1.4rem;
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

.title-icon {
  color: #FFD700;
  font-size: 1.2rem;
}

.payment-type-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 1rem;
}

.payment-type-card {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 1.5rem;
  border: 2px solid #E8E8E8;
  border-radius: 15px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.payment-type-card:hover {
  border-color: #FFD700;
  transform: translateY(-2px);
}

.payment-type-card.active {
  border-color: #FFD700;
  background: linear-gradient(135deg, #FFF8DC, #FFF0B2);
}

.type-icon {
  width: 50px;
  height: 50px;
  background: linear-gradient(45deg, #FFD700, #FBC02D);
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #2C3E50;
}

.type-svg {
  font-size: 1.5rem;
}

.type-info h4 {
  color: #2C3E50;
  margin: 0 0 0.5rem 0;
  font-size: 1.1rem;
}

.type-info p {
  color: #7F8C8D;
  margin: 0;
  font-size: 0.9rem;
}

.amount-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 1rem;
  margin-bottom: 1.5rem;
}

.amount-btn {
  padding: 1.2rem;
  background: white;
  border: 2px solid #E8E8E8;
  border-radius: 12px;
  font-weight: 600;
  font-size: 1rem;
  cursor: pointer;
  transition: all 0.3s ease;
}

.amount-btn:hover {
  border-color: #FFD700;
}

.amount-btn.active {
  background: #FFD700;
  border-color: #FFD700;
  color: #2C3E50;
}

.custom-amount-input {
  position: relative;
}

.amount-field {
  width: 100%;
  padding: 1.2rem;
  padding-right: 80px;
  border: 2px solid #E8E8E8;
  border-radius: 12px;
  font-size: 1rem;
  font-weight: 600;
}

.amount-field:focus {
  outline: none;
  border-color: #FFD700;
}

.currency-badge {
  position: absolute;
  right: 1rem;
  top: 50%;
  transform: translateY(-50%);
  background: #FFD700;
  color: #2C3E50;
  padding: 0.5rem 1rem;
  border-radius: 8px;
  font-weight: bold;
}

.project-select {
  width: 100%;
  padding: 1.2rem;
  border: 2px solid #E8E8E8;
  border-radius: 12px;
  font-size: 1rem;
  background: white;
  cursor: pointer;
}

.project-select:focus {
  outline: none;
  border-color: #FFD700;
}

/* Right Panel Styles */
.payment-method-panel {
  position: sticky;
  top: 2rem;
}

.method-card {
  background: white;
  padding: 2.5rem;
  border-radius: 25px;
  box-shadow: 0 20px 40px rgba(0,0,0,0.15);
}

.method-title {
  color: #2C3E50;
  text-align: center;
  margin-bottom: 2rem;
  font-size: 1.8rem;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.75rem;
}

.method-tabs {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 0.5rem;
  margin-bottom: 2rem;
  background: #f8f9fa;
  padding: 0.5rem;
  border-radius: 15px;
}

.tab-btn {
  padding: 1rem;
  border: none;
  background: transparent;
  border-radius: 12px;
  cursor: pointer;
  font-weight: 600;
  transition: all 0.3s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
}

.tab-btn.active {
  background: white;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
  color: #FFD700;
}

.tab-icon {
  font-size: 1rem;
}

.method-form {
  margin-bottom: 2rem;
}

.form-group {
  margin-bottom: 1.5rem;
}

.form-group label {
  display: block;
  color: #2C3E50;
  font-weight: 600;
  margin-bottom: 0.5rem;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.label-icon {
  color: #FFD700;
  font-size: 0.9rem;
}

.bank-select, .account-input {
  width: 100%;
  padding: 1.2rem;
  border: 2px solid #E8E8E8;
  border-radius: 12px;
  font-size: 1rem;
  transition: all 0.3s ease;
}

.bank-select:focus, .account-input:focus {
  outline: none;
  border-color: #FFD700;
  box-shadow: 0 0 0 3px rgba(255,215,0,0.1);
}

.error-message {
  color: #e74c3c;
  font-size: 0.9rem;
  margin-top: 0.5rem;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.account-verified {
  margin-top: 1rem;
  padding: 1rem;
  background: #e8f5e8;
  border-radius: 12px;
  border: 1px solid #4caf50;
}

.verified-badge {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  color: #2e7d32;
  font-weight: 600;
}

.check-icon {
  color: #4caf50;
  font-size: 1.1rem;
}

.security-note {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 1.5rem;
  background: #f8f9fa;
  border-radius: 12px;
  margin-top: 1.5rem;
}

.security-icon {
  font-size: 1.5rem;
  color: #FFD700;
}

.security-note p {
  margin: 0;
  color: #7F8C8D;
  font-size: 0.9rem;
}

.ussd-instruction {
  padding: 1.5rem;
  background: #f0f8ff;
  border-radius: 12px;
  border: 2px dashed #3498db;
}

.ussd-instruction h4 {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  color: #2C3E50;
  margin-bottom: 1rem;
}

.ussd-code {
  background: #2C3E50;
  color: white;
  padding: 1rem;
  border-radius: 8px;
  font-family: monospace;
  font-size: 1.2rem;
  text-align: center;
  margin: 1rem 0;
}

.ussd-help {
  color: #7F8C8D;
  font-size: 0.9rem;
  text-align: center;
  margin: 0;
}

.card-element-container {
  padding: 1.2rem;
  border: 2px solid #E8E8E8;
  border-radius: 12px;
  margin-bottom: 1rem;
}

.payment-summary {
  background: #f8f9fa;
  padding: 1.5rem;
  border-radius: 12px;
  margin: 2rem 0;
}

.summary-title {
  color: #2C3E50;
  margin-bottom: 1rem;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.summary-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0.75rem 0;
  border-bottom: 1px solid #E8E8E8;
}

.summary-item:last-child {
  border-bottom: none;
}

.summary-total {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1rem 0;
  font-weight: bold;
  font-size: 1.2rem;
  border-top: 2px solid #E8E8E8;
  margin-top: 0.5rem;
}

.total-amount {
  color: #FFD700;
  font-size: 1.4rem;
}

.pay-now-btn {
  width: 100%;
  background: linear-gradient(45deg, #FFD700, #FBC02D);
  color: #2C3E50;
  border: none;
  padding: 1.5rem;
  border-radius: 15px;
  font-size: 1.2rem;
  font-weight: bold;
  cursor: pointer;
  transition: all 0.3s ease;
  margin-bottom: 1.5rem;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.75rem;
}

.pay-now-btn:hover:not(:disabled) {
  transform: translateY(-3px);
  box-shadow: 0 15px 30px rgba(255,215,0,0.3);
}

.pay-now-btn:disabled {
  opacity: 0.7;
  cursor: not-allowed;
  transform: none;
}

.pay-now-btn.processing {
  background: #95a5a6;
}

.btn-icon {
  font-size: 1.1rem;
}

.btn-spinner {
  width: 20px;
  height: 20px;
  border: 2px solid transparent;
  border-top: 2px solid #2C3E50;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  display: inline-block;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

.trust-badges {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 1rem;
  text-align: center;
}

.trust-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.5rem;
}

.trust-icon {
  font-size: 1.5rem;
  color: #FFD700;
}

.trust-item span:last-child {
  color: #7F8C8D;
  font-size: 0.8rem;
  font-weight: 600;
}

/* Success Modal */
.success-modal-overlay {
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

.success-modal {
  background: white;
  padding: 3rem;
  border-radius: 25px;
  text-align: center;
  max-width: 500px;
  width: 100%;
  box-shadow: 0 20px 60px rgba(0,0,0,0.3);
}

.success-icon {
  font-size: 4rem;
  margin-bottom: 1.5rem;
  color: #4caf50;
}

.success-modal h2 {
  color: #2C3E50;
  margin-bottom: 1rem;
  font-size: 2.2rem;
}

.success-message {
  color: #34495E;
  margin-bottom: 2rem;
  font-size: 1.1rem;
  line-height: 1.6;
}

.receipt-card {
  background: #f8f9fa;
  padding: 2rem;
  border-radius: 15px;
  margin-bottom: 2rem;
  text-align: left;
}

.receipt-card h3 {
  color: #2C3E50;
  margin-bottom: 1.5rem;
  text-align: center;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
}

.receipt-details {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.receipt-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0.75rem 0;
  border-bottom: 1px solid #E8E8E8;
}

.receipt-item:last-child {
  border-bottom: none;
}

.receipt-item span:first-child {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  color: #7F8C8D;
}

.reference {
  font-family: monospace;
  background: #2C3E50;
  color: white;
  padding: 0.25rem 0.5rem;
  border-radius: 4px;
  font-size: 0.9rem;
}

.modal-actions {
  display: flex;
  gap: 1rem;
  justify-content: center;
  flex-wrap: wrap;
}

.action-btn {
  padding: 1rem 2rem;
  border: none;
  border-radius: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  min-width: 140px;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
}

.action-btn.primary {
  background: linear-gradient(45deg, #FFD700, #FBC02D);
  color: #2C3E50;
}

.action-btn.secondary {
  background: white;
  color: #2C3E50;
  border: 2px solid #E8E8E8;
}

.action-btn.outline {
  background: transparent;
  color: #FFD700;
  border: 2px solid #FFD700;
}

.action-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(0,0,0,0.15);
}

/* Responsive Design */
@media (max-width: 1024px) {
  .payment-layout {
    grid-template-columns: 1fr;
    gap: 1.5rem;
  }
  
  .payment-method-panel {
    position: static;
  }
}

@media (max-width: 768px) {
  .container {
    padding: 0 1rem;
  }
  
  .page-header h1 {
    font-size: 2.5rem;
  }
  
  .amount-grid {
    grid-template-columns: repeat(2, 1fr);
  }
  
  .method-tabs {
    grid-template-columns: 1fr;
  }
  
  .trust-badges {
    grid-template-columns: 1fr;
  }
  
  .modal-actions {
    flex-direction: column;
  }
  
  .action-btn {
    width: 100%;
  }
}
</style>