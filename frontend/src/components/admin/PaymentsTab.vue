<template>
  <div class="payments-tab">
    <div class="section-header">
      <h2>Payment Records</h2>
      <div class="header-controls">
        <div class="date-filter">
          <select v-model="dateFilter" @change="filterPayments">
            <option value="all">All Time</option>
            <option value="today">Today</option>
            <option value="week">This Week</option>
            <option value="month">This Month</option>
            <option value="year">This Year</option>
          </select>
        </div>
        <button class="btn-secondary" @click="exportPayments">
          📊 Export Report
        </button>
      </div>
    </div>

    <!-- Payment Statistics -->
    <div class="payment-stats">
      <div class="stat-card total">
        <div class="stat-icon">💰</div>
        <div class="stat-info">
          <h3>₦{{ formatMoney(totalRevenue) }}</h3>
          <p>Total Revenue</p>
        </div>
      </div>
      <div class="stat-card success">
        <div class="stat-icon">✅</div>
        <div class="stat-info">
          <h3>{{ successfulPayments }}</h3>
          <p>Successful Payments</p>
        </div>
      </div>
      <div class="stat-card average">
        <div class="stat-icon">📊</div>
        <div class="stat-info">
          <h3>₦{{ formatMoney(averageDonation) }}</h3>
          <p>Average Donation</p>
        </div>
      </div>
      <div class="stat-card types">
        <div class="stat-icon">🎯</div>
        <div class="stat-info">
          <h3>{{ paymentTypesCount }}</h3>
          <p>Payment Types</p>
        </div>
      </div>
    </div>

    <!-- Payment Breakdown -->
    <div class="payment-breakdown">
      <h3>Payment Type Breakdown</h3>
      <div class="breakdown-chart">
        <div v-for="(amount, type) in paymentTypeBreakdown" :key="type" 
             class="breakdown-item">
          <div class="type-info">
            <span class="type-name">{{ type }}</span>
            <span class="type-amount">₦{{ formatMoney(amount) }}</span>
          </div>
          <div class="progress-bar">
            <div class="progress-fill" :style="{width: getPercentage(amount) + '%'}"></div>
          </div>
          <span class="type-percentage">{{ getPercentage(amount).toFixed(1) }}%</span>
        </div>
      </div>
    </div>

    <!-- Payments Table -->
    <div class="payments-table-container">
      <div class="table-header">
        <h3>Recent Transactions</h3>
        <div class="table-controls">
          <input type="text" v-model="searchQuery" placeholder="Search payments..." 
                 @input="filterPayments" class="search-input">
          <select v-model="statusFilter" @change="filterPayments" class="status-filter">
            <option value="all">All Status</option>
            <option value="succeeded">Successful</option>
            <option value="pending">Pending</option>
            <option value="failed">Failed</option>
          </select>
        </div>
      </div>

      <table class="payments-table">
        <thead>
          <tr>
            <th>Transaction</th>
            <th>Member</th>
            <th>Type</th>
            <th>Amount</th>
            <th>Date</th>
            <th>Status</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="payment in filteredPayments" :key="payment.id">
            <td class="transaction-id">
              <span class="id">#{{ payment.id }}</span>
              <span v-if="payment.stripe_payment_intent_id" class="stripe-id">
                Stripe: {{ payment.stripe_payment_intent_id.slice(-8) }}
              </span>
            </td>
            <td class="member-info">
              <div class="member-avatar">
                {{ getUserInitials(payment.user?.full_name) }}
              </div>
              <div class="member-details">
                <strong>{{ payment.user?.full_name || 'Unknown User' }}</strong>
                <span>{{ payment.user?.email || 'No email' }}</span>
              </div>
            </td>
            <td>
              <span class="payment-type" :class="getPaymentTypeClass(payment.payment_type)">
                {{ payment.payment_type }}
              </span>
            </td>
            <td class="amount">
              <strong>₦{{ formatMoney(payment.amount) }}</strong>
              <span class="currency">{{ payment.currency }}</span>
            </td>
            <td class="date">{{ formatDate(payment.created_at) }}</td>
            <td>
              <span class="status-badge" :class="payment.status">
                {{ payment.status }}
              </span>
            </td>
            <td class="actions">
              <button @click="viewPaymentDetails(payment)" class="btn-view" title="View Details">
                👁️
              </button>
              <button @click="refundPayment(payment)" 
                      :disabled="payment.status !== 'succeeded'"
                      class="btn-refund" title="Refund">
                💸
              </button>
            </td>
          </tr>
        </tbody>
      </table>

      <div v-if="filteredPayments.length === 0" class="no-payments">
        <p>No payments found matching your criteria.</p>
      </div>
    </div>

    <!-- Payment Details Modal -->
    <div v-if="selectedPayment" class="modal-overlay">
      <div class="modal">
        <div class="modal-header">
          <h3>Payment Details</h3>
          <button class="close-btn" @click="selectedPayment = null">×</button>
        </div>
        <div class="modal-body">
          <div class="payment-details">
            <div class="detail-group">
              <label>Transaction ID:</label>
              <span>#{{ selectedPayment.id }}</span>
            </div>
            <div class="detail-group" v-if="selectedPayment.stripe_payment_intent_id">
              <label>Stripe ID:</label>
              <span>{{ selectedPayment.stripe_payment_intent_id }}</span>
            </div>
            <div class="detail-group">
              <label>Member:</label>
              <span>{{ selectedPayment.user?.full_name || 'Unknown User' }}</span>
            </div>
            <div class="detail-group">
              <label>Email:</label>
              <span>{{ selectedPayment.user?.email || 'No email' }}</span>
            </div>
            <div class="detail-group">
              <label>Payment Type:</label>
              <span>{{ selectedPayment.payment_type }}</span>
            </div>
            <div class="detail-group">
              <label>Amount:</label>
              <span class="amount">₦{{ formatMoney(selectedPayment.amount) }}</span>
            </div>
            <div class="detail-group">
              <label>Currency:</label>
              <span>{{ selectedPayment.currency }}</span>
            </div>
            <div class="detail-group">
              <label>Status:</label>
              <span :class="['status', selectedPayment.status]">{{ selectedPayment.status }}</span>
            </div>
            <div class="detail-group">
              <label>Date:</label>
              <span>{{ formatDate(selectedPayment.created_at) }}</span>
            </div>
            <div class="detail-group" v-if="selectedPayment.project_id">
              <label>Project:</label>
              <span>{{ getProjectName(selectedPayment.project_id) }}</span>
            </div>
          </div>
        </div>
        <div class="modal-actions">
          <button @click="selectedPayment = null" class="btn-secondary">Close</button>
          <button v-if="selectedPayment.status === 'succeeded'" 
                  @click="refundPayment(selectedPayment)" 
                  class="btn-warning">
            Process Refund
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'

export default {
  name: 'PaymentsTab',
  props: {
    payments: {
      type: Array,
      default: () => []
    },
    projects: {
      type: Array,
      default: () => []
    }
  },
  emits: ['refresh-data'],
  setup(props, { emit }) {
    const searchQuery = ref('')
    const dateFilter = ref('all')
    const statusFilter = ref('all')
    const selectedPayment = ref(null)
    const filteredPayments = ref([])

    // Computed properties
    const totalRevenue = computed(() => {
      return props.payments
        .filter(p => p.status === 'succeeded')
        .reduce((sum, payment) => sum + payment.amount, 0)
    })

    const successfulPayments = computed(() => {
      return props.payments.filter(p => p.status === 'succeeded').length
    })

    const averageDonation = computed(() => {
      const successful = props.payments.filter(p => p.status === 'succeeded')
      return successful.length > 0 ? totalRevenue.value / successful.length : 0
    })

    const paymentTypesCount = computed(() => {
      const types = new Set(props.payments.map(p => p.payment_type))
      return types.size
    })

    const paymentTypeBreakdown = computed(() => {
      const breakdown = {}
      props.payments
        .filter(p => p.status === 'succeeded')
        .forEach(payment => {
          breakdown[payment.payment_type] = (breakdown[payment.payment_type] || 0) + payment.amount
        })
      return breakdown
    })

    // Methods
    const formatMoney = (amount) => {
      return new Intl.NumberFormat('en-NG').format(amount || 0)
    }

    const formatDate = (dateString) => {
      return new Date(dateString).toLocaleDateString('en-NG', {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
      })
    }

    const getPercentage = (amount) => {
      return totalRevenue.value > 0 ? (amount / totalRevenue.value) * 100 : 0
    }

    const getUserInitials = (fullName) => {
      if (!fullName) return 'U'
      return fullName
        .split(' ')
        .map(name => name[0])
        .join('')
        .toUpperCase()
        .slice(0, 2)
    }

    const getPaymentTypeClass = (type) => {
      const classes = {
        'Tithe': 'tithe',
        'Offering': 'offering',
        'Welfare': 'welfare',
        'Church Project': 'project'
      }
      return classes[type] || 'default'
    }

    const getProjectName = (projectId) => {
      const project = props.projects.find(p => p.id === projectId)
      return project ? project.name : 'Unknown Project'
    }

    const filterPayments = () => {
      let filtered = [...props.payments]

      // Date filtering
      const now = new Date()
      switch (dateFilter.value) {
        case 'today':
          filtered = filtered.filter(p => {
            const paymentDate = new Date(p.created_at)
            return paymentDate.toDateString() === now.toDateString()
          })
          break
        case 'week':
          const weekAgo = new Date(now.setDate(now.getDate() - 7))
          filtered = filtered.filter(p => new Date(p.created_at) >= weekAgo)
          break
        case 'month':
          const monthAgo = new Date(now.getFullYear(), now.getMonth() - 1, now.getDate())
          filtered = filtered.filter(p => new Date(p.created_at) >= monthAgo)
          break
        case 'year':
          const yearAgo = new Date(now.getFullYear() - 1, now.getMonth(), now.getDate())
          filtered = filtered.filter(p => new Date(p.created_at) >= yearAgo)
          break
      }

      // Status filtering
      if (statusFilter.value !== 'all') {
        filtered = filtered.filter(p => p.status === statusFilter.value)
      }

      // Search filtering
      if (searchQuery.value) {
        const query = searchQuery.value.toLowerCase()
        filtered = filtered.filter(p =>
          p.user?.full_name?.toLowerCase().includes(query) ||
          p.user?.email?.toLowerCase().includes(query) ||
          p.payment_type.toLowerCase().includes(query) ||
          p.id.toString().includes(query)
        )
      }

      // Sort by date (newest first)
      filtered.sort((a, b) => new Date(b.created_at) - new Date(a.created_at))

      filteredPayments.value = filtered
    }

    const viewPaymentDetails = (payment) => {
      selectedPayment.value = payment
    }

    const refundPayment = async (payment) => {
      if (!confirm(`Refund payment of ₦${formatMoney(payment.amount)} to ${payment.user?.full_name}?`)) {
        return
      }

      try {
        const token = localStorage.getItem('token')
        const response = await fetch(`/api/admin/payments/${payment.id}/refund`, {
          method: 'POST',
          headers: {
            'Authorization': `Bearer ${token}`
          }
        })

        if (response.ok) {
          alert('Refund processed successfully')
          emit('refresh-data')
        } else {
          alert('Failed to process refund')
        }
      } catch (error) {
        console.error('Error processing refund:', error)
        alert('Error processing refund')
      }
    }

    const exportPayments = () => {
      const csvContent = "data:text/csv;charset=utf-8," +
        "ID,Member,Email,Type,Amount,Currency,Status,Date,Stripe ID\n" +
        props.payments.map(payment => 
          `"${payment.id}","${payment.user?.full_name || 'Unknown'}","${payment.user?.email || ''}","${payment.payment_type}","${payment.amount}","${payment.currency}","${payment.status}","${payment.created_at}","${payment.stripe_payment_intent_id || ''}"`
        ).join("\n")
      
      const encodedUri = encodeURI(csvContent)
      const link = document.createElement("a")
      link.setAttribute("href", encodedUri)
      link.setAttribute("download", `church_payments_${new Date().toISOString().split('T')[0]}.csv`)
      document.body.appendChild(link)
      link.click()
    }

    onMounted(() => {
      filteredPayments.value = props.payments
    })

    return {
      searchQuery,
      dateFilter,
      statusFilter,
      selectedPayment,
      filteredPayments,
      totalRevenue,
      successfulPayments,
      averageDonation,
      paymentTypesCount,
      paymentTypeBreakdown,
      formatMoney,
      formatDate,
      getPercentage,
      getUserInitials,
      getPaymentTypeClass,
      getProjectName,
      filterPayments,
      viewPaymentDetails,
      refundPayment,
      exportPayments
    }
  }
}
</script>

<style scoped>
.payments-tab {
  display: flex;
  flex-direction: column;
  gap: 2rem;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
}

.section-header h2 {
  color: #2C3E50;
}

.header-controls {
  display: flex;
  gap: 1rem;
  align-items: center;
}

.date-filter select {
  padding: 0.75rem;
  border: 2px solid #E8E8E8;
  border-radius: 8px;
  font-size: 0.9rem;
  cursor: pointer;
}

.btn-secondary {
  background: white;
  color: #2C3E50;
  border: 2px solid #E8E8E8;
  padding: 0.75rem 1.5rem;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-secondary:hover {
  border-color: #FFD700;
  color: #FFD700;
}

/* Payment Statistics */
.payment-stats {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 1.5rem;
  margin-bottom: 2rem;
}

.stat-card {
  display: flex;
  align-items: center;
  padding: 1.5rem;
  background: white;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
  border-left: 4px solid;
}

.stat-card.total { border-left-color: #27AE60; }
.stat-card.success { border-left-color: #3498DB; }
.stat-card.average { border-left-color: #9B59B6; }
.stat-card.types { border-left-color: #FFD700; }

.stat-icon {
  font-size: 2.5rem;
  margin-right: 1rem;
}

.stat-info h3 {
  font-size: 1.5rem;
  margin-bottom: 0.25rem;
  color: #2C3E50;
}

.stat-info p {
  color: #7F8C8D;
  font-size: 0.9rem;
  margin: 0;
}

/* Payment Breakdown */
.payment-breakdown {
  background: white;
  padding: 1.5rem;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
  margin-bottom: 2rem;
}

.payment-breakdown h3 {
  color: #2C3E50;
  margin-bottom: 1.5rem;
}

.breakdown-chart {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.breakdown-item {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.type-info {
  display: flex;
  justify-content: space-between;
  min-width: 200px;
}

.type-name {
  font-weight: 600;
  color: #2C3E50;
}

.type-amount {
  color: #FFD700;
  font-weight: bold;
}

.progress-bar {
  flex: 1;
  height: 8px;
  background: #ECF0F1;
  border-radius: 4px;
  overflow: hidden;
}

.progress-fill {
  height: 100%;
  background: linear-gradient(45deg, #FFD700, #FBC02D);
  border-radius: 4px;
  transition: width 0.3s ease;
}

.type-percentage {
  min-width: 50px;
  text-align: right;
  color: #7F8C8D;
  font-size: 0.9rem;
}

/* Payments Table */
.payments-table-container {
  background: white;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
  overflow: hidden;
}

.table-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1.5rem;
  border-bottom: 1px solid #E8E8E8;
}

.table-header h3 {
  color: #2C3E50;
  margin: 0;
}

.table-controls {
  display: flex;
  gap: 1rem;
  align-items: center;
}

.search-input {
  padding: 0.75rem;
  border: 2px solid #E8E8E8;
  border-radius: 8px;
  width: 200px;
  font-size: 0.9rem;
}

.status-filter {
  padding: 0.75rem;
  border: 2px solid #E8E8E8;
  border-radius: 8px;
  font-size: 0.9rem;
  cursor: pointer;
}

.payments-table {
  width: 100%;
  border-collapse: collapse;
}

.payments-table th {
  background: #f8f9fa;
  padding: 1rem;
  text-align: left;
  font-weight: 600;
  color: #2C3E50;
  border-bottom: 1px solid #E8E8E8;
}

.payments-table td {
  padding: 1rem;
  border-bottom: 1px solid #f0f0f0;
}

.payments-table tr:last-child td {
  border-bottom: none;
}

.transaction-id {
  display: flex;
  flex-direction: column;
  gap: 0.25rem;
}

.id {
  font-weight: 600;
  color: #2C3E50;
}

.stripe-id {
  font-size: 0.8rem;
  color: #7F8C8D;
}

.member-info {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.member-avatar {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  background: #FFD700;
  color: #2C3E50;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: bold;
  font-size: 0.8rem;
}

.member-details {
  display: flex;
  flex-direction: column;
}

.member-details strong {
  color: #2C3E50;
  margin-bottom: 0.25rem;
}

.member-details span {
  color: #7F8C8D;
  font-size: 0.8rem;
}

.payment-type {
  padding: 0.5rem 1rem;
  border-radius: 20px;
  font-size: 0.8rem;
  font-weight: 600;
}

.payment-type.tithe {
  background: #D4EDDA;
  color: #155724;
}

.payment-type.offering {
  background: #CCE7FF;
  color: #004085;
}

.payment-type.welfare {
  background: #FFEAA7;
  color: #856404;
}

.payment-type.project {
  background: #E8D7F7;
  color: #4B0082;
}

.payment-type.default {
  background: #F8F9FA;
  color: #6C757D;
}

.amount {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
}

.amount strong {
  color: #27AE60;
  font-size: 1.1rem;
}

.currency {
  color: #7F8C8D;
  font-size: 0.8rem;
}

.date {
  color: #34495E;
  font-size: 0.9rem;
}

.status-badge {
  padding: 0.5rem 1rem;
  border-radius: 20px;
  font-size: 0.8rem;
  font-weight: 600;
  text-transform: capitalize;
}

.status-badge.succeeded {
  background: #D4EDDA;
  color: #155724;
}

.status-badge.pending {
  background: #FFF3CD;
  color: #856404;
}

.status-badge.failed {
  background: #F8D7DA;
  color: #721C24;
}

.actions {
  display: flex;
  gap: 0.5rem;
}

.actions button {
  background: none;
  border: none;
  padding: 0.5rem;
  border-radius: 4px;
  cursor: pointer;
  transition: background 0.3s ease;
}

.btn-view:hover {
  background: rgba(52, 152, 219, 0.1);
}

.btn-refund:hover:not(:disabled) {
  background: rgba(255, 193, 7, 0.1);
}

.btn-refund:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.no-payments {
  text-align: center;
  padding: 3rem;
  color: #7F8C8D;
}

/* Modal Styles */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0,0,0,0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  padding: 2rem;
}

.modal {
  background: white;
  border-radius: 12px;
  width: 90%;
  max-width: 600px;
  max-height: 90vh;
  overflow-y: auto;
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1.5rem;
  border-bottom: 1px solid #E8E8E8;
}

.modal-header h3 {
  color: #2C3E50;
  margin: 0;
}

.close-btn {
  background: none;
  border: none;
  font-size: 1.5rem;
  cursor: pointer;
  color: #7F8C8D;
}

.modal-body {
  padding: 1.5rem;
}

.payment-details {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.detail-group {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0.75rem 0;
  border-bottom: 1px solid #f0f0f0;
}

.detail-group:last-child {
  border-bottom: none;
}

.detail-group label {
  font-weight: 600;
  color: #2C3E50;
  min-width: 120px;
}

.detail-group span {
  color: #34495E;
}

.detail-group .amount {
  color: #27AE60;
  font-weight: bold;
  font-size: 1.1rem;
}

.detail-group .status {
  padding: 0.25rem 0.75rem;
  border-radius: 12px;
  font-size: 0.8rem;
  font-weight: 600;
}

.status.succeeded {
  background: #D4EDDA;
  color: #155724;
}

.status.pending {
  background: #FFF3CD;
  color: #856404;
}

.status.failed {
  background: #F8D7DA;
  color: #721C24;
}

.modal-actions {
  display: flex;
  gap: 1rem;
  justify-content: flex-end;
  padding: 1.5rem;
  border-top: 1px solid #E8E8E8;
}

.btn-warning {
  background: #FFD700;
  color: #2C3E50;
  border: none;
  padding: 0.75rem 1.5rem;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-warning:hover {
  background: #FBC02D;
  transform: translateY(-2px);
}

@media (max-width: 768px) {
  .section-header {
    flex-direction: column;
    gap: 1rem;
    align-items: flex-start;
  }
  
  .header-controls {
    width: 100%;
    justify-content: space-between;
  }
  
  .payment-stats {
    grid-template-columns: 1fr 1fr;
  }
  
  .table-header {
    flex-direction: column;
    gap: 1rem;
    align-items: flex-start;
  }
  
  .table-controls {
    width: 100%;
    justify-content: space-between;
  }
  
  .search-input {
    width: 150px;
  }
  
  .payments-table {
    font-size: 0.8rem;
  }
  
  .member-info {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.5rem;
  }
  
  .actions {
    flex-direction: column;
  }
  
  .breakdown-item {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.5rem;
  }
  
  .type-info {
    min-width: auto;
    width: 100%;
  }
  
  .progress-bar {
    width: 100%;
  }
  
  .modal-actions {
    flex-direction: column;
  }
}
</style>