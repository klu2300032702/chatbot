// ============================================================================
// ULTIMATE AI CHATBOT - INTERACTIVE JAVASCRIPT
// API Integration, UI State Management, Real-time Messaging
// ============================================================================

// ==================== Configuration ====================
const API_BASE_URL = 'http://localhost:5000';
const TOAST_DURATION = 4000;
const TYPING_DELAY = 500;

// ==================== State Management ====================
let isWaitingForResponse = false;
let conversationHistory = [];

// ==================== DOM Elements ====================
const elements = {
    messageInput: document.getElementById('messageInput'),
    sendButton: document.getElementById('sendButton'),
    chatMessages: document.getElementById('chatMessages'),
    typingIndicator: document.getElementById('typingIndicator'),
    statsModal: document.getElementById('statsModal'),
    statsContent: document.getElementById('statsContent'),
    themeToggle: document.getElementById('themeToggle'),
    resetButton: document.getElementById('resetButton'),
    statsButton: document.getElementById('statsButton')
};

// ==================== Initialization ====================
document.addEventListener('DOMContentLoaded', () => {
    console.log('🚀 Initializing chatbot interface...');
    console.log('📍 API URL:', API_BASE_URL);
    
    // Check if all elements exist
    if (!elements.messageInput) console.error('❌ messageInput not found!');
    if (!elements.sendButton) console.error('❌ sendButton not found!');
    if (!elements.chatMessages) console.error('❌ chatMessages not found!');
    
    initializeEventListeners();
    loadThemePreference();
    
    // Check server status after a short delay
    setTimeout(() => {
        checkServerStatus();
    }, 1000);
    
    focusInput();
    console.log('✅ Chatbot initialized successfully!');
    console.log('💡 Try typing a message and pressing Enter!');
});

// ==================== Server Status Check ====================
async function checkServerStatus() {
    try {
        console.log('🔍 Checking server status...');
        const response = await fetch(`${API_BASE_URL}/stats`, {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
            }
        });
        
        if (response.ok) {
            console.log('✅ Server is running!');
            showToast('🟢 Connected to chatbot server!', 'success');
        } else {
            console.warn('⚠️ Server responded with error:', response.status);
            showToast('⚠️ Server connection issue. Try restarting: python app.py', 'warning');
        }
    } catch (error) {
        console.error('❌ Server is not running:', error);
        showToast('❌ Server offline! Run: python app.py in terminal', 'error');
        
        // Add warning message to chat
        const warningDiv = document.createElement('div');
        warningDiv.className = 'server-warning';
        warningDiv.innerHTML = `
            <div style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); color: white; padding: 1.5rem; border-radius: 1rem; margin: 1rem; text-align: center; box-shadow: 0 8px 32px rgba(245, 87, 108, 0.3);">
                <h3 style="margin-bottom: 0.5rem;">⚠️ Server Not Running</h3>
                <p style="margin-bottom: 1rem;">Please start the Flask server to use the chatbot.</p>
                <code style="background: rgba(0,0,0,0.2); padding: 0.5rem 1rem; border-radius: 0.5rem; display: inline-block;">python app.py</code>
            </div>
        `;
        elements.chatMessages.insertBefore(warningDiv, elements.chatMessages.firstChild);
    }
}

// ==================== Event Listeners ====================
function initializeEventListeners() {
    // Send message on button click
    if (elements.sendButton) {
        elements.sendButton.addEventListener('click', (e) => {
            e.preventDefault();
            console.log('🖱️ Send button clicked');
            handleSendMessage();
        });
    } else {
        console.error('❌ Send button not found! Check HTML id="sendButton"');
    }
    
    // Send message on Enter key (Shift+Enter for new line)
    if (elements.messageInput) {
        // Use both keydown and keyup for better browser compatibility
        elements.messageInput.addEventListener('keydown', (e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                console.log('⌨️ Enter key pressed (keydown)');
                handleSendMessage();
            }
        });
    } else {
        console.error('❌ Message input not found! Check HTML id="messageInput"');
    }
    
    // Auto-resize textarea
    elements.messageInput.addEventListener('input', () => {
        autoResizeTextarea(elements.messageInput);
    });
    
    // Theme toggle
    elements.themeToggle.addEventListener('click', toggleTheme);
    
    // Statistics button
    elements.statsButton.addEventListener('click', showStatistics);
    
    // Reset conversation button
    elements.resetButton.addEventListener('click', resetConversation);
    
    // Close modal on background click
    elements.statsModal.addEventListener('click', (e) => {
        if (e.target === elements.statsModal) {
            closeModal();
        }
    });
    
    // Close modal button
    document.querySelector('.modal-close').addEventListener('click', closeModal);
    
    // Close modal on Escape key
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && elements.statsModal.classList.contains('show')) {
            closeModal();
        }
    });
}

// ==================== Message Handling ====================
async function handleSendMessage() {
    const message = elements.messageInput.value.trim();
    
    console.log('📤 Attempting to send message:', message);
    
    // Validation
    if (!message) {
        showToast('Please enter a message', 'warning');
        return;
    }
    
    if (isWaitingForResponse) {
        showToast('Please wait for the current response', 'info');
        return;
    }
    
    // Clear input and reset height
    elements.messageInput.value = '';
    autoResizeTextarea(elements.messageInput);
    
    // Add user message to chat
    addMessage(message, 'user');
    
    // Show typing indicator
    showTypingIndicator();
    
    // Disable send button
    isWaitingForResponse = true;
    elements.sendButton.disabled = true;
    
    try {
        console.log('🌐 Sending request to:', `${API_BASE_URL}/chat`);
        
        // Send message to API
        const response = await fetch(`${API_BASE_URL}/chat`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ message: message })
        });
        
        console.log('📥 Received response status:', response.status);
        
        if (!response.ok) {
            const errorText = await response.text();
            console.error('❌ HTTP Error:', response.status, errorText);
            throw new Error(`Server error (${response.status}). Make sure Flask server is running!`);
        }
        
        const data = await response.json();
        console.log('✅ Response data:', data);
        
        // Simulate slight delay for better UX
        await new Promise(resolve => setTimeout(resolve, TYPING_DELAY));
        
        if (data.success) {
            // Add bot response to chat
            addMessage(data.response, 'bot', data.confidence, data.method);
            
            // Store in conversation history
            conversationHistory.push({
                user: message,
                bot: data.response,
                confidence: data.confidence,
                timestamp: new Date().toISOString()
            });
        } else {
            throw new Error(data.error || 'Unknown error occurred');
        }
        
    } catch (error) {
        console.error('❌ Error sending message:', error);
        console.error('❌ Error stack:', error.stack);
        
        // Check if it's a network error
        if (error.message.includes('Failed to fetch') || error.message.includes('NetworkError') || error.name === 'TypeError') {
            const errorMsg = '❌ Cannot connect to server! Please run: python app.py';
            console.error(errorMsg);
            showToast(errorMsg, 'error');
            addMessage('❌ Server connection failed. Please start the Flask server first:\n\n1. Open terminal in your project folder\n2. Run: python app.py\n3. Refresh this page', 'bot', 0, 'error');
        } else {
            showToast('Failed: ' + error.message, 'error');
            addMessage('Sorry, error occurred: ' + error.message, 'bot', 0, 'error');
        }
    } finally {
        // Hide typing indicator and enable send button
        hideTypingIndicator();
        isWaitingForResponse = false;
        elements.sendButton.disabled = false;
        focusInput();
    }
}

// ==================== Message Display ====================
function addMessage(text, sender, confidence = null, method = null) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}-message`;
    
    // Avatar
    const avatarDiv = document.createElement('div');
    avatarDiv.className = 'message-avatar';
    avatarDiv.innerHTML = sender === 'bot' ? '<i class="fas fa-robot"></i>' : '<i class="fas fa-user"></i>';
    
    // Content
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    
    const textDiv = document.createElement('div');
    textDiv.className = 'message-text';
    textDiv.textContent = text;
    
    // Add confidence badge for bot messages
    if (sender === 'bot' && confidence !== null) {
        const confidenceBadge = createConfidenceBadge(confidence);
        textDiv.appendChild(confidenceBadge);
    }
    
    contentDiv.appendChild(textDiv);
    messageDiv.appendChild(avatarDiv);
    messageDiv.appendChild(contentDiv);
    
    // Remove welcome message if it exists
    const welcomeMessage = document.querySelector('.welcome-message');
    if (welcomeMessage) {
        welcomeMessage.remove();
    }
    
    elements.chatMessages.appendChild(messageDiv);
    scrollToBottom();
}

function createConfidenceBadge(confidence) {
    const badge = document.createElement('span');
    badge.className = 'confidence-badge';
    
    const percentage = Math.round(confidence * 100);
    
    if (confidence >= 0.8) {
        badge.classList.add('confidence-high');
        badge.innerHTML = `<i class="fas fa-check-circle"></i> ${percentage}% confident`;
    } else if (confidence >= 0.5) {
        badge.classList.add('confidence-medium');
        badge.innerHTML = `<i class="fas fa-info-circle"></i> ${percentage}% confident`;
    } else {
        badge.classList.add('confidence-low');
        badge.innerHTML = `<i class="fas fa-question-circle"></i> ${percentage}% confident`;
    }
    
    return badge;
}

// ==================== Suggestion Chips ====================
function sendSuggestion(text) {
    console.log('🎯 Suggestion clicked:', text);
    
    if (isWaitingForResponse) {
        console.warn('⚠️ Still waiting for response');
        showToast('Please wait for the current response', 'info');
        return;
    }
    
    // Set the input value and send
    elements.messageInput.value = text;
    console.log('✅ Input set to:', text);
    handleSendMessage();
}

// Make function globally accessible for onclick handlers
window.sendSuggestion = sendSuggestion;
console.log('✅ sendSuggestion function registered globally');

// ==================== Typing Indicator ====================
function showTypingIndicator() {
    elements.typingIndicator.classList.remove('hidden');
    scrollToBottom();
}

function hideTypingIndicator() {
    elements.typingIndicator.classList.add('hidden');
}

// ==================== Statistics ====================
async function showStatistics() {
    elements.statsModal.classList.add('show');
    elements.statsContent.innerHTML = `
        <div class="loading-spinner">
            <i class="fas fa-spinner fa-spin"></i>
            <p>Loading statistics...</p>
        </div>
    `;
    
    try {
        const response = await fetch(`${API_BASE_URL}/stats`);
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        
        if (data.success) {
            displayStatistics(data.stats);
        } else {
            throw new Error(data.error || 'Failed to load statistics');
        }
        
    } catch (error) {
        console.error('Error loading statistics:', error);
        elements.statsContent.innerHTML = `
            <div style="text-align: center; padding: 2rem; color: var(--error-color);">
                <i class="fas fa-exclamation-triangle" style="font-size: 3rem; margin-bottom: 1rem;"></i>
                <p>Failed to load statistics</p>
                <p style="font-size: 0.875rem; color: var(--text-secondary); margin-top: 0.5rem;">${error.message}</p>
            </div>
        `;
    }
}

function displayStatistics(stats) {
    const statsHTML = `
        <div class="stat-card">
            <span class="stat-label"><i class="fas fa-comments"></i> Total Interactions</span>
            <span class="stat-value">${stats.total_interactions || 0}</span>
        </div>
        <div class="stat-card">
            <span class="stat-label"><i class="fas fa-database"></i> Training Examples</span>
            <span class="stat-value">${stats.training_examples || 0}</span>
        </div>
        <div class="stat-card">
            <span class="stat-label"><i class="fas fa-brain"></i> Learned Patterns</span>
            <span class="stat-value">${stats.learned_patterns || 0}</span>
        </div>
        <div class="stat-card">
            <span class="stat-label"><i class="fas fa-chart-line"></i> Average Confidence</span>
            <span class="stat-value">${Math.round((stats.average_confidence || 0) * 100)}%</span>
        </div>
        <div class="stat-card">
            <span class="stat-label"><i class="fas fa-trophy"></i> High Confidence Responses</span>
            <span class="stat-value">${stats.high_confidence_count || 0}</span>
        </div>
        <div class="stat-card">
            <span class="stat-label"><i class="fas fa-lightbulb"></i> Learning Rate</span>
            <span class="stat-value">${Math.round((stats.learning_rate || 0) * 100)}%</span>
        </div>
    `;
    
    elements.statsContent.innerHTML = statsHTML;
}

// ==================== Reset Conversation ====================
async function resetConversation() {
    if (!confirm('Are you sure you want to reset the conversation? This will clear all messages.')) {
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE_URL}/reset`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            }
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        
        if (data.success) {
            // Clear chat messages
            elements.chatMessages.innerHTML = '';
            
            // Reset conversation history
            conversationHistory = [];
            
            // Add welcome message back
            location.reload();
            
            showToast('Conversation reset successfully', 'success');
        } else {
            throw new Error(data.error || 'Failed to reset conversation');
        }
        
    } catch (error) {
        console.error('Error resetting conversation:', error);
        showToast('Failed to reset conversation', 'error');
    }
}

// ==================== Modal Functions ====================
function closeModal() {
    elements.statsModal.classList.remove('show');
}

// ==================== Theme Management ====================
function toggleTheme() {
    const body = document.body;
    const isDark = body.classList.toggle('dark-theme');
    
    // Update icon
    const icon = elements.themeToggle.querySelector('i');
    icon.className = isDark ? 'fas fa-sun' : 'fas fa-moon';
    
    // Save preference
    localStorage.setItem('theme', isDark ? 'dark' : 'light');
    
    showToast(`${isDark ? 'Dark' : 'Light'} theme activated`, 'info');
}

function loadThemePreference() {
    const savedTheme = localStorage.getItem('theme');
    const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
    
    if (savedTheme === 'dark' || (!savedTheme && prefersDark)) {
        document.body.classList.add('dark-theme');
        const icon = elements.themeToggle.querySelector('i');
        icon.className = 'fas fa-sun';
    }
}

// ==================== Toast Notifications ====================
function showToast(message, type = 'info') {
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    
    let icon = 'fa-info-circle';
    if (type === 'success') icon = 'fa-check-circle';
    else if (type === 'error') icon = 'fa-exclamation-circle';
    else if (type === 'warning') icon = 'fa-exclamation-triangle';
    
    toast.innerHTML = `
        <div class="toast-icon">
            <i class="fas ${icon}"></i>
        </div>
        <div class="toast-content">
            <p>${message}</p>
        </div>
    `;
    
    const container = document.getElementById('toastContainer');
    container.appendChild(toast);
    
    // Remove after duration
    setTimeout(() => {
        toast.style.animation = 'toastSlide 0.3s ease reverse';
        setTimeout(() => toast.remove(), 300);
    }, TOAST_DURATION);
}

// ==================== Utility Functions ====================
function scrollToBottom() {
    setTimeout(() => {
        elements.chatMessages.scrollTop = elements.chatMessages.scrollHeight;
    }, 100);
}

function focusInput() {
    // Only focus if the input is not already focused to prevent cursor blinking
    if (document.activeElement !== elements.messageInput) {
        elements.messageInput.focus();
    }
}

function autoResizeTextarea(textarea) {
    textarea.style.height = 'auto';
    textarea.style.height = Math.min(textarea.scrollHeight, 150) + 'px';
}

// ==================== Error Handling ====================
window.addEventListener('error', (event) => {
    console.error('Global error:', event.error);
});

window.addEventListener('unhandledrejection', (event) => {
    console.error('Unhandled promise rejection:', event.reason);
});

// ==================== Service Worker (Optional for PWA) ====================
if ('serviceWorker' in navigator) {
    // Uncomment to enable PWA features
    // navigator.serviceWorker.register('/service-worker.js')
    //     .then(reg => console.log('Service Worker registered:', reg))
    //     .catch(err => console.log('Service Worker registration failed:', err));
}

console.log('🚀 Ultimate AI Chatbot loaded successfully!');
