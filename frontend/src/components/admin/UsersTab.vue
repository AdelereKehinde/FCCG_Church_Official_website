<template>
  <div class="users-tab">
    <div class="section-header">
      <h2>Member Management</h2>
      <div class="header-controls">
        <div class="search-box">
          <input type="text" v-model="searchQuery" placeholder="Search members..." 
                 @input="filterUsers">
          <span class="search-icon">🔍</span>
        </div>
        <button class="btn-secondary" @click="exportMembers">
          📊 Export
        </button>
      </div>
    </div>

    <div class="users-stats">
      <div class="stat-item">
        <span class="stat-number">{{ totalMembers }}</span>
        <span class="stat-label">Total Members</span>
      </div>
      <div class="stat-item">
        <span class="stat-number">{{ activeMembers }}</span>
        <span class="stat-label">Active Members</span>
      </div>
      <div class="stat-item">
        <span class="stat-number">{{ newThisMonth }}</span>
        <span class="stat-label">New This Month</span>
      </div>
    </div>

    <div class="users-table-container">
      <table class="users-table">
        <thead>
          <tr>
            <th>Member</th>
            <th>Contact</th>
            <th>Department</th>
            <th>Role</th>
            <th>Joined</th>
            <th>Status</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="user in filteredUsers" :key="user.id">
            <td class="user-info">
              <div class="user-avatar">
                {{ getUserInitials(user.full_name) }}
              </div>
              <div class="user-details">
                <strong>{{ user.full_name }}</strong>
                <span>{{ user.email }}</span>
              </div>
            </td>
            <td>{{ user.phone || 'Not provided' }}</td>
            <td>
              <span class="department-tag">{{ user.department || 'Not assigned' }}</span>
            </td>
            <td>
              <span class="role-badge" :class="user.role">{{ user.role }}</span>
            </td>
            <td>{{ formatDate(user.date_joined) }}</td>
            <td>
              <span class="status-badge" :class="{ active: user.is_active }">
                {{ user.is_active ? 'Active' : 'Inactive' }}
              </span>
            </td>
            <td class="actions">
              <button @click="viewUser(user)" class="btn-view" title="View Details">
                👁️
              </button>
              <button @click="editUser(user)" class="btn-edit" title="Edit">
                ✏️
              </button>
              <button @click="toggleUserStatus(user)" 
                      :class="['btn-toggle', user.is_active ? 'deactivate' : 'activate']"
                      :title="user.is_active ? 'Deactivate' : 'Activate'">
                {{ user.is_active ? '⏸️' : '▶️' }}
              </button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- User Details Modal -->
    <div v-if="selectedUser" class="modal-overlay">
      <div class="modal">
        <div class="modal-header">
          <h3>Member Details</h3>
          <button class="close-btn" @click="selectedUser = null">×</button>
        </div>
        <div class="modal-body">
          <div class="user-profile">
            <div class="profile-header">
              <div class="profile-avatar">
                {{ getUserInitials(selectedUser.full_name) }}
              </div>
              <div class="profile-info">
                <h4>{{ selectedUser.full_name }}</h4>
                <p>{{ selectedUser.role }}</p>
              </div>
            </div>
            
            <div class="profile-details">
              <div class="detail-group">
                <label>Email:</label>
                <span>{{ selectedUser.email }}</span>
              </div>
              <div class="detail-group">
                <label>Phone:</label>
                <span>{{ selectedUser.phone || 'Not provided' }}</span>
              </div>
              <div class="detail-group">
                <label>Department:</label>
                <span>{{ selectedUser.department || 'Not assigned' }}</span>
              </div>
              <div class="detail-group">
                <label>Joined:</label>
                <span>{{ formatDate(selectedUser.date_joined) }}</span>
              </div>
              <div class="detail-group">
                <label>Status:</label>
                <span :class="['status', selectedUser.is_active ? 'active' : 'inactive']">
                  {{ selectedUser.is_active ? 'Active' : 'Inactive' }}
                </span>
              </div>
            </div>

            <div class="user-stats">
              <h4>Activity Summary</h4>
              <div class="stats-grid">
                <div class="stat-card">
                  <span class="stat-value">0</span>
                  <span class="stat-label">Payments</span>
                </div>
                <div class="stat-card">
                  <span class="stat-value">0</span>
                  <span class="stat-label">Events</span>
                </div>
                <div class="stat-card">
                  <span class="stat-value">0</span>
                  <span class="stat-label">Prayers</span>
                </div>
              </div>
            </div>
          </div>
        </div>
        <div class="modal-actions">
          <button @click="editUser(selectedUser)" class="btn-primary">Edit Member</button>
          <button @click="selectedUser = null" class="btn-secondary">Close</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'

export default {
  name: 'UsersTab',
  props: {
    users: {
      type: Array,
      default: () => []
    }
  },
  emits: ['refresh-data'],
  setup(props, { emit }) {
    const searchQuery = ref('')
    const selectedUser = ref(null)
    const filteredUsers = ref([])

    const totalMembers = computed(() => props.users.length)
    const activeMembers = computed(() => props.users.filter(user => user.is_active).length)
    const newThisMonth = computed(() => {
      const currentMonth = new Date().getMonth()
      const currentYear = new Date().getFullYear()
      return props.users.filter(user => {
        const joinDate = new Date(user.date_joined)
        return joinDate.getMonth() === currentMonth && joinDate.getFullYear() === currentYear
      }).length
    })

    const filterUsers = () => {
      if (!searchQuery.value) {
        filteredUsers.value = props.users
        return
      }
      
      const query = searchQuery.value.toLowerCase()
      filteredUsers.value = props.users.filter(user => 
        user.full_name.toLowerCase().includes(query) ||
        user.email.toLowerCase().includes(query) ||
        (user.phone && user.phone.includes(query)) ||
        (user.department && user.department.toLowerCase().includes(query))
      )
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

    const formatDate = (dateString) => {
      return new Date(dateString).toLocaleDateString('en-NG', {
        year: 'numeric',
        month: 'short',
        day: 'numeric'
      })
    }

    const viewUser = (user) => {
      selectedUser.value = user
    }

    const editUser = (user) => {
      // Implement edit functionality
      console.log('Edit user:', user)
    }

    const toggleUserStatus = async (user) => {
      try {
        const token = localStorage.getItem('token')
        const response = await fetch(`/api/admin/users/${user.id}/status`, {
          method: 'PATCH',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`
          },
          body: JSON.stringify({
            is_active: !user.is_active
          })
        })

        if (response.ok) {
          emit('refresh-data')
        }
      } catch (error) {
        console.error('Error updating user status:', error)
      }
    }

    const exportMembers = () => {
      // Implement export functionality
      const csvContent = "data:text/csv;charset=utf-8," +
        "Name,Email,Phone,Department,Role,Joined Date,Status\n" +
        props.users.map(user => 
          `"${user.full_name}","${user.email}","${user.phone || ''}","${user.department || ''}","${user.role}","${user.date_joined}","${user.is_active ? 'Active' : 'Inactive'}"`
        ).join("\n")
      
      const encodedUri = encodeURI(csvContent)
      const link = document.createElement("a")
      link.setAttribute("href", encodedUri)
      link.setAttribute("download", "church_members.csv")
      document.body.appendChild(link)
      link.click()
    }

    onMounted(() => {
      filteredUsers.value = props.users
    })

    return {
      searchQuery,
      selectedUser,
      filteredUsers,
      totalMembers,
      activeMembers,
      newThisMonth,
      filterUsers,
      getUserInitials,
      formatDate,
      viewUser,
      editUser,
      toggleUserStatus,
      exportMembers
    }
  }
}
</script>

<style scoped>
.users-tab {
  display: flex;
  flex-direction: column;
  gap: 2rem;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1rem;
}

.section-header h2 {
  color: #2C3E50;
}

.header-controls {
  display: flex;
  gap: 1rem;
  align-items: center;
}

.search-box {
  position: relative;
  display: flex;
  align-items: center;
}

.search-box input {
  padding: 0.75rem 1rem 0.75rem 2.5rem;
  border: 2px solid #E8E8E8;
  border-radius: 8px;
  width: 250px;
  font-size: 0.9rem;
}

.search-icon {
  position: absolute;
  left: 0.75rem;
  color: #7F8C8D;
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

.users-stats {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 1rem;
  margin-bottom: 1rem;
}

.stat-item {
  background: white;
  padding: 1.5rem;
  border-radius: 12px;
  text-align: center;
  box-shadow: 0 2px 10px rgba(0,0,0,0.1);
}

.stat-number {
  display: block;
  font-size: 2rem;
  font-weight: bold;
  color: #FFD700;
  margin-bottom: 0.5rem;
}

.stat-label {
  color: #7F8C8D;
  font-size: 0.9rem;
}

.users-table-container {
  background: white;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
}

.users-table {
  width: 100%;
  border-collapse: collapse;
}

.users-table th {
  background: #f8f9fa;
  padding: 1rem;
  text-align: left;
  font-weight: 600;
  color: #2C3E50;
  border-bottom: 1px solid #E8E8E8;
}

.users-table td {
  padding: 1rem;
  border-bottom: 1px solid #f0f0f0;
}

.users-table tr:last-child td {
  border-bottom: none;
}

.user-info {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.user-avatar {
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

.user-details {
  display: flex;
  flex-direction: column;
}

.user-details strong {
  color: #2C3E50;
  margin-bottom: 0.25rem;
}

.user-details span {
  color: #7F8C8D;
  font-size: 0.8rem;
}

.department-tag {
  background: #e3f2fd;
  color: #1976d2;
  padding: 0.25rem 0.5rem;
  border-radius: 12px;
  font-size: 0.8rem;
  font-weight: 500;
}

.role-badge {
  padding: 0.25rem 0.75rem;
  border-radius: 12px;
  font-size: 0.8rem;
  font-weight: 600;
}

.role-badge.admin {
  background: #ffebee;
  color: #c62828;
}

.role-badge.member {
  background: #e8f5e8;
  color: #2e7d32;
}

.status-badge {
  padding: 0.25rem 0.75rem;
  border-radius: 12px;
  font-size: 0.8rem;
  font-weight: 600;
}

.status-badge.active {
  background: #D4EDDA;
  color: #155724;
}

.status-badge:not(.active) {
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

.btn-edit:hover {
  background: rgba(255, 193, 7, 0.1);
}

.btn-toggle:hover {
  background: rgba(76, 175, 80, 0.1);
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

.user-profile {
  display: flex;
  flex-direction: column;
  gap: 2rem;
}

.profile-header {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding-bottom: 1.5rem;
  border-bottom: 1px solid #E8E8E8;
}

.profile-avatar {
  width: 80px;
  height: 80px;
  border-radius: 50%;
  background: #FFD700;
  color: #2C3E50;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: bold;
  font-size: 1.5rem;
}

.profile-info h4 {
  color: #2C3E50;
  margin-bottom: 0.5rem;
  font-size: 1.5rem;
}

.profile-info p {
  color: #7F8C8D;
  margin: 0;
  text-transform: capitalize;
}

.profile-details {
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
  min-width: 100px;
}

.detail-group span {
  color: #34495E;
}

.status.active {
  color: #27AE60;
  font-weight: 600;
}

.status.inactive {
  color: #E74C3C;
  font-weight: 600;
}

.user-stats h4 {
  color: #2C3E50;
  margin-bottom: 1rem;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 1rem;
}

.stat-card {
  background: #f8f9fa;
  padding: 1rem;
  border-radius: 8px;
  text-align: center;
}

.stat-value {
  display: block;
  font-size: 1.5rem;
  font-weight: bold;
  color: #FFD700;
  margin-bottom: 0.25rem;
}

.stat-label {
  color: #7F8C8D;
  font-size: 0.8rem;
}

.modal-actions {
  display: flex;
  gap: 1rem;
  justify-content: flex-end;
  padding: 1.5rem;
  border-top: 1px solid #E8E8E8;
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
  
  .search-box input {
    width: 200px;
  }
  
  .users-stats {
    grid-template-columns: 1fr;
  }
  
  .users-table {
    font-size: 0.8rem;
  }
  
  .user-info {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.5rem;
  }
  
  .actions {
    flex-direction: column;
  }
  
  .stats-grid {
    grid-template-columns: 1fr;
  }
}
</style>