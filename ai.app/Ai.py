from flask import Flask, render_template_string, request, jsonify
import random
import time

app = Flask(__name__)

# HTML template with JS/CSS
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Python AI App</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        .message-enter {
            animation: messageEnter 0.3s ease-out;
        }
        
        @keyframes messageEnter {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .typing-indicator span {
            inline-size: 8px;
            margin: 0 2px;
            background-color: #9ca3af;
            border-radius: 50%;
            display: inline-block;
            opacity: 0.4;
        }
        .typing-indicator span:nth-child(1) { animation: 1s blink infinite; }
        .typing-indicator span:nth-child(2) { animation: 1s blink infinite 0.2s; }
        .typing-indicator span:nth-child(3) { animation: 1s blink infinite 0.4s; }
        @keyframes blink { 50% { opacity: 1; } }
        
        #chatContainer {
            scroll-behavior: smooth;
        }
    </style>
</head>
<body class="bg-gray-100">
    <div class="flex flex-col h-screen max-w-3xl mx-auto bg-white shadow-lg">
        <!-- Header -->
        <header class="p-4 bg-indigo-600 text-white">
            <h1 class="text-xl font-bold">Python AI Assistant</h1>
        </header>
        
        <!-- Chat area -->
        <div id="chatContainer" class="flex-1 p-4 overflow-y-auto space-y-4">
            <div class="flex items-start message-enter">
                <img src="https://placehold.co/40x40" 
                     alt="Python logo with AI elements in blue and yellow colors" 
                     class="w-10 h-10 mr-3 rounded-full">
                <div class="max-w-[80%] px-4 py-2 bg-gray-200 rounded-lg">
                    <p>Hello! I'm your Python-powered AI assistant. Ask me anything!</p>
                </div>
            </div>
        </div>
        
        <!-- Input area -->
        <div class="p-4 border-t border-gray-300">
            <form id="chatForm" class="flex space-x-2">
                <input type="text" id="userInput" 
                       placeholder="Type your message..." 
                       class="flex-1 p-2 border rounded-lg focus:outline-none focus:ring-2 focus:ring-indigo-500"
                       required>
                <button type="submit" class="px-4 py-2 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700">
                    Send
                </button>
            </form>
        </div>
    </div>

    <script>
        const chatForm = document.getElementById('chatForm');
        const userInput = document.getElementById('userInput');
        const chatContainer = document.getElementById('chatContainer');
        
        chatForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const message = userInput.value.trim();
            if (!message) return;
            
            // Add user message
            addMessage(message, 'user');
            userInput.value = '';
            
            // Show typing indicator
            const typingId = showTypingIndicator();
            
            try {
                const response = await fetch('/chat', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ message: message })
                });
                
                const data = await response.json();
                removeTypingIndicator(typingId);
                addMessage(data.response, 'ai');
            } catch (error) {
                removeTypingIndicator(typingId);
                addMessage("Sorry, I encountered an error.", 'ai');
                console.error('Error:', error);
            }
        });
        
        function addMessage(text, sender) {
            const messageDiv = document.createElement('div');
            messageDiv.className = `flex message-enter ${sender === 'user' ? 'justify-end' : 'items-start'}`;
            
            if (sender === 'ai') {
                messageDiv.innerHTML = `
                    <img src="https://placehold.co/40x40" 
                         alt="Python logo with AI elements in blue and yellow colors"
                         class="w-10 h-10 mr-3 rounded-full">
                    <div class="max-w-[80%] px-4 py-2 bg-gray-200 rounded-lg">
                        <p>${text}</p>
                    </div>
                `;
            } else {
                messageDiv.innerHTML = `
                    <div class="max-w-[80%] px-4 py-2 bg-indigo-600 text-white rounded-lg">
                        <p>${text}</p>
                    </div>
                `;
            }
            
            chatContainer.appendChild(messageDiv);
            chatContainer.scrollTop = chatContainer.scrollHeight;
        }
        
        function showTypingIndicator() {
            const id = 'typing-' + Date.now();
            const typingDiv = document.createElement('div');
            typingDiv.className = 'flex items-start message-enter';
            typingDiv.id = id;
            typingDiv.innerHTML = `
                <img src="https://placehold.co/40x40" 
                     alt="Python logo with AI elements in blue and yellow colors"
                     class="w-10 h-10 mr-3 rounded-full">
                <div class="max-w-[80%] px-4 py-2 bg-gray-200 rounded-lg">
                    <div class="typing-indicator">
                        <span></span><span></span><span></span>
                    </div>
                </div>
            `;
            chatContainer.appendChild(typingDiv);
            chatContainer.scrollTop = chatContainer.scrollHeight;
            return id;
        }
        
        function removeTypingIndicator(id) {
            const element = document.getElementById(id);
            if (element) {
                element.remove();
            }
        }
    </script>
</body>
</html>
"""

# AI response generation logic
def generate_response(user_input):
    responses = [
        f"I understand you're asking about '{user_input}'. That's an interesting topic!",
        f"Thanks for your message: '{user_input}'. Here's what I think about that...",
        f"Regarding '{user_input}', I can provide some information about that.",
        "That's a great question! Let me think about that for a moment...",
        "I'm analyzing your request now. Please wait a moment...",
        "Interesting point! Here's my perspective on that matter."
    ]
    
    # Simple response logic - in a real app you'd use an actual AI model
    time.sleep(1)  # Simulate processing time
    
    if user_input.lower() in ["hello", "hi", "hey"]:
        return "Hello there! How can I assist you today?"
    elif user_input.lower() in ["okay"]:
        return "thanks you."
    elif "python" in user_input.lower():
        return "Python is a great programming language! Did you know it's named after Monty Python?"
    elif user_input.lower() in [
    "bye", "goodbye", "see you", "see ya", "farewell", "later",
    "ciao", "adios", "take care", "peace", "quit", "exit", 
    "end", "see you later", "talk to you later", "bye bye",
    "catch you later", "so long", "signing off", "hasta la vista"
]:
        return random.choice([
            "Goodbye! Feel free to come back if you have more questions.",
            "See you soon! Take care.",
            "Bye! Hope to chat again later.",
            "Farewell, my friend.",
            "Later! Wishing you a great day.",
            "Take care! Until next time.",
            "Goodbye! May your day be awesome.",
            "It was nice chatting with you. See you around!",
            "See you later, alligator 🐊.",
            "Until we meet again, stay safe!",
            "So long! Have a fantastic day.",
            "Catch you later!",
            "Bye-bye! Don’t forget to smile 😄.",
            "Parting is such sweet sorrow… but see you soon!",
            "Logging off… but my heart will miss you ❤️.",
            "Thanks for stopping by! Come back anytime.",
            "Goodbye! May success follow you everywhere.",
            "Alright, time to say goodbye. Be well!",
            "We’ll meet again on the data highway.",
            "Safe travels, wherever you go!"
        ])
    else:
        return random.choice(responses)

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get('message', '')
    ai_response = generate_response(user_message)
    return jsonify({'response': ai_response})

if __name__ == '__main__':
    app.run(debug=True)
