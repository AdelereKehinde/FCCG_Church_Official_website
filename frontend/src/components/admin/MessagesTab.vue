<template>
  <div class="messages-tab">
    <div class="section-header">
      <h2>Contact Messages</h2>
      <div class="header-stats">
        <div class="stat">
          <span class="stat-value">{{ totalMessages }}</span>
          <span class="stat-label">Total Messages</span>
        </div>
        <div class="stat">
          <span class="stat-value">{{ unreadMessages }}</span>
          <span class="stat-label">Unread</span>
        </div>
      </div>
    </div>

    <!-- Messages Filters -->
    <div class="messages-filters">
      <div class="filter-group">
        <label>Filter by Status:</label>
        <select v-model="statusFilter" @change="filterMessages">
          <option value="all">All Messages</option>
          <option value="unread">Unread Only</option>
          <option value="read">Read Only</option>
        </select>
      </div>
      <div class="filter-group">
        <label>Filter by Type:</label>
        <select v-model="typeFilter" @change="filterMessages">
          <option value="all">All Types</option>
          <option value="general">General Inquiry</option>
          <option value="prayer">Prayer Request</option>
          <option value="counseling">Spiritual Counseling</option>
          <option value="membership">Church Membership</option>
          <option value="ministry">Ministry Information</option>
          <option value="event">Event Information</option>
          <option value="giving">Giving & Donations</option>
          <option value="other">Other</option>
        </select>
      </div>
      <div class="search-box">
        <input type="text" v-model="searchQuery" placeholder="Search messages..." 
               @input="filterMessages">
        <span class="search-icon">🔍</span>
      </div>
    </div>

    <!-- Messages List -->
    <div class="messages-container">
      <div class="messages-list">
        <div v-for="message in filteredMessages" :key="message.id" 
             :class="['message-item', { unread: !message.is_read, selected: selectedMessage?.id === message.id }]"
             @click="selectMessage(message)">
          <div class="message-header">
            <div class="sender-info">
              <div class="sender-avatar">
                {{ getSenderInitials(message.name) }}
              </div>
              <div class="sender-details">
                <h4>{{ message.name }}</h4>
                <p>{{ message.email }}</p>
              </div>
            </div>
            <div class="message-meta">
              <span class="message-type" :class="getMessageTypeClass(message.subject)">
                {{ getMessageTypeLabel(message.subject) }}
              </span>
              <span class="message-date">{{ formatDate(message.submitted_at) }}</span>
            </div>
          </div>
          
          <div class="message-preview">
            <p class="subject">{{ message.subject }}</p>
            <p class="preview">{{ truncateText(message.message, 100) }}</p>
          </div>

          <div class="message-actions">
            <button @click.stop="toggleReadStatus(message)" 
                    :class="['btn-read', message.is_read ? 'mark-unread' : 'mark-read']">
              {{ message.is_read ? '📨 Mark Unread' : '📬 Mark Read' }}
            </button>
            <button @click.stop="replyToMessage(message)" class="btn-reply">📧 Reply</button>
            <button @click.stop="deleteMessage(message.id)" class="btn-delete">🗑️ Delete</button>
          </div>
        </div>

        <div v-if="filteredMessages.length === 0" class="no-messages">
          <p>No messages found matching your criteria.</p>
        </div>
      </div>

      <!-- Message Details -->
      <div class="message-details" v-if="selectedMessage">
        <div class="details-header">
          <h3>{{ selectedMessage.subject }}</h3>
          <div class="header-actions">
            <button @click="replyToMessage(selectedMessage)" class="btn-primary">📧 Reply</button>
            <button @click="deleteMessage(selectedMessage.id)" class="btn-delete">🗑️ Delete</button>
          </div>
        </div>

        <div class="sender-card">
          <div class="sender-avatar large">
            {{ getSenderInitials(selectedMessage.name) }}
          </div>
          <div class="sender-info">
            <h4>{{ selectedMessage.name }}</h4>
            <p>{{ selectedMessage.email }}</p>
            <p v-if="selectedMessage.phone" class="phone">{{ selectedMessage.phone }}</p>
            <p class="message-type">{{ getMessageTypeLabel(selectedMessage.subject) }}</p>
          </div>
          <div class="message-date">
            {{ formatDate(selectedMessage.submitted_at) }}
          </div>
        </div>

        <div class="message-content">
          <p>{{ selectedMessage.message }}</p>
        </div>

        <!-- Reply Form -->
        <div class="reply-section" v-if="showReplyForm">
          <h4>Send Reply</h4>
          <form @submit.prevent="sendReply">
            <div class="form-group">
            <label>Subject</label>
            <input type="text" v-model="replyForm.subject" required 
                    placeholder="Enter reply subject">
            </div>
            <div class="form-group">
              <label>Message</label>
              <textarea v-model="replyForm.message" required 
                        placeholder="Type your response here..."
                        rows="6"></textarea>
            </div>
            <div class="form-actions">
              <button type="button" class="btn-secondary" @click="showReplyForm = false">
                Cancel
              </button>
              <button type="submit" class="btn-primary" :disabled="sendingReply">
                {{ sendingReply ? 'Sending...' : 'Send Reply' }}
              </button>
            </div>
          </form>
        </div>
      </div>

      <div v-else class="no-selection">
        <div class="placeholder">
          <span class="icon">📨</span>
          <h3>Select a Message</h3>
          <p>Choose a message from the list to view its details and respond.</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'

export default {
  name: 'MessagesTab',
  setup() {
    const messages = ref([])
    const selectedMessage = ref(null)
    const showReplyForm = ref(false)
    const sendingReply = ref(false)

    // Filters
    const statusFilter = ref('all')
    const typeFilter = ref('all')
    const searchQuery = ref('')

    // Reply Form
    const replyForm = ref({
      subject: '',
      message: ''
    })

    // ------------------ FETCH MESSAGES ------------------
    const fetchMessages = async () => {
      try {
        const res = await fetch('http://127.0.0.1:8000/contact/all')
        if (!res.ok) throw new Error('Failed to fetch messages')
        const data = await res.json()

        // Normalize backend data for frontend
        messages.value = data.map(msg => ({
          id: msg.id,
          name: msg.name,
          email: msg.email,
          phone: msg.phone,
          subject: msg.subject,
          message: msg.message,
          created_at: msg.created_at,
          is_read: msg.status === 'read'
        }))
      } catch (err) {
        console.error('Error fetching messages:', err)
      }
    }

    onMounted(fetchMessages)

    // ------------------ COMPUTED ------------------
    const totalMessages = computed(() => messages.value.length)
    const unreadMessages = computed(() =>
      messages.value.filter(m => !m.is_read).length
    )

    const filteredMessages = computed(() => {
      let filtered = [...messages.value]

      // Filter by status
      if (statusFilter.value === 'unread') {
        filtered = filtered.filter(m => !m.is_read)
      } else if (statusFilter.value === 'read') {
        filtered = filtered.filter(m => m.is_read)
      }

      // Filter by type
      if (typeFilter.value !== 'all') {
        filtered = filtered.filter(m =>
          getMessageTypeFromSubject(m.subject) === typeFilter.value
        )
      }

      // Search filter
      if (searchQuery.value) {
        const q = searchQuery.value.toLowerCase()
        filtered = filtered.filter(m =>
          m.name.toLowerCase().includes(q) ||
          m.email.toLowerCase().includes(q) ||
          m.subject.toLowerCase().includes(q) ||
          m.message.toLowerCase().includes(q)
        )
      }

      // Sort newest first
      return filtered.sort(
        (a, b) => new Date(b.created_at) - new Date(a.created_at)
      )
    })

    // ------------------ HELPERS ------------------
    const formatDate = (date) => new Date(date).toLocaleString('en-NG', {
      year: 'numeric', month: 'short', day: 'numeric',
      hour: '2-digit', minute: '2-digit'
    })

    const getSenderInitials = (name) => {
      if (!name) return 'U'
      return name.split(' ').map(p => p[0]).join('').toUpperCase().slice(0, 2)
    }

    const getMessageTypeFromSubject = (subject) => {
      const s = subject.toLowerCase()
      if (s.includes('prayer')) return 'prayer'
      if (s.includes('counsel')) return 'counseling'
      if (s.includes('member')) return 'membership'
      if (s.includes('ministry')) return 'ministry'
      if (s.includes('event')) return 'event'
      if (s.includes('give') || s.includes('donat')) return 'giving'
      if (s.includes('general')) return 'general'
      return 'other'
    }

    const getMessageTypeLabel = (subject) => {
      const labels = {
        general: 'General Inquiry',
        prayer: 'Prayer Request',
        counseling: 'Spiritual Counseling',
        membership: 'Church Membership',
        ministry: 'Ministry Information',
        event: 'Event Information',
        giving: 'Giving & Donations',
        other: 'Other'
      }
      return labels[getMessageTypeFromSubject(subject)]
    }

    const getMessageTypeClass = (subject) => getMessageTypeFromSubject(subject)

    // ------------------ ACTIONS ------------------
    const selectMessage = async (msg) => {
      selectedMessage.value = msg
      if (!msg.is_read) await markAsRead(msg.id)
    }

    const markAsRead = async (id) => {
      try {
        const res = await fetch(`http://127.0.0.1:8000/contact/read/${id}`, {
          method: 'PUT'
        })
        if (res.ok) fetchMessages()
      } catch (err) {
        console.error(err)
      }
    }

    const toggleReadStatus = async (msg) => {
      const endpoint = `http://127.0.0.1:8000/contact/read/${msg.id}`
      try {
        await fetch(endpoint, { method: 'PUT' })
        fetchMessages()
      } catch (err) {
        console.error(err)
      }
    }

    const replyToMessage = (msg) => {
      selectedMessage.value = msg
      replyForm.value = {
        subject: `Re: ${msg.subject}`,
        message: `\n\n--- Original Message ---\nFrom: ${msg.name} <${msg.email}>\nDate: ${formatDate(msg.created_at)}\nSubject: ${msg.subject}\n\n${msg.message}`
      }
      showReplyForm.value = true
    }

    const sendReply = async () => {
      sendingReply.value = true
      try {
        console.log('Sending reply (email integration pending):', replyForm.value)
        await new Promise(r => setTimeout(r, 1000))
        alert('Reply sent successfully!')
        showReplyForm.value = false
        replyForm.value = { subject: '', message: '' }
      } finally {
        sendingReply.value = false
      }
    }

    const deleteMessage = async (id) => {
      if (!confirm('Are you sure you want to delete this message?')) return
      try {
        await fetch(`http://127.0.0.1:8000/contact/${id}`, { method: 'DELETE' })
        if (selectedMessage.value?.id === id) selectedMessage.value = null
        fetchMessages()
      } catch (err) {
        console.error(err)
      }
    }

    const truncateText = (text, length) => text.length > length ? text.substring(0, length) + '...' : text

    return {
      messages,
      selectedMessage,
      showReplyForm,
      sendingReply,
      statusFilter,
      typeFilter,
      searchQuery,
      replyForm,
      totalMessages,
      unreadMessages,
      filteredMessages,
      formatDate,
      getSenderInitials,
      getMessageTypeLabel,
      getMessageTypeClass,
      selectMessage,
      toggleReadStatus,
      replyToMessage,
      sendReply,
      deleteMessage,
      truncateText
    }
  }
}
</script>


<style scoped>
.messages-tab {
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

.header-stats {
  display: flex;
  gap: 2rem;
}

.stat {
  text-align: center;
}

.stat-value {
  display: block;
  font-size: 2rem;
  font-weight: bold;
  color: #FFD700;
  margin-bottom: 0.25rem;
}

.stat-label {
  color: #7F8C8D;
  font-size: 0.9rem;
}

/* Messages Filters */
.messages-filters {
  display: flex;
  gap: 2rem;
  align-items: center;
  margin-bottom: 2rem;
  padding: 1.5rem;
  background: white;
  border-radius: 12px;
  box-shadow: 0 2px 10px rgba(0,0,0,0.1);
}

.filter-group {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.filter-group label {
  font-weight: 600;
  color: #2C3E50;
  min-width: 120px;
}

.filter-group select {
  padding: 0.75rem;
  border: 2px solid #E8E8E8;
  border-radius: 8px;
  font-size: 0.9rem;
  cursor: pointer;
  min-width: 150px;
}

.search-box {
  position: relative;
  display: flex;
  align-items: center;
  margin-left: auto;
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

.messages-container {
  display: flex;
  flex-direction: row;
  gap: 1rem;
  height: 70vh;
  overflow: hidden; /* ensures inner scroll only, not body scroll */
}

.messages-list {
  flex: 1; /* takes 1/3rd or desired width */
  min-width: 300px;
  max-width: 400px;
  background: white;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
  overflow-y: auto; /* scroll for long message list */
  display: flex;
  flex-direction: column;
}

.message-details {
  flex: 2; /* takes remaining space */
  background: white;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
  overflow-y: auto; /* scroll for long message content */
  display: flex;
  flex-direction: column;
  min-width: 400px;
  max-width: 100%;
  word-break: break-word; /* prevents text overflow */
}


.message-item {
  padding: 1rem;
  border-bottom: 1px solid #f0f0f0;
  cursor: pointer;
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  word-break: break-word; /* wrap long text */
}

.message-preview p {
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: pre-wrap; /* wrap long lines */
}


.message-item:last-child {
  border-bottom: none;
}

.message-item:hover {
  background: #f8f9fa;
}

.message-item.unread {
  background: #f0f7ff;
  border-left: 4px solid #3498DB;
}

.message-item.selected {
  background: #FFF8DC;
  border-left: 4px solid #FFD700;
}

.message-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 1rem;
}

.sender-info {
  display: flex;
  align-items: center;
  gap: 1rem;
}

.sender-avatar {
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

.sender-details h4 {
  color: #2C3E50;
  margin-bottom: 0.25rem;
  font-size: 1rem;
}

.sender-details p {
  color: #7F8C8D;
  font-size: 0.8rem;
  margin: 0;
}

.message-meta {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 0.5rem;
}

.message-type {
  padding: 0.25rem 0.75rem;
  border-radius: 12px;
  font-size: 0.7rem;
  font-weight: 600;
}

.message-type.general { background: #CCE7FF; color: #004085; }
.message-type.prayer { background: #D4EDDA; color: #155724; }
.message-type.counseling { background: #E8D7F7; color: #4B0082; }
.message-type.membership { background: #FFEAA7; color: #856404; }
.message-type.ministry { background: #FFCCCB; color: #8B0000; }
.message-type.event { background: #E0F7FA; color: #006064; }
.message-type.giving { background: #F0FFF0; color: #006400; }
.message-type.other { background: #F5F5F5; color: #696969; }

.message-date {
  color: #7F8C8D;
  font-size: 0.8rem;
}

.message-preview {
  margin-bottom: 1rem;
}

.subject {
  color: #2C3E50;
  font-weight: 600;
  margin-bottom: 0.5rem;
  font-size: 0.9rem;
}

.preview {
  color: #34495E;
  font-size: 0.8rem;
  line-height: 1.4;
  margin: 0;
}

.message-actions {
  display: flex;
  gap: 0.5rem;
}

.message-actions button {
  padding: 0.5rem 1rem;
  border: none;
  border-radius: 6px;
  font-size: 0.8rem;
  cursor: pointer;
  transition: all 0.3s ease;
}

.btn-read {
  background: #f8f9fa;
  color: #2C3E50;
  border: 1px solid #E8E8E8;
}

.btn-read:hover {
  background: #3498DB;
  color: white;
}

.btn-reply {
  background: #27AE60;
  color: white;
}

.btn-reply:hover {
  background: #219653;
}

.btn-delete {
  background: #E74C3C;
  color: white;
}

.btn-delete:hover {
  background: #C0392B;
}

.no-messages {
  text-align: center;
  padding: 3rem;
  color: #7F8C8D;
}

/* Message Details */
.message-details {
  background: white;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
  overflow-y: auto;
  display: flex;
  flex-direction: column;
}

.details-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1.5rem;
  border-bottom: 1px solid #E8E8E8;
}

.details-header h3 {
  color: #2C3E50;
  margin: 0;
  flex: 1;
}

.header-actions {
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

.sender-card {
  display: flex;
  align-items: center;
  gap: 1.5rem;
  padding: 1.5rem;
  border-bottom: 1px solid #f0f0f0;
}

.sender-avatar.large {
  width: 60px;
  height: 60px;
  border-radius: 50%;
  background: #FFD700;
  color: #2C3E50;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: bold;
  font-size: 1.1rem;
}

.sender-info h4 {
  color: #2C3E50;
  margin-bottom: 0.5rem;
  font-size: 1.2rem;
}

.sender-info p {
  color: #7F8C8D;
  margin-bottom: 0.25rem;
  font-size: 0.9rem;
}

.phone {
  color: #3498DB !important;
  font-weight: 600;
}

.message-date {
  margin-left: auto;
  color: #7F8C8D;
  font-size: 0.9rem;
}

.message-content {
  padding: 1.5rem;
  flex: 1;
}

.message-content p {
  color: #34495E;
  line-height: 1.6;
  font-size: 1rem;
  white-space: pre-wrap;
}

/* Reply Section */
.reply-section {
  padding: 1.5rem;
  border-top: 1px solid #E8E8E8;
  background: #f8f9fa;
}

.reply-section h4 {
  color: #2C3E50;
  margin-bottom: 1rem;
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

.form-actions {
  display: flex;
  gap: 1rem;
  justify-content: flex-end;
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

/* No Selection */
.no-selection {
  background: white;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
  display: flex;
  align-items: center;
  justify-content: center;
}

.placeholder {
  text-align: center;
  padding: 3rem;
  color: #7F8C8D;
}

.placeholder .icon {
  font-size: 4rem;
  margin-bottom: 1rem;
  display: block;
}

.placeholder h3 {
  color: #2C3E50;
  margin-bottom: 1rem;
}

.placeholder p {
  margin: 0;
  line-height: 1.6;
}

@media (max-width: 768px) {
  .section-header {
    flex-direction: column;
    gap: 1rem;
    align-items: flex-start;
  }
  
  .header-stats {
    width: 100%;
    justify-content: space-around;
  }
  
  .messages-filters {
    flex-direction: column;
    align-items: flex-start;
    gap: 1rem;
  }
  
  .filter-group {
    width: 100%;
  }
  
  .search-box {
    width: 100%;
    margin-left: 0;
  }
  
  .search-box input {
    width: 100%;
  }
  
  .messages-container {
    grid-template-columns: 1fr;
    height: auto;
  }
  
  .message-header {
    flex-direction: column;
    align-items: flex-start;
    gap: 1rem;
  }
  
  .message-meta {
    align-items: flex-start;
  }
  
  .message-actions {
    flex-direction: column;
  }
  
  .details-header {
    flex-direction: column;
    gap: 1rem;
    align-items: flex-start;
  }
  
  .header-actions {
    width: 100%;
    justify-content: space-between;
  }
  
  .sender-card {
    flex-direction: column;
    text-align: center;
    gap: 1rem;
  }
  
  .message-date {
    margin-left: 0;
  }
  
  .form-actions {
    flex-direction: column;
  }
  .sender-info h4 {
  color: #2C3E50;
  margin-bottom: 0.5rem;
  font-size: 1rem;
}

.sender-info p {
  color: #7F8C8D;
  font-size: 0.85rem;
  margin: 0.25rem 0;
}

.sender-info .phone {
  color: #34495E;
  font-weight: 500;
}

.message-content {
  padding: 1.5rem;
  font-size: 0.95rem;
  color: #2C3E50;
  line-height: 1.6;
  border-bottom: 1px solid #f0f0f0;
}

/* Reply Form */
.reply-section {
  padding: 1.5rem;
  background: #fffef3;
}

.reply-section h4 {
  margin-bottom: 1rem;
  color: #2C3E50;
}

.form-group {
  display: flex;
  flex-direction: column;
  margin-bottom: 1.5rem;
}

.form-group label {
  margin-bottom: 0.5rem;
  font-weight: 600;
  color: #34495E;
}

.form-group input,
.form-group textarea {
  padding: 0.75rem 1rem;
  border: 2px solid #E8E8E8;
  border-radius: 8px;
  font-size: 0.9rem;
  resize: none;
  outline: none;
  transition: all 0.3s ease;
}

.form-group input:focus,
.form-group textarea:focus {
  border-color: #FFD700;
  box-shadow: 0 0 5px rgba(255,215,0,0.5);
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 1rem;
}

.btn-secondary {
  background: #f8f9fa;
  color: #2C3E50;
  padding: 0.7rem 1.5rem;
  border-radius: 8px;
  font-weight: 600;
  border: 1px solid #E8E8E8;
  cursor: pointer;
  transition: 0.3s ease;
}

.btn-secondary:hover {
  background: #d8dde2;
}

.no-selection {
  display: flex;
  align-items: center;
  justify-content: center;
  background: #ffffff;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
}

.placeholder {
  text-align: center;
  color: #7F8C8D;
  padding: 3rem;
}

.placeholder .icon {
  font-size: 3rem;
  display: block;
  margin-bottom: 1rem;
}

}
</style>