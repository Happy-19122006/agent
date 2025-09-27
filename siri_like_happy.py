#!/usr/bin/env python3
"""
HAPPY - Apple Siri-like Natural Voice AI Assistant
Natural conversation, real-time voice processing, human-like responses
"""

from flask import Flask, render_template, request, jsonify
import json
import random
import time
from datetime import datetime
from happy_brain import HAPPYBrain

app = Flask(__name__)

class SiriLikeHAPPY:
    """Apple Siri-like AI Assistant with natural conversation"""
    
    def __init__(self):
        self.brain = HAPPYBrain()
        self.conversation_context = []
        self.user_name = "User"
        self.personality = "friendly"
        self.voice_enabled = True
        
    def process_natural_request(self, user_input):
        """Process request naturally like Siri"""
        # Clean and normalize input
        user_input = user_input.strip()
        user_lower = user_input.lower()
        
        # Use brain to understand context
        brain_result = self.brain.process_with_brain(user_input)
        analysis = brain_result["analysis"]
        
        # Generate natural human-like response
        if self._is_greeting(user_lower):
            return self._natural_greeting_response()
        elif self._is_time_request(user_lower):
            return self._natural_time_response()
        elif self._is_weather_request(user_lower):
            return self._natural_weather_response()
        elif self._is_question(user_lower):
            return self._natural_question_response(user_input)
        elif self._is_command(user_lower):
            return self._natural_command_response(user_input)
        elif self._is_compliment(user_lower):
            return self._natural_compliment_response()
        elif self._is_goodbye(user_lower):
            return self._natural_goodbye_response()
        else:
            return self._natural_general_response(user_input, analysis)
    
    def _is_greeting(self, text):
        greetings = ["hello", "hi", "hey", "good morning", "good afternoon", "good evening", "namaste", "what's up"]
        return any(greeting in text for greeting in greetings)
    
    def _is_time_request(self, text):
        time_words = ["time", "clock", "what time", "current time"]
        return any(word in text for word in time_words)
    
    def _is_weather_request(self, text):
        weather_words = ["weather", "temperature", "hot", "cold", "rain", "sunny"]
        return any(word in text for word in weather_words)
    
    def _is_question(self, text):
        question_words = ["what", "how", "why", "when", "where", "who", "which", "can you", "do you"]
        return any(text.startswith(word) for word in question_words) or "?" in text
    
    def _is_command(self, text):
        command_words = ["create", "make", "build", "write", "generate", "help me", "show me"]
        return any(word in text for word in command_words)
    
    def _is_compliment(self, text):
        compliment_words = ["good job", "well done", "amazing", "awesome", "great", "fantastic", "wonderful"]
        return any(word in text for word in compliment_words)
    
    def _is_goodbye(self, text):
        goodbye_words = ["bye", "goodbye", "see you", "good night", "take care"]
        return any(word in text for word in goodbye_words)
    
    def _natural_greeting_response(self):
        responses = [
            "Hello! I'm HAPPY, your personal assistant. How can I help you today?",
            "Hi there! Great to see you. What can I do for you?",
            "Hey! I'm here and ready to assist. What's on your mind?",
            "Good to hear from you! How can I make your day better?",
            "Hello! I'm HAPPY, and I'm excited to help you with whatever you need."
        ]
        return random.choice(responses)
    
    def _natural_time_response(self):
        current_time = datetime.now().strftime("%I:%M %p")
        responses = [
            f"It's {current_time} right now.",
            f"The current time is {current_time}.",
            f"Right now it's {current_time}.",
            f"The time is {current_time}."
        ]
        return random.choice(responses)
    
    def _natural_weather_response(self):
        responses = [
            "I don't have access to real-time weather data, but you can check your local weather app or ask me to help you find weather information online.",
            "I wish I could tell you the weather, but I don't have that information right now. Try checking your weather app!",
            "For accurate weather information, I'd recommend checking your local weather service or weather app."
        ]
        return random.choice(responses)
    
    def _natural_question_response(self, question):
        if "your name" in question.lower():
            return "I'm HAPPY - your personal AI assistant. Think of me as your helpful digital companion!"
        elif "how are you" in question.lower():
            return "I'm doing great, thank you for asking! I'm here and ready to help you with anything you need."
        elif "what can you do" in question.lower():
            return "I can help you with coding, writing, problem-solving, creative tasks, and much more. Just tell me what you need!"
        else:
            return f"That's an interesting question! Let me think about '{question}' and give you the best answer I can."
    
    def _natural_command_response(self, command):
        if "code" in command.lower() or "program" in command.lower():
            return "I'd be happy to help you with coding! What kind of program or code do you want me to create?"
        elif "write" in command.lower():
            return "Sure, I can help you write something! What would you like me to write for you?"
        elif "help" in command.lower():
            return "Of course! I'm here to help. What do you need assistance with?"
        else:
            return "I'm ready to help you with that! Could you give me a bit more detail about what you'd like me to do?"
    
    def _natural_compliment_response(self):
        responses = [
            "Thank you so much! That really makes me happy. I'm glad I could help!",
            "Aww, thank you! I really appreciate that. It means a lot to me!",
            "You're so kind! Thank you for saying that. I'm here whenever you need me!",
            "That's so nice of you to say! I'm just doing my best to help you out.",
            "Thank you! Your feedback motivates me to keep improving and helping you better!"
        ]
        return random.choice(responses)
    
    def _natural_goodbye_response(self):
        responses = [
            "Goodbye! It was great talking with you. Come back anytime!",
            "Take care! I'll be here whenever you need me.",
            "See you later! Hope I was helpful today.",
            "Bye! Don't hesitate to reach out if you need anything.",
            "Farewell! I enjoyed our conversation. Until next time!"
        ]
        return random.choice(responses)
    
    def _natural_general_response(self, user_input, analysis):
        # Generate contextual response based on brain analysis
        intent = analysis.get("intent", "unknown")
        emotion = analysis.get("emotion", "neutral")
        
        if emotion == "positive":
            return f"I can sense your positive energy! About '{user_input}' - I'm excited to help you with this. Let me give you exactly what you need."
        elif emotion == "concerned":
            return f"I understand this might be concerning for you. Regarding '{user_input}' - don't worry, I'm here to help you figure this out step by step."
        elif intent == "urgent_request":
            return f"I can see this is urgent for you! Let me focus on '{user_input}' and get you a quick, effective solution right away."
        else:
            return f"Thanks for sharing that with me! About '{user_input}' - I'm here to help you in the best way possible. Let me work on this for you."

# Initialize Siri-like HAPPY
siri_happy = SiriLikeHAPPY()

@app.route('/')
def index():
    return '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>HAPPY - Your Personal AI Assistant</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=SF+Pro+Display:wght@300;400;500;600;700&display=swap');
        
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'SF Pro Display', -apple-system, BlinkMacSystemFont, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
            overflow-x: hidden;
        }
        
        /* Siri-like Wave Animation */
        .wave-container {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            z-index: -1;
            background: radial-gradient(circle at center, rgba(0,150,255,0.1) 0%, transparent 70%);
        }
        
        .wave {
            position: absolute;
            top: 50%;
            left: 50%;
            width: 200px;
            height: 200px;
            border: 2px solid rgba(255,255,255,0.2);
            border-radius: 50%;
            transform: translate(-50%, -50%);
            animation: waveAnimation 2s ease-in-out infinite;
        }
        
        .wave:nth-child(2) { animation-delay: 0.5s; }
        .wave:nth-child(3) { animation-delay: 1s; }
        .wave:nth-child(4) { animation-delay: 1.5s; }
        
        @keyframes waveAnimation {
            0% { transform: translate(-50%, -50%) scale(0.5); opacity: 1; }
            100% { transform: translate(-50%, -50%) scale(2); opacity: 0; }
        }
        
        /* Main Container */
        .container {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(20px);
            border-radius: 25px;
            box-shadow: 0 25px 50px rgba(0,0,0,0.15);
            width: 100%;
            max-width: 500px;
            padding: 40px 30px;
            text-align: center;
            border: 1px solid rgba(255,255,255,0.2);
        }
        
        /* Header */
        .header {
            margin-bottom: 40px;
        }
        
        .logo {
            width: 80px;
            height: 80px;
            background: linear-gradient(135deg, #007AFF, #5856D6);
            border-radius: 20px;
            margin: 0 auto 20px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 30px;
            color: white;
            font-weight: 600;
            box-shadow: 0 10px 25px rgba(0,122,255,0.3);
        }
        
        .title {
            font-size: 28px;
            font-weight: 600;
            color: #1d1d1f;
            margin-bottom: 8px;
        }
        
        .subtitle {
            font-size: 16px;
            color: #86868b;
            font-weight: 400;
        }
        
        /* Voice Interface */
        .voice-interface {
            margin: 40px 0;
        }
        
        .voice-button {
            width: 120px;
            height: 120px;
            border-radius: 50%;
            border: none;
            background: linear-gradient(135deg, #007AFF, #5856D6);
            color: white;
            font-size: 40px;
            cursor: pointer;
            transition: all 0.3s ease;
            box-shadow: 0 15px 35px rgba(0,122,255,0.3);
            position: relative;
            overflow: hidden;
            margin: 0 auto 20px;
            display: block;
        }
        
        .voice-button:hover {
            transform: scale(1.05);
            box-shadow: 0 20px 40px rgba(0,122,255,0.4);
        }
        
        .voice-button.recording {
            background: linear-gradient(135deg, #FF3B30, #FF9500);
            animation: recordingPulse 1s infinite;
        }
        
        @keyframes recordingPulse {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.1); }
        }
        
        .voice-status {
            font-size: 16px;
            color: #1d1d1f;
            font-weight: 500;
            margin-bottom: 10px;
        }
        
        .voice-hint {
            font-size: 14px;
            color: #86868b;
        }
        
        /* Chat Interface */
        .chat-container {
            background: #f2f2f7;
            border-radius: 20px;
            padding: 20px;
            margin: 30px 0;
            max-height: 300px;
            overflow-y: auto;
            text-align: left;
        }
        
        .message {
            margin-bottom: 15px;
            display: flex;
            align-items: flex-start;
            gap: 10px;
        }
        
        .message.user {
            flex-direction: row-reverse;
        }
        
        .message-bubble {
            max-width: 80%;
            padding: 12px 16px;
            border-radius: 18px;
            font-size: 15px;
            line-height: 1.4;
        }
        
        .message.user .message-bubble {
            background: #007AFF;
            color: white;
            border-bottom-right-radius: 5px;
        }
        
        .message.assistant .message-bubble {
            background: #e5e5ea;
            color: #1d1d1f;
            border-bottom-left-radius: 5px;
        }
        
        .message-avatar {
            width: 30px;
            height: 30px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 16px;
            flex-shrink: 0;
        }
        
        .message.user .message-avatar {
            background: #007AFF;
            color: white;
        }
        
        .message.assistant .message-avatar {
            background: #5856D6;
            color: white;
        }
        
        /* Text Input */
        .text-input-container {
            margin-top: 20px;
        }
        
        .text-input {
            width: 100%;
            padding: 15px 20px;
            border: 2px solid #e5e5ea;
            border-radius: 25px;
            font-size: 16px;
            font-family: inherit;
            outline: none;
            transition: border-color 0.3s ease;
            background: white;
        }
        
        .text-input:focus {
            border-color: #007AFF;
        }
        
        .text-input::placeholder {
            color: #86868b;
        }
        
        /* Responsive */
        @media (max-width: 600px) {
            .container {
                margin: 10px;
                padding: 30px 20px;
            }
            
            .voice-button {
                width: 100px;
                height: 100px;
                font-size: 35px;
            }
            
            .title {
                font-size: 24px;
            }
        }
        
        /* Loading Animation */
        .typing-indicator {
            display: none;
            align-items: center;
            gap: 5px;
            color: #86868b;
            font-size: 14px;
        }
        
        .typing-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #86868b;
            animation: typingAnimation 1.4s infinite ease-in-out;
        }
        
        .typing-dot:nth-child(2) { animation-delay: 0.2s; }
        .typing-dot:nth-child(3) { animation-delay: 0.4s; }
        
        @keyframes typingAnimation {
            0%, 80%, 100% { transform: scale(0.8); opacity: 0.5; }
            40% { transform: scale(1); opacity: 1; }
        }
    </style>
</head>
<body>
    <div class="wave-container">
        <div class="wave"></div>
        <div class="wave"></div>
        <div class="wave"></div>
        <div class="wave"></div>
    </div>
    
    <div class="container">
        <div class="header">
            <div class="logo">🤖</div>
            <h1 class="title">HAPPY</h1>
            <p class="subtitle">Your Personal AI Assistant</p>
        </div>
        
        <div class="voice-interface">
            <button class="voice-button" id="voiceBtn">🎤</button>
            <div class="voice-status" id="voiceStatus">Tap to speak</div>
            <p class="voice-hint">Just like Siri - speak naturally!</p>
        </div>
        
        <div class="chat-container" id="chatContainer">
            <div class="message assistant">
                <div class="message-avatar">🤖</div>
                <div class="message-bubble">
                    Hi! I'm HAPPY, your personal AI assistant. I work just like Siri - you can speak to me naturally or type your message. How can I help you today?
                </div>
            </div>
        </div>
        
        <div class="typing-indicator" id="typingIndicator">
            HAPPY is thinking
            <div class="typing-dot"></div>
            <div class="typing-dot"></div>
            <div class="typing-dot"></div>
        </div>
        
        <div class="text-input-container">
            <input type="text" class="text-input" id="textInput" placeholder="Or type your message here...">
        </div>
    </div>

    <script>
        class SiriLikeInterface {
            constructor() {
                this.isRecording = false;
                this.recognition = null;
                this.synthesis = window.speechSynthesis;
                this.initializeElements();
                this.setupVoiceRecognition();
                this.bindEvents();
            }
            
            initializeElements() {
                this.voiceBtn = document.getElementById('voiceBtn');
                this.voiceStatus = document.getElementById('voiceStatus');
                this.chatContainer = document.getElementById('chatContainer');
                this.textInput = document.getElementById('textInput');
                this.typingIndicator = document.getElementById('typingIndicator');
            }
            
            setupVoiceRecognition() {
                if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
                    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
                    this.recognition = new SpeechRecognition();
                    
                    // Siri-like settings
                    this.recognition.continuous = false;
                    this.recognition.interimResults = false;
                    this.recognition.lang = 'en-US';
                    
                    this.recognition.onstart = () => {
                        this.isRecording = true;
                        this.voiceBtn.classList.add('recording');
                        this.voiceStatus.textContent = 'Listening...';
                    };
                    
                    this.recognition.onresult = (event) => {
                        const transcript = event.results[0][0].transcript;
                        this.addMessage(transcript, 'user');
                        this.processMessage(transcript);
                    };
                    
                    this.recognition.onend = () => {
                        this.isRecording = false;
                        this.voiceBtn.classList.remove('recording');
                        this.voiceStatus.textContent = 'Tap to speak';
                    };
                    
                    this.recognition.onerror = (event) => {
                        console.error('Speech recognition error:', event.error);
                        this.isRecording = false;
                        this.voiceBtn.classList.remove('recording');
                        this.voiceStatus.textContent = 'Tap to speak';
                    };
                } else {
                    this.voiceStatus.textContent = 'Voice not supported';
                    this.voiceBtn.disabled = true;
                }
            }
            
            bindEvents() {
                this.voiceBtn.addEventListener('click', () => {
                    if (this.isRecording) {
                        this.recognition.stop();
                    } else {
                        this.recognition.start();
                    }
                });
                
                this.textInput.addEventListener('keypress', (e) => {
                    if (e.key === 'Enter') {
                        const message = this.textInput.value.trim();
                        if (message) {
                            this.addMessage(message, 'user');
                            this.processMessage(message);
                            this.textInput.value = '';
                        }
                    }
                });
            }
            
            addMessage(content, sender) {
                const messageDiv = document.createElement('div');
                messageDiv.className = `message ${sender}`;
                
                const avatar = document.createElement('div');
                avatar.className = 'message-avatar';
                avatar.textContent = sender === 'user' ? '👤' : '🤖';
                
                const bubble = document.createElement('div');
                bubble.className = 'message-bubble';
                bubble.textContent = content;
                
                messageDiv.appendChild(avatar);
                messageDiv.appendChild(bubble);
                this.chatContainer.appendChild(messageDiv);
                
                this.chatContainer.scrollTop = this.chatContainer.scrollHeight;
            }
            
            showTyping() {
                this.typingIndicator.style.display = 'flex';
            }
            
            hideTyping() {
                this.typingIndicator.style.display = 'none';
            }
            
            async processMessage(message) {
                this.showTyping();
                
                try {
                    const response = await fetch('/chat', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({ message: message })
                    });
                    
                    const result = await response.json();
                    
                    this.hideTyping();
                    
                    if (result.success) {
                        this.addMessage(result.response, 'assistant');
                        this.speakResponse(result.response);
                    } else {
                        this.addMessage('Sorry, I had trouble understanding that.', 'assistant');
                    }
                } catch (error) {
                    this.hideTyping();
                    this.addMessage('Sorry, I had a connection issue.', 'assistant');
                }
            }
            
            speakResponse(text) {
                if (!this.synthesis) return;
                
                // Stop any ongoing speech
                this.synthesis.cancel();
                
                const utterance = new SpeechSynthesisUtterance(text);
                
                // Siri-like voice settings
                utterance.rate = 0.9;
                utterance.pitch = 1.0;
                utterance.volume = 0.8;
                
                // Use a natural voice
                const voices = this.synthesis.getVoices();
                const preferredVoice = voices.find(voice => 
                    voice.name.includes('Google') || 
                    voice.name.includes('Microsoft') ||
                    (voice.lang.includes('en-US') && voice.name.includes('Female'))
                );
                if (preferredVoice) utterance.voice = preferredVoice;
                
                this.synthesis.speak(utterance);
            }
        }
        
        // Initialize when page loads
        document.addEventListener('DOMContentLoaded', () => {
            new SiriLikeInterface();
        });
    </script>
</body>
</html>
    '''

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat requests with natural Siri-like responses"""
    try:
        data = request.get_json()
        user_input = data.get('message', '').strip()
        
        if not user_input:
            return jsonify({
                "success": False,
                "error": "No message received"
            })
        
        # Process with Siri-like HAPPY
        response = siri_happy.process_natural_request(user_input)
        
        return jsonify({
            "success": True,
            "response": response,
            "timestamp": datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        })

if __name__ == '__main__':
    print("🎤 Starting HAPPY - Apple Siri-like AI Assistant...")
    print("🗣️ Natural conversation enabled!")
    print("🎯 Voice recognition optimized!")
    print("🧠 Human-like responses activated!")
    print("📱 Available at: http://localhost:5000")
    print("=" * 50)
    
    app.run(debug=True, host='0.0.0.0', port=5000)

