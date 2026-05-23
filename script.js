// Chat functionality
const chatForm = document.getElementById('chatForm');
const messageInput = document.getElementById('messageInput');
const sendBtn = document.getElementById('sendBtn');
const chatMessages = document.getElementById('chatMessages');
const fileInput = document.getElementById('fileInput');
const fileLabel = document.querySelector('.file-label');
const fileName = document.getElementById('fileName');
const statusIndicator = document.getElementById('statusIndicator');
const statusText = document.getElementById('statusText');
const loadingSpinner = document.getElementById('loadingSpinner');

let selectedFile = null;

// Handle file selection
fileLabel.addEventListener('click', () => {
    fileInput.click();
});

fileInput.addEventListener('change', (e) => {
    const file = e.target.files[0];
    if (file) {
        selectedFile = file;
        fileName.textContent = `📄 ${file.name}`;
    }
});

// Handle form submission
chatForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const message = messageInput.value.trim();
    
    if (!message) {
        return;
    }
    
    // Add user message to chat
    addMessageToChat(message, 'user');
    messageInput.value = '';
    
    // Show loading indicator
    showStatus('Processing your question...');
    
    try {
        // Send to backend
        const response = await sendMessageToBackend(message, selectedFile);
        
        // Add bot response to chat
        if (response.success) {
            addMessageToChat(response.message, 'bot');
            selectedFile = null;
            fileName.textContent = '';
        } else {
            addMessageToChat(`Sorry, I encountered an error: ${response.error}`, 'bot');
        }
    } catch (error) {
        console.error('Error:', error);
        addMessageToChat('Sorry, I encountered an error while processing your request. Please try again.', 'bot');
    } finally {
        hideStatus();
    }
});

// Add message to chat display
function addMessageToChat(message, sender) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}-message`;
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    
    // Convert markdown-like formatting to HTML
    contentDiv.innerHTML = formatMessage(message);
    
    messageDiv.appendChild(contentDiv);
    chatMessages.appendChild(messageDiv);
    
    // Scroll to bottom
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Format message with basic markdown support
function formatMessage(message) {
    return message
        .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
        .replace(/\*(.*?)\*/g, '<em>$1</em>')
        .replace(/\n/g, '<br>')
        .replace(/`(.*?)`/g, '<code style="background: rgba(0,0,0,0.1); padding: 2px 4px; border-radius: 3px;">$1</code>');
}

// Send message to backend
async function sendMessageToBackend(message, file) {
    const formData = new FormData();
    formData.append('message', message);
    
    if (file) {
        formData.append('file', file);
    }
    
    const response = await fetch('/api/chat', {
        method: 'POST',
        body: formData
    });
    
    if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
    }
    
    return await response.json();
}

// Show status indicator
function showStatus(message) {
    statusText.textContent = message;
    statusIndicator.classList.remove('hidden');
    loadingSpinner.classList.remove('hidden');
}

// Hide status indicator
function hideStatus() {
    statusIndicator.classList.add('hidden');
    loadingSpinner.classList.add('hidden');
}

// Suggest a question (from quick links)
function suggestQuestion(question) {
    messageInput.value = question;
    messageInput.focus();
    chatForm.dispatchEvent(new Event('submit'));
}

// Focus input on page load
document.addEventListener('DOMContentLoaded', () => {
    messageInput.focus();
    
    // Log that the page is ready
    console.log('College Chatbot initialized and ready!');
});

// Handle enter key to send message
messageInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        chatForm.dispatchEvent(new Event('submit'));
    }
});

// Disable send button while processing
chatForm.addEventListener('submit', () => {
    sendBtn.disabled = true;
});

// Re-enable send button after response
const originalFetch = window.fetch;
window.fetch = function(...args) {
    return originalFetch.apply(this, args).finally(() => {
        sendBtn.disabled = false;
    });
};
