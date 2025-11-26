<template>
  <div class="overview-tab">
    <div class="stats-grid">
      <div class="stat-card primary">
        <div class="stat-icon">👥</div>
        <div class="stat-info">
          <h3>{{ stats.total_users }}</h3>
          <p>Total Members</p>
        </div>
      </div>
      <div class="stat-card success">
        <div class="stat-icon">💰</div>
        <div class="stat-info">
          <h3>₦{{ formatMoney(stats.total_donations) }}</h3>
          <p>Total Donations</p>
        </div>
      </div>
      <div class="stat-card warning">
        <div class="stat-icon">⚡</div>
        <div class="stat-info">
          <h3>{{ stats.total_sermons }}</h3>
          <p>Sermons</p>
        </div>
      </div>
      <div class="stat-card info">
        <div class="stat-icon">📅</div>
        <div class="stat-info">
          <h3>{{ stats.total_events }}</h3>
          <p>Events</p>
        </div>
      </div>
    </div>

    <div class="charts-grid">
      <div class="chart-card">
        <h3>Donation Breakdown</h3>
        <div class="donation-breakdown">
          <div v-for="(amount, type) in stats.payment_breakdown" :key="type" 
               class="breakdown-item">
            <span class="type">{{ type }}</span>
            <span class="amount">₦{{ formatMoney(amount) }}</span>
            <div class="progress-bar">
              <div class="progress-fill" :style="{width: getPercentage(amount) + '%'}"></div>
            </div>
          </div>
        </div>
      </div>

      <div class="chart-card">
        <h3>Quick Actions</h3>
        <div class="quick-actions">
          <button class="action-btn" @click="$emit('set-active-tab', 'announcements')">
            <span>📢</span>
            <span>Make Announcement</span>
          </button>
          <button class="action-btn" @click="$emit('set-active-tab', 'sermons')">
            <span>⚡</span>
            <span>Add Sermon</span>
          </button>
          <button class="action-btn" @click="$emit('set-active-tab', 'events')">
            <span>📅</span>
            <span>Create Event</span>
          </button>
          <button class="action-btn" @click="$emit('set-active-tab', 'projects')">
            <span>🏗️</span>
            <span>New Project</span>
          </button>
        </div>
      </div>
    </div>

    <!-- Recent Activity -->
    <div class="recent-activity">
      <h3>Recent Activity</h3>
      <div class="activity-list">
        <div v-for="activity in recentActivities" :key="activity.id" class="activity-item">
          <div class="activity-icon">{{ activity.icon }}</div>
          <div class="activity-content">
            <p>{{ activity.message }}</p>
            <span class="activity-time">{{ activity.time }}</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed } from 'vue'

export default {
  name: 'OverviewTab',
  props: {
    stats: {
      type: Object,
      default: () => ({})
    }
  },
  emits: ['set-active-tab'],
  setup(props) {
    const formatMoney = (amount) => {
      return new Intl.NumberFormat('en-NG').format(amount || 0)
    }

    const getPercentage = (amount) => {
      const total = props.stats.total_donations
      return total > 0 ? (amount / total) * 100 : 0
    }

    const recentActivities = ref([
      { id: 1, icon: '💰', message: 'New donation received - ₦5,000', time: '5 min ago' },
      { id: 2, icon: '👥', message: 'New member registered - John Doe', time: '1 hour ago' },
      { id: 3, icon: '📢', message: 'New announcement published', time: '2 hours ago' },
      { id: 4, icon: '⚡', message: 'Sermon uploaded - Sunday Service', time: '1 day ago' }
    ])

    return {
      formatMoney,
      getPercentage,
      recentActivities
    }
  }
}
</script>

<style scoped>
.overview-tab {
  display: flex;
  flex-direction: column;
  gap: 2rem;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 1.5rem;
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

.stat-card.primary { border-left-color: #3498DB; }
.stat-card.success { border-left-color: #27AE60; }
.stat-card.warning { border-left-color: #FFD700; }
.stat-card.info { border-left-color: #9B59B6; }

.stat-icon {
  font-size: 2.5rem;
  margin-right: 1rem;
}

.stat-info h3 {
  font-size: 2rem;
  margin-bottom: 0.25rem;
  color: #2C3E50;
}

.stat-info p {
  color: #7F8C8D;
  font-size: 0.9rem;
}

.charts-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2rem;
}

.chart-card {
  background: white;
  padding: 1.5rem;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
}

.chart-card h3 {
  margin-bottom: 1.5rem;
  color: #2C3E50;
}

.donation-breakdown {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.breakdown-item {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.type {
  min-width: 100px;
  font-weight: 600;
  color: #2C3E50;
}

.amount {
  min-width: 100px;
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

.quick-actions {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem;
}

.action-btn {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 1.5rem;
  background: #f8f9fa;
  border: 2px dashed #BDC3C7;
  border-radius: 12px;
  cursor: pointer;
  transition: all 0.3s ease;
  gap: 0.5rem;
}

.action-btn:hover {
  border-color: #FFD700;
  background: rgba(255,215,0,0.1);
}

.action-btn span:first-child {
  font-size: 2rem;
}

.action-btn span:last-child {
  font-weight: 600;
  color: #2C3E50;
}

.recent-activity {
  background: white;
  padding: 1.5rem;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
}

.recent-activity h3 {
  margin-bottom: 1rem;
  color: #2C3E50;
}

.activity-list {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.activity-item {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 1rem;
  background: #f8f9fa;
  border-radius: 8px;
}

.activity-icon {
  font-size: 1.5rem;
  min-width: 40px;
}

.activity-content p {
  margin: 0;
  color: #2C3E50;
  font-weight: 500;
}

.activity-time {
  color: #7F8C8D;
  font-size: 0.8rem;
}

@media (max-width: 768px) {
  .charts-grid {
    grid-template-columns: 1fr;
  }
  
  .quick-actions {
    grid-template-columns: 1fr;
  }
  
  .stats-grid {
    grid-template-columns: 1fr;
  }
}
</style>