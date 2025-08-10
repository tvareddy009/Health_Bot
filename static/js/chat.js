// Modern Women's Health Chatbot JavaScript

let isProcessing = false;
const chatMessages = document.getElementById('chatMessages');
const messageInput = document.getElementById('messageInput');
const sendButton = document.getElementById('sendButton');
const chatForm = document.getElementById('chatForm');
const loadingOverlay = document.getElementById('loadingOverlay');

// Initialize
document.addEventListener('DOMContentLoaded', function() {
    messageInput.focus();
    loadChatHistory();
    
    // Add click functionality to example items
    document.querySelectorAll('.example-item').forEach(item => {
        item.addEventListener('click', function() {
            messageInput.value = this.textContent.replace(/"/g, '');
            messageInput.focus();
        });
    });
});

// Send message
async function sendMessage(event) {
    event.preventDefault();
    
    if (isProcessing) return;
    
    const message = messageInput.value.trim();
    if (!message) return;
    
    // Add user message
    addMessage(message, 'user');
    messageInput.value = '';
    isProcessing = true;
    updateSendButton(true);
    showLoading();
    
    try {
        const response = await fetch('/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message: message })
        });
        
        if (!response.ok) {
            throw new Error('Server error');
        }
        
        const data = await response.json();
        addMessage(data.response, 'assistant', data.category);
        
    } catch (error) {
        console.error('Error:', error);
        addMessage('Sorry, I encountered an error. Please try again.', 'assistant', 'error');
    } finally {
        hideLoading();
        isProcessing = false;
        updateSendButton(false);
        messageInput.focus();
    }
}

// Add message to chat with new structure
function addMessage(content, sender, category = null) {
    const messageItem = document.createElement('div');
    messageItem.className = `message-item ${sender}`;
    
    // Create avatar
    const avatar = document.createElement('div');
    avatar.className = 'message-avatar';
    avatar.innerHTML = sender === 'user' ? '<i class="fas fa-user"></i>' : '<i class="fas fa-robot"></i>';
    
    // Create message content container
    const messageContent = document.createElement('div');
    messageContent.className = 'message-content';
    
    // Create message bubble
    const bubble = document.createElement('div');
    bubble.className = 'message-bubble';
    
    // Format content
    const formattedContent = content
        .replace(/\n/g, '<br>')
        .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
        .replace(/\*(.*?)\*/g, '<em>$1</em>');
    
    bubble.innerHTML = formattedContent;
    
    // Add category badge for bot messages
    if (sender === 'assistant' && category && category !== 'general' && category !== 'error' && category !== 'age_and_problem_request') {
        const badge = document.createElement('span');
        badge.className = 'health-topic-badge';
        badge.textContent = category.replace('_', ' ');
        bubble.appendChild(badge);
    }
    
    // Create timestamp
    const timestamp = document.createElement('div');
    timestamp.className = 'message-time';
    timestamp.textContent = new Date().toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'});
    
    // Assemble message
    messageContent.appendChild(bubble);
    messageContent.appendChild(timestamp);
    messageItem.appendChild(avatar);
    messageItem.appendChild(messageContent);
    
    // Add to chat
    chatMessages.appendChild(messageItem);
    scrollToBottom();
}

// Update send button
function updateSendButton(disabled) {
    sendButton.disabled = disabled;
    sendButton.innerHTML = disabled ? 
        '<i class="fas fa-spinner fa-spin"></i>' : 
        '<i class="fas fa-paper-plane"></i>';
}

// Show/hide loading
function showLoading() {
    if (loadingOverlay) {
        loadingOverlay.style.display = 'flex';
    }
}

function hideLoading() {
    if (loadingOverlay) {
        loadingOverlay.style.display = 'none';
    }
}

// Scroll to bottom with smooth animation
function scrollToBottom() {
    setTimeout(() => {
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }, 100);
}

// Clear chat
async function clearChat() {
    if (!confirm('Start a new conversation? This will clear your chat history.')) return;
    
    try {
        const response = await fetch('/clear_history', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' }
        });
        
        if (response.ok) {
            // Remove all messages except the welcome message
            const messages = chatMessages.querySelectorAll('.message-item');
            messages.forEach((msg, index) => {
                if (index > 0) msg.remove();
            });
            messageInput.focus();
        }
    } catch (error) {
        console.error('Error clearing chat:', error);
    }
}

// Load chat history
async function loadChatHistory() {
    try {
        const response = await fetch('/get_history');
        if (response.ok) {
            const data = await response.json();
            const history = data.history || [];
            
            history.forEach(entry => {
                addMessage(entry.user, 'user');
                addMessage(entry.bot, 'assistant', entry.category);
            });
        }
    } catch (error) {
        console.error('Error loading history:', error);
    }
}

// Enhanced input handling
messageInput.addEventListener('keypress', function(e) {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendMessage(e);
    }
});

// Handle form submission
chatForm.addEventListener('submit', sendMessage);

// Auto-resize input on mobile
if (window.innerWidth <= 768) {
    messageInput.addEventListener('input', function() {
        this.style.height = 'auto';
        this.style.height = (this.scrollHeight) + 'px';
    });
}