// AADI Web Interface - JavaScript for mobile-friendly interaction

class AADIWebApp {
    constructor() {
        this.isInitialized = false;
        this.isLoading = false;
        this.masterName = 'Master';
        this.conversationHistory = [];
        
        this.initializeElements();
        this.bindEvents();
        this.setupAutoResize();
    }
    
    initializeElements() {
        // Main elements
        this.welcomeScreen = document.getElementById('welcomeScreen');
        this.chatInterface = document.getElementById('chatInterface');
        this.masterNameInput = document.getElementById('masterName');
        this.initBtn = document.getElementById('initBtn');
        
        // Chat elements
        this.chatMessages = document.getElementById('chatMessages');
        this.messageInput = document.getElementById('messageInput');
        this.sendBtn = document.getElementById('sendBtn');
        this.statusBtn = document.getElementById('statusBtn');
        this.clearBtn = document.getElementById('clearBtn');
        
        // Status elements
        this.statusIndicator = document.getElementById('statusIndicator');
        this.statusModal = document.getElementById('statusModal');
        this.statusContent = document.getElementById('statusContent');
        this.closeStatusModal = document.getElementById('closeStatusModal');
        
        // Loading and notifications
        this.loadingOverlay = document.getElementById('loadingOverlay');
        this.toastContainer = document.getElementById('toastContainer');
    }
    
    bindEvents() {
        // Initialization
        this.initBtn.addEventListener('click', () => this.initializeAADI());
        this.masterNameInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.initializeAADI();
        });
        
        // Chat functionality
        this.sendBtn.addEventListener('click', () => this.sendMessage());
        this.messageInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                this.sendMessage();
            }
        });
        
        // Status and controls
        this.statusBtn.addEventListener('click', () => this.showStatus());
        this.clearBtn.addEventListener('click', () => this.clearHistory());
        this.closeStatusModal.addEventListener('click', () => this.hideStatus());
        
        // Modal close on outside click
        this.statusModal.addEventListener('click', (e) => {
            if (e.target === this.statusModal) this.hideStatus();
        });
        
        // Auto-focus message input when chat is ready
        this.messageInput.addEventListener('focus', () => {
            this.scrollToBottom();
        });
    }
    
    setupAutoResize() {
        // Auto-resize textarea
        this.messageInput.addEventListener('input', () => {
            this.messageInput.style.height = 'auto';
            this.messageInput.style.height = Math.min(this.messageInput.scrollHeight, 120) + 'px';
        });
    }
    
    async initializeAADI() {
        const masterName = this.masterNameInput.value.trim() || 'Master';
        this.masterName = masterName;
        
        this.showLoading('Initializing AADI...');
        
        try {
            const response = await fetch('/api/initialize', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ master_name: masterName })
            });
            
            const result = await response.json();
            
            if (result.success) {
                this.isInitialized = true;
                this.updateStatusIndicator('online');
                this.showChatInterface();
                this.showToast('AADI initialized successfully!', 'success');
                this.setWelcomeTime();
            } else {
                throw new Error(result.error || 'Failed to initialize AADI');
            }
        } catch (error) {
            console.error('Initialization error:', error);
            this.showToast('Failed to initialize AADI: ' + error.message, 'error');
        } finally {
            this.hideLoading();
        }
    }
    
    async sendMessage() {
        if (!this.isInitialized) {
            this.showToast('Please initialize AADI first', 'warning');
            return;
        }
        
        const message = this.messageInput.value.trim();
        if (!message) return;
        
        // Add user message to chat
        this.addMessage(message, 'user');
        this.messageInput.value = '';
        this.messageInput.style.height = 'auto';
        
        // Show loading
        this.showLoading('AADI is thinking...');
        this.sendBtn.disabled = true;
        
        try {
            const response = await fetch('/api/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ message: message })
            });
            
            const result = await response.json();
            
            if (result.success) {
                // Add AADI response to chat
                this.addMessage(result.response, 'aadi');
                this.conversationHistory.push({
                    user: message,
                    aadi: result.response,
                    timestamp: result.timestamp
                });
            } else {
                throw new Error(result.error || 'Failed to get response');
            }
        } catch (error) {
            console.error('Chat error:', error);
            this.addMessage('Sorry, I encountered an error: ' + error.message, 'aadi');
            this.showToast('Error communicating with AADI', 'error');
        } finally {
            this.hideLoading();
            this.sendBtn.disabled = false;
            this.messageInput.focus();
        }
    }
    
    addMessage(content, sender) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${sender}-message`;
        
        const avatar = document.createElement('div');
        avatar.className = 'message-avatar';
        avatar.innerHTML = sender === 'user' ? '<i class="fas fa-user"></i>' : '<i class="fas fa-robot"></i>';
        
        const messageContent = document.createElement('div');
        messageContent.className = 'message-content';
        
        const messageText = document.createElement('div');
        messageText.className = 'message-text';
        messageText.innerHTML = this.formatMessage(content);
        
        const messageTime = document.createElement('div');
        messageTime.className = 'message-time';
        messageTime.textContent = new Date().toLocaleTimeString();
        
        messageContent.appendChild(messageText);
        messageContent.appendChild(messageTime);
        
        messageDiv.appendChild(avatar);
        messageDiv.appendChild(messageContent);
        
        this.chatMessages.appendChild(messageDiv);
        this.scrollToBottom();
    }
    
    formatMessage(content) {
        // Format AADI responses with proper styling
        return content
            .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
            .replace(/\*(.*?)\*/g, '<em>$1</em>')
            .replace(/\[(.*?)\]/g, '<span class="emotion-tag">$1</span>')
            .replace(/✅/g, '<span class="checkmark">✅</span>')
            .replace(/❌/g, '<span class="crossmark">❌</span>')
            .replace(/\n/g, '<br>');
    }
    
    async showStatus() {
        this.statusContent.innerHTML = '<div class="loading">Loading status...</div>';
        this.statusModal.classList.add('show');
        
        try {
            const response = await fetch('/api/status');
            const result = await response.json();
            
            if (result.success) {
                this.displayStatus(result.status);
            } else {
                throw new Error(result.error || 'Failed to get status');
            }
        } catch (error) {
            this.statusContent.innerHTML = `<div class="error">Error loading status: ${error.message}</div>`;
        }
    }
    
    displayStatus(status) {
        if (!status) {
            this.statusContent.innerHTML = '<div class="error">No status available</div>';
            return;
        }
        
        this.statusContent.innerHTML = `
            <div class="status-grid">
                <div class="status-item">
                    <label>Master:</label>
                    <span>${status.master_name}</span>
                </div>
                <div class="status-item">
                    <label>Conversations:</label>
                    <span>${status.conversation_count}</span>
                </div>
                <div class="status-item">
                    <label>Tasks Completed:</label>
                    <span>${status.tasks_completed}</span>
                </div>
                <div class="status-item">
                    <label>Session Duration:</label>
                    <span>${status.session_duration}</span>
                </div>
                <div class="status-item">
                    <label>Current Emotion:</label>
                    <span class="emotion-tag">${status.current_emotion}</span>
                </div>
            </div>
        `;
    }
    
    async clearHistory() {
        if (!confirm('Are you sure you want to clear the conversation history?')) {
            return;
        }
        
        try {
            const response = await fetch('/api/clear', { method: 'POST' });
            const result = await response.json();
            
            if (result.success) {
                this.chatMessages.innerHTML = '';
                this.conversationHistory = [];
                this.addMessage(
                    '[cheerful] **AADI STANDBY MODE** - History cleared! I\'m ready for your next request.',
                    'aadi'
                );
                this.showToast('History cleared successfully', 'success');
            } else {
                throw new Error(result.error || 'Failed to clear history');
            }
        } catch (error) {
            this.showToast('Error clearing history: ' + error.message, 'error');
        }
    }
    
    showChatInterface() {
        this.welcomeScreen.style.display = 'none';
        this.chatInterface.style.display = 'flex';
        
        // Update chat title
        document.getElementById('chatTitle').textContent = `AADI Chat - ${this.masterName}`;
        document.getElementById('chatSubtitle').textContent = 'Ready to assist you';
        
        // Focus message input
        setTimeout(() => {
            this.messageInput.focus();
        }, 100);
    }
    
    updateStatusIndicator(status) {
        const statusDot = this.statusIndicator.querySelector('.status-dot');
        const statusText = this.statusIndicator.querySelector('.status-text');
        
        statusDot.className = `status-dot ${status}`;
        statusText.textContent = status === 'online' ? 'Online' : 'Offline';
    }
    
    showLoading(message = 'Loading...') {
        this.isLoading = true;
        this.loadingOverlay.querySelector('p').textContent = message;
        this.loadingOverlay.classList.add('show');
    }
    
    hideLoading() {
        this.isLoading = false;
        this.loadingOverlay.classList.remove('show');
    }
    
    showToast(message, type = 'info') {
        const toast = document.createElement('div');
        toast.className = `toast ${type}`;
        
        const icon = type === 'success' ? 'check-circle' : 
                    type === 'error' ? 'exclamation-circle' : 
                    type === 'warning' ? 'exclamation-triangle' : 'info-circle';
        
        toast.innerHTML = `
            <i class="fas fa-${icon}"></i>
            <span>${message}</span>
        `;
        
        this.toastContainer.appendChild(toast);
        
        // Auto-remove after 5 seconds
        setTimeout(() => {
            if (toast.parentNode) {
                toast.parentNode.removeChild(toast);
            }
        }, 5000);
    }
    
    hideStatus() {
        this.statusModal.classList.remove('show');
    }
    
    scrollToBottom() {
        setTimeout(() => {
            this.chatMessages.scrollTop = this.chatMessages.scrollHeight;
        }, 100);
    }
    
    setWelcomeTime() {
        const welcomeTime = document.getElementById('welcomeTime');
        if (welcomeTime) {
            welcomeTime.textContent = new Date().toLocaleTimeString();
        }
    }
}

// Initialize the app when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    window.aadiApp = new AADIWebApp();
    
    // Add some CSS for emotion tags and formatting
    const style = document.createElement('style');
    style.textContent = `
        .emotion-tag {
            background: #f0f9ff;
            color: #0369a1;
            padding: 2px 6px;
            border-radius: 4px;
            font-size: 0.9em;
            font-weight: 500;
        }
        
        .checkmark {
            color: #10b981;
        }
        
        .crossmark {
            color: #ef4444;
        }
        
        .status-grid {
            display: grid;
            gap: 16px;
        }
        
        .status-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 12px;
            background: #f8fafc;
            border-radius: 8px;
        }
        
        .status-item label {
            font-weight: 500;
            color: #64748b;
        }
        
        .status-item span {
            font-weight: 600;
            color: #1e293b;
        }
        
        .error {
            color: #ef4444;
            text-align: center;
            padding: 20px;
        }
        
        .loading {
            text-align: center;
            padding: 20px;
            color: #64748b;
        }
        
        @media (max-width: 768px) {
            .status-item {
                flex-direction: column;
                align-items: flex-start;
                gap: 4px;
            }
        }
    `;
    document.head.appendChild(style);
});

// Handle page visibility changes
document.addEventListener('visibilitychange', () => {
    if (document.hidden) {
        // Page is hidden
        console.log('AADI page hidden');
    } else {
        // Page is visible
        console.log('AADI page visible');
        if (window.aadiApp && window.aadiApp.isInitialized) {
            // Refresh status if needed
            window.aadiApp.updateStatusIndicator('online');
        }
    }
});

// Handle online/offline status
window.addEventListener('online', () => {
    if (window.aadiApp) {
        window.aadiApp.updateStatusIndicator('online');
        window.aadiApp.showToast('Connection restored', 'success');
    }
});

window.addEventListener('offline', () => {
    if (window.aadiApp) {
        window.aadiApp.updateStatusIndicator('offline');
        window.aadiApp.showToast('Connection lost', 'warning');
    }
});
