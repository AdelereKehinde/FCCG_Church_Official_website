<template>
  <div class="transactions-page">
    <div class="container">
      <div class="page-header">
        <h1>Giving History</h1>
        <p>Track your contributions and financial stewardship</p>
      </div>

      <!-- Summary Cards -->
      <div class="summary-cards">
        <div class="summary-card total">
          <div class="card-icon">💰</div>
          <div class="card-content">
            <h3>Total Given</h3>
            <div class="amount">₦{{ formatMoney(totalGiven) }}</div>
          </div>
        </div>
        
        <div class="summary-card tithe">
          <div class="card-icon">⚡</div>
          <div class="card-content">
            <h3>Tithe</h3>
            <div class="amount">₦{{ formatMoney(titheTotal) }}</div>
          </div>
        </div>
        
        <div class="summary-card offering">
          <div class="card-icon">🎁</div>
          <div class="card-content">
            <h3>Offering</h3>
            <div class="amount">₦{{ formatMoney(offeringTotal) }}</div>
          </div>
        </div>
        
        <div class="summary-card projects">
          <div class="card-icon">🏗️</div>
          <div class="card-content">
            <h3>Projects</h3>
            <div class="amount">₦{{ formatMoney(projectsTotal) }}</div>
          </div>
        </div>
      </div>

      <!-- Filters and Controls -->
      <div class="controls-section">
        <div class="filters">
          <div class="filter-group">
            <label>Filter by Type:</label>
            <select v-model="filters.type" class="filter-select">
              <option value="all">All Types</option>
              <option value="Tithe">Tithe</option>
              <option value="Offering">Offering</option>
              <option value="Welfare">Welfare</option>
              <option value="Church Project">Church Project</option>
            </select>
          </div>
          
          <div class="filter-group">
            <label>Date Range:</label>
            <select v-model="filters.period" class="filter-select">
              <option value="all">All Time</option>
              <option value="month">This Month</option>
              <option value="quarter">This Quarter</option>
              <option value="year">This Year</option>
            </select>
          </div>
        </div>
        
        <div class="actions">
          <button @click="exportStatement" class="btn-secondary">
            📄 Export Statement
          </button>
          <button @click="goToGive" class="btn-primary">
            💰 Give Again
          </button>
        </div>
      </div>

      <!-- Transactions Table -->
      <div class="transactions-section">
        <div class="section-header">
          <h2>Transaction History</h2>
          <div class="result-count">
            {{ filteredTransactions.length }} transactions found
          </div>
        </div>

        <div class="transactions-table">
          <div class="table-header">
            <div class="col date">Date</div>
            <div class="col type">Type</div>
            <div class="col project">Project</div>
            <div class="col amount">Amount</div>
            <div class="col status">Status</div>
            <div class="col actions">Receipt</div>
          </div>
          
          <div class="table-body">
            <div v-for="transaction in filteredTransactions" :key="transaction.id" 
                 class="table-row">
              <div class="col date">
                <div class="date-main">{{ formatDate(transaction.created_at) }}</div>
                <div class="date-time">{{ formatTime(transaction.created_at) }}</div>
              </div>
              
              <div class="col type">
                <span class="type-badge" :class="getTypeClass(transaction.payment_type)">
                  {{ transaction.payment_type }}
                </span>
              </div>
              
              <div class="col project">
                {{ transaction.project_name || 'General Fund' }}
              </div>
              
              <div class="col amount">
                <div class="amount-main">₦{{ formatMoney(transaction.amount) }}</div>
                <div class="amount-note" v-if="transaction.currency !== 'NGN'">
                  {{ transaction.currency }}
                </div>
              </div>
              
              <div class="col status">
                <span class="status-badge" :class="transaction.status">
                  {{ transaction.status }}
                </span>
              </div>
              
              <div class="col actions">
                <button @click="downloadReceipt(transaction)" class="receipt-btn">
                  📥 Receipt
                </button>
              </div>
            </div>
            
            <div v-if="filteredTransactions.length === 0" class="empty-state">
              <div class="empty-icon">💳</div>
              <h3>No transactions found</h3>
              <p>Your giving history will appear here</p>
              <button @click="goToGive" class="btn-primary">Make Your First Gift</button>
            </div>
          </div>
        </div>

        <!-- Pagination -->
        <div class="pagination" v-if="filteredTransactions.length > 0">
          <button @click="previousPage" :disabled="currentPage === 1" class="page-btn">
            ‹ Previous
          </button>
          <span class="page-info">
            Page {{ currentPage }} of {{ totalPages }}
          </span>
          <button @click="nextPage" :disabled="currentPage === totalPages" class="page-btn">
            Next ›
          </button>
        </div>
      </div>

      <!-- Giving Insights -->
      <div class="insights-section">
        <h2>Giving Insights</h2>
        <div class="insights-grid">
          <div class="insight-card">
            <h3>Monthly Average</h3>
            <div class="insight-value">₦{{ formatMoney(monthlyAverage) }}</div>
            <p>Your average monthly giving</p>
          </div>
          
          <div class="insight-card">
            <h3>Last Gift</h3>
            <div class="insight-value">{{ daysSinceLastGift }} days ago</div>
            <p>Since your last contribution</p>
          </div>
          
          <div class="insight-card">
            <h3>Favorite Category</h3>
            <div class="insight-value">{{ favoriteCategory }}</div>
            <p>Your most frequent giving type</p>
          </div>
          
          <div class="insight-card">
            <h3>Year-to-Date</h3>
            <div class="insight-value">₦{{ formatMoney(yearToDate) }}</div>
            <p>Total given this year</p>
          </div>
        </div>
      </div>

      <!-- Tax Statement Section -->
      <div class="tax-section">
        <div class="section-card">
          <h2>Annual Giving Statement</h2>
          <p>Download your official giving statement for tax purposes</p>
          <div class="tax-actions">
            <button @click="downloadTaxStatement(2024)" class="btn-primary">
              📊 2024 Statement
            </button>
            <button @click="downloadTaxStatement(2023)" class="btn-secondary">
              📊 2023 Statement
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Receipt Modal -->
    <div v-if="selectedReceipt" class="receipt-modal">
      <div class="modal-content">
        <div class="modal-header">
          <h2>Payment Receipt</h2>
          <button @click="selectedReceipt = null" class="close-btn">×</button>
        </div>
        <div class="modal-body">
          <div class="receipt">
            <div class="receipt-header">
              <div class="church-logo">⚡</div>
              <div class="church-info">
                <h3>The Fear of God Gospel Church</h3>
                <p>Ilogbo Ota, Ogun State</p>
                <p>08082133527 | 08029566341</p>
              </div>
            </div>
            
            <div class="receipt-body">
              <div class="receipt-row">
                <span>Receipt No:</span>
                <span>FGC-{{ selectedReceipt.id.toString().padStart(6, '0') }}</span>
              </div>
              <div class="receipt-row">
                <span>Date:</span>
                <span>{{ formatReceiptDate(selectedReceipt.created_at) }}</span>
              </div>
              <div class="receipt-row">
                <span>Time:</span>
                <span>{{ formatTime(selectedReceipt.created_at) }}</span>
              </div>
              <div class="receipt-row">
                <span>Payment Type:</span>
                <span>{{ selectedReceipt.payment_type }}</span>
              </div>
              <div class="receipt-row">
                <span>Project:</span>
                <span>{{ selectedReceipt.project_name || 'General Fund' }}</span>
              </div>
              <div class="receipt-row">
                <span>Amount:</span>
                <span class="receipt-amount">₦{{ formatMoney(selectedReceipt.amount) }}</span>
              </div>
              <div class="receipt-row">
                <span>Status:</span>
                <span class="status-success">Completed</span>
              </div>
              <div class="receipt-row">
                <span>Transaction ID:</span>
                <span class="transaction-id">{{ selectedReceipt.stripe_payment_intent_id || 'N/A' }}</span>
              </div>
            </div>
            
            <div class="receipt-footer">
              <p>Thank you for your generous support of God's work</p>
              <p>"Each of you should give what you have decided in your heart to give, not reluctantly or under compulsion, for God loves a cheerful giver." - 2 Corinthians 9:7</p>
            </div>
          </div>
        </div>
        <div class="modal-actions">
          <button @click="printReceipt" class="btn-primary">🖨️ Print Receipt</button>
          <button @click="downloadReceiptPDF(selectedReceipt)" class="btn-secondary">📥 Download PDF</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'

export default {
  name: 'TransactionsPage',
  setup() {
    const router = useRouter()
    const transactions = ref([])
    const filters = ref({
      type: 'all',
      period: 'all'
    })
    const currentPage = ref(1)
    const pageSize = 10
    const selectedReceipt = ref(null)

    // Sample transaction data
    const sampleTransactions = [
      {
        id: 1,
        payment_type: 'Tithe',
        amount: 15000,
        currency: 'NGN',
        status: 'succeeded',
        created_at: new Date('2024-01-21'),
        project_name: null,
        stripe_payment_intent_id: 'pi_3OEaJt2E5J4g4g4g4g4g4g4g'
      },
      {
        id: 2,
        payment_type: 'Offering',
        amount: 5000,
        currency: 'NGN',
        status: 'succeeded',
        created_at: new Date('2024-01-14'),
        project_name: null,
        stripe_payment_intent_id: 'pi_3OEaJt2E5J4g4g4g4g4g4g4h'
      },
      {
        id: 3,
        payment_type: 'Church Project',
        amount: 25000,
        currency: 'NGN',
        status: 'succeeded',
        created_at: new Date('2024-01-07'),
        project_name: 'Building Fund',
        stripe_payment_intent_id: 'pi_3OEaJt2E5J4g4g4g4g4g4g4i'
      },
      {
        id: 4,
        payment_type: 'Welfare',
        amount: 10000,
        currency: 'NGN',
        status: 'succeeded',
        created_at: new Date('2024-01-01'),
        project_name: 'Member Support',
        stripe_payment_intent_id: 'pi_3OEaJt2E5J4g4g4g4g4g4g4j'
      },
      {
        id: 5,
        payment_type: 'Tithe',
        amount: 15000,
        currency: 'NGN',
        status: 'succeeded',
        created_at: new Date('2023-12-24'),
        project_name: null,
        stripe_payment_intent_id: 'pi_3OEaJt2E5J4g4g4g4g4g4g4k'
      }
    ]

    // Computed properties
    const filteredTransactions = computed(() => {
      let filtered = transactions.value

      // Filter by type
      if (filters.value.type !== 'all') {
        filtered = filtered.filter(t => t.payment_type === filters.value.type)
      }

      // Filter by period
      if (filters.value.period !== 'all') {
        const now = new Date()
        let startDate

        switch (filters.value.period) {
          case 'month':
            startDate = new Date(now.getFullYear(), now.getMonth(), 1)
            break
          case 'quarter':
            const quarter = Math.floor(now.getMonth() / 3)
            startDate = new Date(now.getFullYear(), quarter * 3, 1)
            break
          case 'year':
            startDate = new Date(now.getFullYear(), 0, 1)
            break
        }

        filtered = filtered.filter(t => new Date(t.created_at) >= startDate)
      }

      return filtered
    })

    const paginatedTransactions = computed(() => {
      const start = (currentPage.value - 1) * pageSize
      return filteredTransactions.value.slice(start, start + pageSize)
    })

    const totalPages = computed(() => {
      return Math.ceil(filteredTransactions.value.length / pageSize)
    })

    const totalGiven = computed(() => {
      return transactions.value.reduce((sum, t) => sum + t.amount, 0)
    })

    const titheTotal = computed(() => {
      return transactions.value
        .filter(t => t.payment_type === 'Tithe')
        .reduce((sum, t) => sum + t.amount, 0)
    })

    const offeringTotal = computed(() => {
      return transactions.value
        .filter(t => t.payment_type === 'Offering')
        .reduce((sum, t) => sum + t.amount, 0)
    })

    const projectsTotal = computed(() => {
      return transactions.value
        .filter(t => t.payment_type === 'Church Project')
        .reduce((sum, t) => sum + t.amount, 0)
    })

    const monthlyAverage = computed(() => {
      const monthlyTotals = {}
      transactions.value.forEach(t => {
        const date = new Date(t.created_at)
        const monthKey = `${date.getFullYear()}-${date.getMonth()}`
        monthlyTotals[monthKey] = (monthlyTotals[monthKey] || 0) + t.amount
      })
      
      const months = Object.keys(monthlyTotals).length || 1
      return totalGiven.value / months
    })

    const daysSinceLastGift = computed(() => {
      if (transactions.value.length === 0) return 'N/A'
      
      const lastTransaction = transactions.value[0]
      const lastDate = new Date(lastTransaction.created_at)
      const today = new Date()
      const diffTime = Math.abs(today - lastDate)
      return Math.ceil(diffTime / (1000 * 60 * 60 * 24))
    })

    const favoriteCategory = computed(() => {
      if (transactions.value.length === 0) return 'N/A'
      
      const categoryCount = {}
      transactions.value.forEach(t => {
        categoryCount[t.payment_type] = (categoryCount[t.payment_type] || 0) + 1
      })
      
      return Object.keys(categoryCount).reduce((a, b) => 
        categoryCount[a] > categoryCount[b] ? a : b
      )
    })

    const yearToDate = computed(() => {
      const currentYear = new Date().getFullYear()
      return transactions.value
        .filter(t => new Date(t.created_at).getFullYear() === currentYear)
        .reduce((sum, t) => sum + t.amount, 0)
    })

    // Methods
    const formatMoney = (amount) => {
      return new Intl.NumberFormat('en-NG').format(amount)
    }

    const formatDate = (date) => {
      return new Date(date).toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric'
      })
    }

    const formatTime = (date) => {
      return new Date(date).toLocaleTimeString('en-US', {
        hour: '2-digit',
        minute: '2-digit',
        hour12: true
      })
    }

    const formatReceiptDate = (date) => {
      return new Date(date).toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'long',
        day: 'numeric'
      })
    }

    const getTypeClass = (type) => {
      const classes = {
        'Tithe': 'tithe',
        'Offering': 'offering',
        'Welfare': 'welfare',
        'Church Project': 'project'
      }
      return classes[type] || 'default'
    }

    const goToGive = () => {
      router.push('/give')
    }

    const exportStatement = () => {
      alert('Export feature coming soon!')
    }

    const downloadReceipt = (transaction) => {
      selectedReceipt.value = transaction
    }

    const downloadReceiptPDF = (transaction) => {
      alert(`Downloading PDF receipt for transaction ${transaction.id}`)
    }

    const printReceipt = () => {
      window.print()
    }

    const downloadTaxStatement = (year) => {
      alert(`Downloading ${year} tax statement`)
    }

    const previousPage = () => {
      if (currentPage.value > 1) {
        currentPage.value--
      }
    }

    const nextPage = () => {
      if (currentPage.value < totalPages.value) {
        currentPage.value++
      }
    }

    // Fetch data
    const fetchTransactions = async () => {
      // Simulate API call
      setTimeout(() => {
        transactions.value = sampleTransactions
      }, 500)
    }

    onMounted(() => {
      fetchTransactions()
    })

    return {
      transactions: paginatedTransactions,
      filteredTransactions,
      filters,
      currentPage,
      totalPages,
      selectedReceipt,
      totalGiven,
      titheTotal,
      offeringTotal,
      projectsTotal,
      monthlyAverage,
      daysSinceLastGift,
      favoriteCategory,
      yearToDate,
      formatMoney,
      formatDate,
      formatTime,
      formatReceiptDate,
      getTypeClass,
      goToGive,
      exportStatement,
      downloadReceipt,
      downloadReceiptPDF,
      printReceipt,
      downloadTaxStatement,
      previousPage,
      nextPage
    }
  }
}
</script>

<style scoped>
.transactions-page {
  min-height: 100vh;
  background: #f8f9fa;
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

/* Summary Cards */
.summary-cards {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1.5rem;
  margin-bottom: 2rem;
}

.summary-card {
  background: white;
  padding: 2rem;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
  display: flex;
  align-items: center;
  gap: 1.5rem;
  transition: transform 0.3s ease;
}

.summary-card:hover {
  transform: translateY(-5px);
}

.summary-card.total {
  border-left: 4px solid #FFD700;
}

.summary-card.tithe {
  border-left: 4px solid #3498DB;
}

.summary-card.offering {
  border-left: 4px solid #27AE60;
}

.summary-card.projects {
  border-left: 4px solid #9B59B6;
}

.card-icon {
  font-size: 3rem;
  background: #f8f9fa;
  padding: 1rem;
  border-radius: 12px;
  min-width: 80px;
  height: 80px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.card-content h3 {
  color: #7F8C8D;
  font-size: 0.9rem;
  margin-bottom: 0.5rem;
  text-transform: uppercase;
  letter-spacing: 1px;
}

.amount {
  color: #2C3E50;
  font-size: 1.8rem;
  font-weight: bold;
}

/* Controls Section */
.controls-section {
  background: white;
  padding: 1.5rem;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
  margin-bottom: 2rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 1rem;
}

.filters {
  display: flex;
  gap: 2rem;
  align-items: center;
  flex-wrap: wrap;
}

.filter-group {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.filter-group label {
  color: #2C3E50;
  font-weight: 600;
  white-space: nowrap;
}

.filter-select {
  padding: 0.5rem 1rem;
  border: 2px solid #E8E8E8;
  border-radius: 6px;
  background: white;
  cursor: pointer;
  min-width: 150px;
}

.actions {
  display: flex;
  gap: 1rem;
}

.btn-primary {
  background: linear-gradient(45deg, #FFD700, #FBC02D);
  color: #2C3E50;
  border: none;
  padding: 0.75rem 1.5rem;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(255,215,0,0.3);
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

/* Transactions Section */
.transactions-section {
  background: white;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
  margin-bottom: 3rem;
  overflow: hidden;
}

.section-header {
  padding: 1.5rem;
  border-bottom: 1px solid #E8E8E8;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.section-header h2 {
  color: #2C3E50;
  margin: 0;
}

.result-count {
  color: #7F8C8D;
  font-size: 0.9rem;
}

/* Transactions Table */
.transactions-table {
  width: 100%;
}

.table-header {
  display: grid;
  grid-template-columns: 1fr 1fr 1fr 1fr 1fr 0.5fr;
  gap: 1rem;
  padding: 1rem 1.5rem;
  background: #f8f9fa;
  font-weight: 600;
  color: #2C3E50;
  border-bottom: 1px solid #E8E8E8;
}

.table-body {
  min-height: 200px;
}

.table-row {
  display: grid;
  grid-template-columns: 1fr 1fr 1fr 1fr 1fr 0.5fr;
  gap: 1rem;
  padding: 1rem 1.5rem;
  border-bottom: 1px solid #f0f0f0;
  transition: background 0.3s ease;
}

.table-row:hover {
  background: #f8f9fa;
}

.col {
  display: flex;
  align-items: center;
}

.date-main {
  font-weight: 600;
  color: #2C3E50;
}

.date-time {
  color: #7F8C8D;
  font-size: 0.8rem;
  margin-top: 0.25rem;
}

.type-badge {
  padding: 0.25rem 0.75rem;
  border-radius: 12px;
  font-size: 0.8rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.type-badge.tithe {
  background: #E3F2FD;
  color: #1976D2;
}

.type-badge.offering {
  background: #E8F5E8;
  color: #2E7D32;
}

.type-badge.welfare {
  background: #FFF3E0;
  color: #EF6C00;
}

.type-badge.project {
  background: #F3E5F5;
  color: #7B1FA2;
}

.type-badge.default {
  background: #f0f0f0;
  color: #666;
}

.amount-main {
  font-weight: bold;
  color: #2C3E50;
  font-size: 1.1rem;
}

.amount-note {
  color: #7F8C8D;
  font-size: 0.8rem;
  margin-top: 0.25rem;
}

.status-badge {
  padding: 0.25rem 0.75rem;
  border-radius: 12px;
  font-size: 0.8rem;
  font-weight: 600;
  text-transform: uppercase;
}

.status-badge.succeeded {
  background: #E8F5E8;
  color: #2E7D32;
}

.status-badge.pending {
  background: #FFF3E0;
  color: #EF6C00;
}

.status-badge.failed {
  background: #FFEBEE;
  color: #C62828;
}

.receipt-btn {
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

.receipt-btn:hover {
  transform: translateY(-1px);
  box-shadow: 0 2px 8px rgba(255,215,0,0.3);
}

.empty-state {
  text-align: center;
  padding: 3rem 2rem;
  color: #7F8C8D;
  grid-column: 1 / -1;
}

.empty-icon {
  font-size: 4rem;
  margin-bottom: 1rem;
}

.empty-state h3 {
  color: #2C3E50;
  margin-bottom: 0.5rem;
}

/* Pagination */
.pagination {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 1rem;
  padding: 1.5rem;
  border-top: 1px solid #E8E8E8;
}

.page-btn {
  background: white;
  border: 2px solid #E8E8E8;
  padding: 0.5rem 1rem;
  border-radius: 6px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.page-btn:hover:not(:disabled) {
  border-color: #FFD700;
  color: #FFD700;
}

.page-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.page-info {
  color: #7F8C8D;
  font-weight: 600;
}

/* Insights Section */
.insights-section {
  margin-bottom: 3rem;
}

.insights-section h2 {
  text-align: center;
  color: #2C3E50;
  margin-bottom: 2rem;
}

.insights-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1.5rem;
}

.insight-card {
  background: white;
  padding: 2rem;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
  text-align: center;
  transition: transform 0.3s ease;
}

.insight-card:hover {
  transform: translateY(-5px);
}

.insight-card h3 {
  color: #7F8C8D;
  font-size: 0.9rem;
  margin-bottom: 1rem;
  text-transform: uppercase;
  letter-spacing: 1px;
}

.insight-value {
  color: #2C3E50;
  font-size: 1.5rem;
  font-weight: bold;
  margin-bottom: 0.5rem;
}

.insight-card p {
  color: #34495E;
  font-size: 0.9rem;
}

/* Tax Section */
.tax-section {
  margin-bottom: 3rem;
}

.section-card {
  background: white;
  padding: 2rem;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
  text-align: center;
}

.section-card h2 {
  color: #2C3E50;
  margin-bottom: 0.5rem;
}

.section-card p {
  color: #7F8C8D;
  margin-bottom: 1.5rem;
}

.tax-actions {
  display: flex;
  gap: 1rem;
  justify-content: center;
  flex-wrap: wrap;
}

/* Receipt Modal */
.receipt-modal {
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

.receipt-modal .modal-content {
  background: white;
  border-radius: 12px;
  width: 100%;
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

.modal-header h2 {
  color: #2C3E50;
  margin: 0;
}

.close-btn {
  background: none;
  border: none;
  font-size: 2rem;
  color: #7F8C8D;
  cursor: pointer;
}

.modal-body {
  padding: 1.5rem;
}

.receipt {
  border: 2px solid #E8E8E8;
  border-radius: 8px;
  overflow: hidden;
}

.receipt-header {
  background: linear-gradient(135deg, #2C3E50 0%, #34495E 100%);
  color: white;
  padding: 2rem;
  text-align: center;
}

.church-logo {
  font-size: 3rem;
  margin-bottom: 1rem;
}

.church-info h3 {
  color: #FFD700;
  margin-bottom: 0.5rem;
}

.church-info p {
  color: #BDC3C7;
  margin-bottom: 0.25rem;
}

.receipt-body {
  padding: 2rem;
}

.receipt-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0.75rem 0;
  border-bottom: 1px solid #f0f0f0;
}

.receipt-row:last-child {
  border-bottom: none;
}

.receipt-amount {
  font-weight: bold;
  color: #FFD700;
  font-size: 1.2rem;
}

.status-success {
  color: #27AE60;
  font-weight: 600;
}

.transaction-id {
  font-family: monospace;
  font-size: 0.8rem;
  color: #7F8C8D;
}

.receipt-footer {
  background: #f8f9fa;
  padding: 1.5rem;
  text-align: center;
  border-top: 1px solid #E8E8E8;
}

.receipt-footer p {
  color: #34495E;
  margin-bottom: 0.5rem;
  font-style: italic;
}

.receipt-footer p:last-child {
  margin-bottom: 0;
}

.modal-actions {
  display: flex;
  gap: 1rem;
  justify-content: center;
  padding: 1.5rem;
  border-top: 1px solid #E8E8E8;
}

@media (max-width: 768px) {
  .controls-section {
    flex-direction: column;
    align-items: stretch;
  }
  
  .filters {
    flex-direction: column;
    align-items: stretch;
    gap: 1rem;
  }
  
  .filter-group {
    flex-direction: column;
    align-items: stretch;
    gap: 0.5rem;
  }
  
  .table-header,
  .table-row {
    grid-template-columns: 1fr;
    gap: 0.5rem;
  }
  
  .col {
    justify-content: space-between;
  }
  
  .col::before {
    content: attr(data-label);
    font-weight: 600;
    color: #2C3E50;
  }
  
  .table-header {
    display: none;
  }
  
  .tax-actions {
    flex-direction: column;
  }
  
  .modal-actions {
    flex-direction: column;
  }
  
  .summary-cards {
    grid-template-columns: 1fr;
  }
  
  .insights-grid {
    grid-template-columns: 1fr;
  }
}
</style>