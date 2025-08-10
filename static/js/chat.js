// Women's Health Chatbot JavaScript

// Global variables
let isProcessing = false;
const chatMessages = document.getElementById('chatMessages');
const messageInput = document.getElementById('messageInput');
const sendButton = document.getElementById('sendButton');
const chatForm = document.getElementById('chatForm');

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
    
    try {
        // Show loading indicator
        const loadingMessage = addLoadingMessage();
        
        // Send request to server
        const response = await fetch('/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ message: message })
        });
        
        // Remove loading message
        removeLoadingMessage(loadingMessage);
        
        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.error || 'Server error occurred');
        }
        
        const data = await response.json();
        
        // Add bot response to chat
        addMessage(data.response, 'bot', data.category, data.disclaimer);
        
    } catch (error) {
        console.error('Error sending message:', error);
        removeLoadingMessage();
        addMessage(
            'I apologize, but I encountered an error. Please try again. If the problem persists, please check your internet connection.',
            'bot',
            'error',
            false
        );
    } finally {
        isProcessing = false;
        updateSendButton(false);
        messageInput.focus();
    }
}

// Add message to chat
function addMessage(content, sender, category = null, hasDisclaimer = false) {
    const messageContainer = document.createElement('div');
    messageContainer.className = `message-container ${sender}-message`;
    
    const messageBubble = document.createElement('div');
    messageBubble.className = 'message-bubble';
    
    const messageHeader = document.createElement('div');
    messageHeader.className = 'message-header';
    
    const icon = document.createElement('i');
    icon.className = sender === 'user' ? 'fas fa-user text-light' : 'fas fa-robot text-primary';
    
    const senderName = document.createElement('span');
    senderName.className = 'message-sender';
    senderName.textContent = sender === 'user' ? 'You' : 'Health Assistant';
    
    const messageTime = document.createElement('span');
    messageTime.className = 'message-time';
    messageTime.textContent = new Date().toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'});
    
    messageHeader.appendChild(icon);
    messageHeader.appendChild(senderName);
    messageHeader.appendChild(messageTime);
    
    const messageContent = document.createElement('div');
    messageContent.className = 'message-content';
    
    // Format message content (convert line breaks to HTML)
    const formattedContent = content.replace(/\n/g, '<br>');
    messageContent.innerHTML = formattedContent;
    
    messageBubble.appendChild(messageHeader);
    messageBubble.appendChild(messageContent);
    
    // Add category badge for bot messages
    if (sender === 'bot' && category && category !== 'general' && category !== 'error') {
        const categoryBadge = document.createElement('span');
        categoryBadge.className = 'health-topic-badge';
        categoryBadge.textContent = category.replace('_', ' ').toUpperCase();
        messageHeader.appendChild(categoryBadge);
    }
    
    messageContainer.appendChild(messageBubble);
    chatMessages.appendChild(messageContainer);
    
    // Scroll to bottom
    scrollToBottom();
}

// Add loading message
function addLoadingMessage() {
    const messageContainer = document.createElement('div');
    messageContainer.className = 'message-container bot-message loading';
    messageContainer.id = 'loadingMessage';
    
    const messageBubble = document.createElement('div');
    messageBubble.className = 'message-bubble';
    
    const messageContent = document.createElement('div');
    messageContent.className = 'message-content';
    messageContent.innerHTML = '<i class="fas fa-typing text-primary"></i> Thinking...';
    
    messageBubble.appendChild(messageContent);
    messageContainer.appendChild(messageBubble);
    chatMessages.appendChild(messageContainer);
    
    scrollToBottom();
    return messageContainer;
}

// Remove loading message
function removeLoadingMessage(loadingMessage = null) {
    const loading = loadingMessage || document.getElementById('loadingMessage');
    if (loading) {
        loading.remove();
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
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Show error message
function showError(message) {
    const errorAlert = document.createElement('div');
    errorAlert.className = 'alert alert-danger alert-dismissible fade show';
    errorAlert.innerHTML = `
        <i class="fas fa-exclamation-circle me-2"></i>
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
    `;
    
    // Insert after navbar
    const navbar = document.querySelector('.navbar');
    navbar.parentNode.insertBefore(errorAlert, navbar.nextSibling);
    
    // Auto-remove after 5 seconds
    setTimeout(() => {
        if (errorAlert.parentNode) {
            errorAlert.remove();
        }
    }, 5000);
}

// Clear chat function
async function clearChat() {
    if (confirm('Are you sure you want to clear the chat history?')) {
        try {
            const response = await fetch('/clear_history', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                }
            });
            
            if (response.ok) {
                // Clear chat messages except welcome message
                const messages = chatMessages.querySelectorAll('.message-container:not(.bot-message:first-child)');
                messages.forEach(message => message.remove());
                
                messageInput.focus();
            } else {
                showError('Failed to clear chat history.');
            }
        } catch (error) {
            console.error('Error clearing chat:', error);
            showError('Error clearing chat history.');
        }
    }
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

// Handle Enter key in input
messageInput.addEventListener('keypress', function(e) {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendMessage(e);
    }
});

// Handle form submission
chatForm.addEventListener('submit', sendMessage);
