// Simple Women's Health Chatbot JavaScript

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
        addMessage(data.response, 'bot', data.category);
        
    } catch (error) {
        console.error('Error:', error);
        addMessage('Sorry, I encountered an error. Please try again.', 'bot', 'error');
    } finally {
        hideLoading();
        isProcessing = false;
        updateSendButton(false);
        messageInput.focus();
    }
}

// Add message to chat
function addMessage(content, sender, category = null) {
    const messageWrapper = document.createElement('div');
    messageWrapper.className = `message-wrapper ${sender}`;
    
    if (sender === 'user') {
        const bubble = document.createElement('div');
        bubble.className = 'message-bubble user ms-auto';
        bubble.innerHTML = content;
        
        const time = document.createElement('div');
        time.className = 'message-time text-end';
        time.textContent = new Date().toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'});
        
        messageWrapper.appendChild(bubble);
        messageWrapper.appendChild(time);
    } else {
        const flexDiv = document.createElement('div');
        flexDiv.className = 'd-flex';
        
        const iconDiv = document.createElement('div');
        iconDiv.className = 'bg-light rounded p-2 me-2';
        iconDiv.innerHTML = '<i class="fas fa-robot text-primary"></i>';
        
        const contentDiv = document.createElement('div');
        contentDiv.className = 'flex-grow-1';
        
        const bubble = document.createElement('div');
        bubble.className = 'message-bubble bot';
        bubble.innerHTML = content.replace(/\n/g, '<br>');
        
        if (category && category !== 'general' && category !== 'error') {
            const badge = document.createElement('span');
            badge.className = 'health-topic-badge';
            badge.textContent = category.replace('_', ' ').toUpperCase();
            bubble.appendChild(badge);
        }
        
        const time = document.createElement('div');
        time.className = 'message-time';
        time.textContent = new Date().toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'});
        
        contentDiv.appendChild(bubble);
        contentDiv.appendChild(time);
        flexDiv.appendChild(iconDiv);
        flexDiv.appendChild(contentDiv);
        messageWrapper.appendChild(flexDiv);
    }
    
    chatMessages.appendChild(messageWrapper);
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
    loadingOverlay.classList.remove('d-none');
}

function hideLoading() {
    loadingOverlay.classList.add('d-none');
}

// Scroll to bottom
function scrollToBottom() {
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Clear chat
async function clearChat() {
    if (!confirm('Clear chat history?')) return;
    
    try {
        const response = await fetch('/clear_history', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' }
        });
        
        if (response.ok) {
            const messages = chatMessages.querySelectorAll('.message-wrapper');
            messages.forEach((msg, index) => {
                if (index > 0) msg.remove(); // Keep welcome message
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
                addMessage(entry.bot, 'bot', entry.category);
            });
        }
    } catch (error) {
        console.error('Error loading history:', error);
    }
}

// Event listeners
messageInput.addEventListener('keypress', function(e) {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendMessage(e);
    }
});

chatForm.addEventListener('submit', sendMessage);