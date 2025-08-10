// Modern Women's Health Chatbot JavaScript

// Global variables
let isProcessing = false;
const chatMessages = document.getElementById('chatMessages');
const messageInput = document.getElementById('messageInput');
const sendButton = document.getElementById('sendButton');
const chatForm = document.getElementById('chatForm');
const loadingOverlay = document.getElementById('loadingOverlay');

// Initialize chat functionality
document.addEventListener('DOMContentLoaded', function() {
    // Focus on input
    messageInput.focus();
    
    // Auto-resize text area on mobile
    if (window.innerWidth <= 768) {
        messageInput.addEventListener('input', function() {
            this.style.height = 'auto';
            this.style.height = (this.scrollHeight) + 'px';
        });
    }
    
    // Load chat history if available
    loadChatHistory();
    
    // Add smooth scrolling behavior
    chatMessages.style.scrollBehavior = 'smooth';
});

// Send message function
async function sendMessage(event) {
    event.preventDefault();
    
    if (isProcessing) {
        return;
    }
    
    const message = messageInput.value.trim();
    
    if (!message) {
        showError('Please enter a message.');
        return;
    }
    
    // Add user message to chat
    addMessage(message, 'user');
    messageInput.value = '';
    isProcessing = true;
    updateSendButton(true);
    
    // Show modern loading overlay
    showLoadingOverlay();
    
    try {
        // Send request to server
        const response = await fetch('/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ message: message })
        });
        
        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.error || 'Server error occurred');
        }
        
        const data = await response.json();
        
        // Add bot response to chat
        addMessage(data.response, 'bot', data.category, data.disclaimer);
        
    } catch (error) {
        console.error('Error sending message:', error);
        addMessage(
            'I apologize, but I encountered an error. Please try again. If the problem persists, please check your internet connection.',
            'bot',
            'error',
            false
        );
    } finally {
        hideLoadingOverlay();
        isProcessing = false;
        updateSendButton(false);
        messageInput.focus();
    }
}

// Add message to chat with new modern structure
function addMessage(content, sender, category = null, hasDisclaimer = false) {
    const messageWrapper = document.createElement('div');
    messageWrapper.className = `message-wrapper ${sender}`;
    
    // Create avatar
    const messageAvatar = document.createElement('div');
    messageAvatar.className = 'message-avatar';
    
    const avatarIcon = document.createElement('i');
    avatarIcon.className = sender === 'user' ? 'fas fa-user' : 'fas fa-robot';
    messageAvatar.appendChild(avatarIcon);
    
    // Create message bubble
    const messageBubble = document.createElement('div');
    messageBubble.className = 'message-bubble';
    
    const messageHeader = document.createElement('div');
    messageHeader.className = 'message-header';
    
    const senderName = document.createElement('span');
    senderName.className = 'sender-name';
    senderName.textContent = sender === 'user' ? 'You' : 'Health Assistant';
    
    const messageTime = document.createElement('span');
    messageTime.className = 'message-time';
    messageTime.textContent = new Date().toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'});
    
    messageHeader.appendChild(senderName);
    
    // Add category badge for bot messages
    if (sender === 'bot' && category && category !== 'general' && category !== 'error') {
        const categoryBadge = document.createElement('span');
        categoryBadge.className = 'health-topic-badge';
        categoryBadge.textContent = category.replace('_', ' ').toUpperCase();
        messageHeader.appendChild(categoryBadge);
    }
    
    messageHeader.appendChild(messageTime);
    
    const messageContent = document.createElement('div');
    messageContent.className = 'message-content';
    
    // Format message content (convert line breaks to HTML and handle lists)
    const formattedContent = content
        .replace(/\n/g, '<br>')
        .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
        .replace(/\*(.*?)\*/g, '<em>$1</em>');
    
    messageContent.innerHTML = formattedContent;
    
    messageBubble.appendChild(messageHeader);
    messageBubble.appendChild(messageContent);
    
    messageWrapper.appendChild(messageAvatar);
    messageWrapper.appendChild(messageBubble);
    
    chatMessages.appendChild(messageWrapper);
    
    // Scroll to bottom
    scrollToBottom();
}

// Show loading overlay
function showLoadingOverlay() {
    if (loadingOverlay) {
        loadingOverlay.style.display = 'flex';
    }
}

// Hide loading overlay
function hideLoadingOverlay() {
    if (loadingOverlay) {
        loadingOverlay.style.display = 'none';
    }
}

// Update send button state
function updateSendButton(disabled) {
    sendButton.disabled = disabled;
    if (disabled) {
        sendButton.innerHTML = '<i class="fas fa-spinner fa-spin"></i>';
    } else {
        sendButton.innerHTML = '<i class="fas fa-paper-plane"></i>';
    }
}

// Scroll to bottom of chat
function scrollToBottom() {
    setTimeout(() => {
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }, 100);
}

// Show error message with modern styling
function showError(message) {
    const errorWrapper = document.createElement('div');
    errorWrapper.className = 'message-wrapper bot';
    
    const errorAvatar = document.createElement('div');
    errorAvatar.className = 'message-avatar';
    errorAvatar.innerHTML = '<i class="fas fa-exclamation-triangle"></i>';
    errorAvatar.style.background = 'linear-gradient(135deg, #e74c3c, #c0392b)';
    
    const errorBubble = document.createElement('div');
    errorBubble.className = 'message-bubble';
    errorBubble.style.background = 'rgba(231, 76, 60, 0.1)';
    errorBubble.style.border = '1px solid rgba(231, 76, 60, 0.2)';
    errorBubble.style.color = '#e74c3c';
    
    const errorHeader = document.createElement('div');
    errorHeader.className = 'message-header';
    errorHeader.innerHTML = `
        <span class="sender-name">System</span>
        <span class="message-time">${new Date().toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'})}</span>
    `;
    
    const errorContent = document.createElement('div');
    errorContent.className = 'message-content';
    errorContent.innerHTML = `<i class="fas fa-exclamation-circle me-2"></i>${message}`;
    
    errorBubble.appendChild(errorHeader);
    errorBubble.appendChild(errorContent);
    errorWrapper.appendChild(errorAvatar);
    errorWrapper.appendChild(errorBubble);
    
    chatMessages.appendChild(errorWrapper);
    scrollToBottom();
    
    // Auto-remove after 5 seconds
    setTimeout(() => {
        if (errorWrapper.parentNode) {
            errorWrapper.remove();
        }
    }, 5000);
}

// Clear chat function
async function clearChat() {
    if (confirm('Are you sure you want to start a new chat? This will clear your conversation history.')) {
        try {
            const response = await fetch('/clear_history', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                }
            });
            
            if (response.ok) {
                // Clear chat messages except welcome message
                const messages = chatMessages.querySelectorAll('.message-wrapper:not(.bot:first-child)');
                messages.forEach(message => message.remove());
                
                messageInput.focus();
                
                // Show success message
                showSuccessMessage('Chat history cleared. How can I help you today?');
            } else {
                showError('Failed to clear chat history.');
            }
        } catch (error) {
            console.error('Error clearing chat:', error);
            showError('Error clearing chat history.');
        }
    }
}

// Show success message
function showSuccessMessage(message) {
    const successWrapper = document.createElement('div');
    successWrapper.className = 'message-wrapper bot';
    
    const successAvatar = document.createElement('div');
    successAvatar.className = 'message-avatar';
    successAvatar.innerHTML = '<i class="fas fa-check-circle"></i>';
    successAvatar.style.background = 'linear-gradient(135deg, #27ae60, #2ecc71)';
    
    const successBubble = document.createElement('div');
    successBubble.className = 'message-bubble';
    successBubble.style.background = 'rgba(39, 174, 96, 0.1)';
    successBubble.style.border = '1px solid rgba(39, 174, 96, 0.2)';
    successBubble.style.color = '#27ae60';
    
    const successContent = document.createElement('div');
    successContent.className = 'message-content';
    successContent.innerHTML = `<i class="fas fa-check-circle me-2"></i>${message}`;
    
    successBubble.appendChild(successContent);
    successWrapper.appendChild(successAvatar);
    successWrapper.appendChild(successBubble);
    
    chatMessages.appendChild(successWrapper);
    scrollToBottom();
    
    // Auto-remove after 3 seconds
    setTimeout(() => {
        if (successWrapper.parentNode) {
            successWrapper.remove();
        }
    }, 3000);
}

// Load chat history
async function loadChatHistory() {
    try {
        const response = await fetch('/get_history');
        
        if (response.ok) {
            const data = await response.json();
            const history = data.history || [];
            
            // Add messages from history
            history.forEach(entry => {
                addMessage(entry.user, 'user');
                addMessage(entry.bot, 'bot', entry.category);
            });
        }
    } catch (error) {
        console.error('Error loading chat history:', error);
        // Continue without history - not critical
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

// Add input focus effects
messageInput.addEventListener('focus', function() {
    this.parentElement.style.boxShadow = '0 4px 20px rgba(102, 126, 234, 0.15)';
});

messageInput.addEventListener('blur', function() {
    this.parentElement.style.boxShadow = '0 4px 15px rgba(0, 0, 0, 0.08)';
});

// Smooth animations for topic cards
document.addEventListener('DOMContentLoaded', function() {
    const topicCards = document.querySelectorAll('.topic-card');
    topicCards.forEach(card => {
        card.addEventListener('click', function() {
            this.style.transform = 'scale(0.95)';
            setTimeout(() => {
                this.style.transform = 'translateY(-5px)';
            }, 150);
        });
    });
});
