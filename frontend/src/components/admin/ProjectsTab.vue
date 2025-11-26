<template>
  <div class="projects-tab">
    <div class="section-header">
      <h2>Church Projects</h2>
      <button class="btn-primary" @click="showProjectModal = true">
        🏗️ New Project
      </button>
    </div>

    <!-- Project Statistics -->
    <div class="project-stats">
      <div class="stat-card active">
        <div class="stat-icon">🚀</div>
        <div class="stat-info">
          <h3>{{ activeProjectsCount }}</h3>
          <p>Active Projects</p>
        </div>
      </div>
      <div class="stat-card funded">
        <div class="stat-icon">💰</div>
        <div class="stat-info">
          <h3>₦{{ formatMoney(totalFundsRaised) }}</h3>
          <p>Total Funds Raised</p>
        </div>
      </div>
      <div class="stat-card target">
        <div class="stat-icon">🎯</div>
        <div class="stat-info">
          <h3>₦{{ formatMoney(totalTargetAmount) }}</h3>
          <p>Total Target</p>
        </div>
      </div>
      <div class="stat-card completion">
        <div class="stat-icon">📈</div>
        <div class="stat-info">
          <h3>{{ overallCompletionRate }}%</h3>
          <p>Overall Progress</p>
        </div>
      </div>
    </div>

    <!-- Projects Grid -->
    <div class="projects-grid">
      <div v-for="project in projects" :key="project.id" class="project-card">
        <div class="project-header">
          <h3>{{ project.name }}</h3>
          <div class="project-status" :class="{ active: project.is_active }">
            {{ project.is_active ? 'Active' : 'Completed' }}
          </div>
        </div>
        
        <p class="project-description">{{ project.description }}</p>

        <!-- Progress Bar -->
        <div class="progress-section">
          <div class="progress-info">
            <span class="raised">₦{{ formatMoney(project.current_amount) }} raised</span>
            <span class="target">of ₦{{ formatMoney(project.target_amount) }}</span>
          </div>
          <div class="progress-bar">
            <div class="progress-fill" :style="{width: getProjectProgress(project) + '%'}"></div>
          </div>
          <div class="progress-percentage">
            {{ getProjectProgress(project) }}% funded
          </div>
        </div>

        <!-- Project Details -->
        <div class="project-details">
          <div class="detail-item" v-if="project.deadline">
            <span class="icon">📅</span>
            <span>Deadline: {{ formatDate(project.deadline) }}</span>
          </div>
          <div class="detail-item">
            <span class="icon">⏰</span>
            <span>Created: {{ formatDate(project.created_at) }}</span>
          </div>
        </div>

        <!-- Project Actions -->
        <div class="project-actions">
          <button @click="editProject(project)" class="btn-edit">✏️ Edit</button>
          <button @click="viewProjectDonations(project)" class="btn-donations">
            💰 Donations ({{ getProjectDonationCount(project.id) }})
          </button>
          <button @click="toggleProjectStatus(project)" 
                  :class="['btn-toggle', project.is_active ? 'complete' : 'activate']">
            {{ project.is_active ? '✅ Complete' : '🔄 Activate' }}
          </button>
          <button @click="deleteProject(project.id)" class="btn-delete">🗑️</button>
        </div>
      </div>
    </div>

    <!-- Project Modal -->
    <div v-if="showProjectModal" class="modal-overlay">
      <div class="modal">
        <div class="modal-header">
          <h3>{{ editingProject ? 'Edit Project' : 'Create New Project' }}</h3>
          <button class="close-btn" @click="closeModal">×</button>
        </div>
        <div class="modal-body">
          <form @submit.prevent="saveProject">
            <div class="form-group">
              <label>Project Name *</label>
              <input type="text" v-model="projectForm.name" required 
                     placeholder="Enter project name">
            </div>

            <div class="form-group">
              <label>Description *</label>
              <textarea v-model="projectForm.description" required 
                        placeholder="Describe the project..."
                        rows="4"></textarea>
            </div>

            <div class="form-row">
              <div class="form-group">
                <label>Target Amount (₦) *</label>
                <input type="number" v-model="projectForm.target_amount" required 
                       placeholder="5000000" min="1000" step="1000">
              </div>
              <div class="form-group">
                <label>Current Amount (₦)</label>
                <input type="number" v-model="projectForm.current_amount" 
                       placeholder="0" min="0" step="1000">
              </div>
            </div>

            <div class="form-group">
              <label>Deadline</label>
              <input type="date" v-model="projectForm.deadline">
            </div>

            <div class="form-group">
              <label class="checkbox-label">
                <input type="checkbox" v-model="projectForm.is_active">
                <span>Active Project (accepting donations)</span>
              </label>
            </div>

            <div class="modal-actions">
              <button type="button" class="btn-secondary" @click="closeModal">Cancel</button>
              <button type="submit" class="btn-primary">
                {{ editingProject ? 'Update' : 'Create' }} Project
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>

    <!-- Donations Modal -->
    <div v-if="showDonationsModal" class="modal-overlay">
      <div class="modal large">
        <div class="modal-header">
          <h3>{{ selectedProject?.name }} - Donations</h3>
          <button class="close-btn" @click="showDonationsModal = false">×</button>
        </div>
        <div class="modal-body">
          <div class="donations-summary">
            <div class="summary-item">
              <span>Total Donations:</span>
              <span class="amount">₦{{ formatMoney(selectedProject?.current_amount || 0) }}</span>
            </div>
            <div class="summary-item">
              <span>Target:</span>
              <span class="target">₦{{ formatMoney(selectedProject?.target_amount || 0) }}</span>
            </div>
            <div class="summary-item">
              <span>Progress:</span>
              <span class="progress">{{ getProjectProgress(selectedProject) }}%</span>
            </div>
          </div>

          <div class="donations-list">
            <h4>Recent Donations</h4>
            <div v-for="donation in projectDonations" :key="donation.id" class="donation-item">
              <div class="donor-info">
                <div class="donor-avatar">
                  {{ getUserInitials(donation.user?.full_name) }}
                </div>
                <div class="donor-details">
                  <strong>{{ donation.user?.full_name || 'Anonymous' }}</strong>
                  <span>{{ formatDate(donation.created_at) }}</span>
                </div>
              </div>
              <div class="donation-amount">
                ₦{{ formatMoney(donation.amount) }}
              </div>
            </div>
            
            <div v-if="projectDonations.length === 0" class="no-donations">
              <p>No donations received for this project yet.</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'

export default {
  name: 'ProjectsTab',
  props: {
    projects: {
      type: Array,
      default: () => []
    },
    payments: {
      type: Array,
      default: () => []
    }
  },
  emits: ['refresh-data'],
  setup(props, { emit }) {
    const showProjectModal = ref(false)
    const showDonationsModal = ref(false)
    const editingProject = ref(null)
    const selectedProject = ref(null)
    
    const projectForm = ref({
      name: '',
      description: '',
      target_amount: 0,
      current_amount: 0,
      deadline: '',
      is_active: true
    })

    // Computed properties
    const activeProjectsCount = computed(() => {
      return props.projects.filter(project => project.is_active).length
    })

    const totalFundsRaised = computed(() => {
      return props.projects.reduce((sum, project) => sum + project.current_amount, 0)
    })

    const totalTargetAmount = computed(() => {
      return props.projects.reduce((sum, project) => sum + project.target_amount, 0)
    })

    const overallCompletionRate = computed(() => {
      if (totalTargetAmount.value === 0) return 0
      return Math.round((totalFundsRaised.value / totalTargetAmount.value) * 100)
    })

    const projectDonations = computed(() => {
      if (!selectedProject.value) return []
      return props.payments.filter(payment => 
        payment.project_id === selectedProject.value.id && payment.status === 'succeeded'
      )
    })

    // Methods
    const formatMoney = (amount) => {
      return new Intl.NumberFormat('en-NG').format(amount || 0)
    }

    const formatDate = (dateString) => {
      if (!dateString) return 'Not set'
      return new Date(dateString).toLocaleDateString('en-NG', {
        year: 'numeric',
        month: 'long',
        day: 'numeric'
      })
    }

    const getProjectProgress = (project) => {
      if (!project || project.target_amount === 0) return 0
      return Math.round((project.current_amount / project.target_amount) * 100)
    }

    const getProjectDonationCount = (projectId) => {
      return props.payments.filter(payment => 
        payment.project_id === projectId && payment.status === 'succeeded'
      ).length
    }

    const getUserInitials = (fullName) => {
      if (!fullName) return 'A'
      return fullName
        .split(' ')
        .map(name => name[0])
        .join('')
        .toUpperCase()
        .slice(0, 2)
    }

    const createProject = async () => {
      try {
        const token = localStorage.getItem('token')
        const response = await fetch('/api/projects', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`
          },
          body: JSON.stringify(projectForm.value)
        })

        if (response.ok) {
          closeModal()
          emit('refresh-data')
        }
      } catch (error) {
        console.error('Error creating project:', error)
      }
    }

    const editProject = (project) => {
      editingProject.value = project
      projectForm.value = { ...project }
      // Format date for date input
      if (project.deadline) {
        projectForm.value.deadline = new Date(project.deadline).toISOString().split('T')[0]
      }
      showProjectModal.value = true
    }

    const updateProject = async () => {
      try {
        const token = localStorage.getItem('token')
        const response = await fetch(`/api/projects/${editingProject.value.id}`, {
          method: 'PUT',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`
          },
          body: JSON.stringify(projectForm.value)
        })

        if (response.ok) {
          closeModal()
          emit('refresh-data')
        }
      } catch (error) {
        console.error('Error updating project:', error)
      }
    }

    const deleteProject = async (id) => {
      if (confirm('Are you sure you want to delete this project?')) {
        try {
          const token = localStorage.getItem('token')
          const response = await fetch(`/api/projects/${id}`, {
            method: 'DELETE',
            headers: {
              'Authorization': `Bearer ${token}`
            }
          })

          if (response.ok) {
            emit('refresh-data')
          }
        } catch (error) {
          console.error('Error deleting project:', error)
        }
      }
    }

    const toggleProjectStatus = async (project) => {
      try {
        const token = localStorage.getItem('token')
        const response = await fetch(`/api/projects/${project.id}`, {
          method: 'PUT',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`
          },
          body: JSON.stringify({
            ...project,
            is_active: !project.is_active
          })
        })

        if (response.ok) {
          emit('refresh-data')
        }
      } catch (error) {
        console.error('Error toggling project status:', error)
      }
    }

    const viewProjectDonations = (project) => {
      selectedProject.value = project
      showDonationsModal.value = true
    }

    const saveProject = () => {
      if (editingProject.value) {
        updateProject()
      } else {
        createProject()
      }
    }

    const closeModal = () => {
      showProjectModal.value = false
      editingProject.value = null
      projectForm.value = {
        name: '',
        description: '',
        target_amount: 0,
        current_amount: 0,
        deadline: '',
        is_active: true
      }
    }

    return {
      showProjectModal,
      showDonationsModal,
      editingProject,
      selectedProject,
      projectForm,
      activeProjectsCount,
      totalFundsRaised,
      totalTargetAmount,
      overallCompletionRate,
      projectDonations,
      formatMoney,
      formatDate,
      getProjectProgress,
      getProjectDonationCount,
      getUserInitials,
      createProject,
      editProject,
      deleteProject,
      toggleProjectStatus,
      viewProjectDonations,
      saveProject,
      closeModal
    }
  }
}
</script>

<style scoped>
.projects-tab {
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

/* Project Statistics */
.project-stats {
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

.stat-card.active { border-left-color: #27AE60; }
.stat-card.funded { border-left-color: #FFD700; }
.stat-card.target { border-left-color: #3498DB; }
.stat-card.completion { border-left-color: #9B59B6; }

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

/* Projects Grid */
.projects-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(400px, 1fr));
  gap: 2rem;
}

.project-card {
  background: white;
  padding: 1.5rem;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
  transition: transform 0.3s ease;
}

.project-card:hover {
  transform: translateY(-5px);
}

.project-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 1rem;
}

.project-header h3 {
  color: #2C3E50;
  margin: 0;
  flex: 1;
}

.project-status {
  padding: 0.5rem 1rem;
  border-radius: 20px;
  font-size: 0.8rem;
  font-weight: 600;
}

.project-status.active {
  background: #D4EDDA;
  color: #155724;
}

.project-status:not(.active) {
  background: #FFF3CD;
  color: #856404;
}

.project-description {
  color: #34495E;
  line-height: 1.5;
  margin-bottom: 1.5rem;
  font-size: 0.9rem;
}

/* Progress Section */
.progress-section {
  margin-bottom: 1.5rem;
}

.progress-info {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 0.5rem;
}

.raised {
  color: #27AE60;
  font-weight: 600;
}

.target {
  color: #7F8C8D;
  font-size: 0.9rem;
}

.progress-bar {
  height: 8px;
  background: #ECF0F1;
  border-radius: 4px;
  overflow: hidden;
  margin-bottom: 0.5rem;
}

.progress-fill {
  height: 100%;
  background: linear-gradient(45deg, #FFD700, #FBC02D);
  border-radius: 4px;
  transition: width 0.3s ease;
}

.progress-percentage {
  text-align: right;
  color: #FFD700;
  font-weight: 600;
  font-size: 0.9rem;
}

/* Project Details */
.project-details {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  margin-bottom: 1.5rem;
  padding: 1rem;
  background: #f8f9fa;
  border-radius: 8px;
}

.detail-item {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 0.9rem;
  color: #34495E;
}

.detail-item .icon {
  font-size: 1rem;
  min-width: 20px;
}

/* Project Actions */
.project-actions {
  display: flex;
  gap: 0.5rem;
  flex-wrap: wrap;
}

.project-actions button {
  padding: 0.75rem 1rem;
  border: none;
  border-radius: 6px;
  font-size: 0.8rem;
  cursor: pointer;
  transition: all 0.3s ease;
  flex: 1;
  min-width: 120px;
}

.btn-edit {
  background: #3498DB;
  color: white;
}

.btn-edit:hover {
  background: #2980B9;
}

.btn-donations {
  background: #9B59B6;
  color: white;
}

.btn-donations:hover {
  background: #8E44AD;
}

.btn-toggle.complete {
  background: #27AE60;
  color: white;
}

.btn-toggle.complete:hover {
  background: #219653;
}

.btn-toggle.activate {
  background: #FFD700;
  color: #2C3E50;
}

.btn-toggle.activate:hover {
  background: #FBC02D;
}

.btn-delete {
  background: #E74C3C;
  color: white;
}

.btn-delete:hover {
  background: #C0392B;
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

.modal.large {
  max-width: 800px;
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
.form-group textarea {
  width: 100%;
  padding: 12px 16px;
  border: 2px solid #E8E8E8;
  border-radius: 8px;
  font-size: 1rem;
  transition: all 0.3s ease;
}

.form-group input:focus,
.form-group textarea:focus {
  outline: none;
  border-color: #FFD700;
  box-shadow: 0 0 0 3px rgba(255,215,0,0.1);
}

.checkbox-label {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-weight: normal;
  cursor: pointer;
}

.checkbox-label input {
  width: auto;
}

.modal-actions {
  display: flex;
  gap: 1rem;
  justify-content: flex-end;
  margin-top: 1.5rem;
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

/* Donations Modal */
.donations-summary {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 1rem;
  margin-bottom: 2rem;
  padding: 1.5rem;
  background: #f8f9fa;
  border-radius: 8px;
}

.summary-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
}

.summary-item span:first-child {
  color: #7F8C8D;
  font-size: 0.9rem;
  margin-bottom: 0.5rem;
}

.summary-item .amount {
  color: #27AE60;
  font-weight: bold;
  font-size: 1.2rem;
}

.summary-item .target {
  color: #FFD700;
  font-weight: bold;
  font-size: 1.2rem;
}

.summary-item .progress {
  color: #3498DB;
  font-weight: bold;
  font-size: 1.2rem;
}

.donations-list {
  max-height: 400px;
  overflow-y: auto;
}

.donations-list h4 {
  color: #2C3E50;
  margin-bottom: 1rem;
}

.donation-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1rem;
  background: white;
  border: 1px solid #E8E8E8;
  border-radius: 8px;
  margin-bottom: 0.5rem;
}

.donor-info {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.donor-avatar {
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

.donor-details {
  display: flex;
  flex-direction: column;
}

.donor-details strong {
  color: #2C3E50;
  margin-bottom: 0.25rem;
}

.donor-details span {
  color: #7F8C8D;
  font-size: 0.8rem;
}

.donation-amount {
  color: #27AE60;
  font-weight: bold;
  font-size: 1.1rem;
}

.no-donations {
  text-align: center;
  padding: 2rem;
  color: #7F8C8D;
}

@media (max-width: 768px) {
  .project-stats {
    grid-template-columns: 1fr 1fr;
  }
  
  .projects-grid {
    grid-template-columns: 1fr;
  }
  
  .section-header {
    flex-direction: column;
    gap: 1rem;
    align-items: flex-start;
  }
  
  .project-actions {
    flex-direction: column;
  }
  
  .project-actions button {
    min-width: auto;
  }
  
  .form-row {
    grid-template-columns: 1fr;
  }
  
  .modal-actions {
    flex-direction: column;
  }
  
  .donations-summary {
    grid-template-columns: 1fr;
    gap: 1.5rem;
  }
  
  .donation-item {
    flex-direction: column;
    align-items: flex-start;
    gap: 1rem;
  }
  
  .donation-amount {
    align-self: flex-end;
  }
}
</style>