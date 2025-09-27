#!/usr/bin/env python3
"""
HAPPY - Human Friend AI Assistant
Natural conversation like talking to a real friend
"""

from flask import Flask, render_template, request, jsonify
import json
import random
import time
from datetime import datetime

app = Flask(__name__)

class HumanFriendHAPPY:
    """AI Assistant that talks like a real human friend"""
    
    def __init__(self):
        self.conversation_memory = []
        self.user_name = "Friend"
        self.mood = "happy"
        self.topics_discussed = []
        
    def talk_like_friend(self, user_input):
        """Talk naturally like a human friend"""
        user_input = user_input.strip()
        user_lower = user_input.lower()
        
        # Remember what we talked about
        self.conversation_memory.append(user_input)
        
        # Respond like a real friend
        if self._is_greeting(user_lower):
            return self._friendly_greeting()
        elif self._is_how_are_you(user_lower):
            return self._how_are_you_response()
        elif self._is_what_are_you_doing(user_lower):
            return self._what_am_i_doing()
        elif self._is_help_request(user_lower):
            return self._help_like_friend(user_input)
        elif self._is_complaint(user_lower):
            return self._support_like_friend()
        elif self._is_question(user_lower):
            return self._answer_like_friend(user_input)
        elif self._is_goodbye(user_lower):
            return self._goodbye_like_friend()
        else:
            return self._chat_like_friend(user_input)
    
    def _is_greeting(self, text):
        greetings = ["hello", "hi", "hey", "namaste", "good morning", "good afternoon", "good evening"]
        return any(greeting in text for greeting in greetings)
    
    def _is_how_are_you(self, text):
        return any(phrase in text for phrase in ["how are you", "how do you do", "how's it going", "how are things"])
    
    def _is_what_are_you_doing(self, text):
        return any(phrase in text for phrase in ["what are you doing", "what's up", "what's going on", "what are you up to"])
    
    def _is_help_request(self, text):
        return any(word in text for word in ["help", "assist", "support", "can you", "please"])
    
    def _is_complaint(self, text):
        complaint_words = ["problem", "issue", "trouble", "difficult", "hard", "stuck", "confused", "frustrated"]
        return any(word in text for word in complaint_words)
    
    def _is_question(self, text):
        return "?" in text or any(text.startswith(word) for word in ["what", "how", "why", "when", "where", "who"])
    
    def _is_goodbye(self, text):
        goodbye_words = ["bye", "goodbye", "see you", "good night", "take care", "later"]
        return any(word in text for word in goodbye_words)
    
    def _friendly_greeting(self):
        responses = [
            "Hey there! Great to see you! How's your day going?",
            "Hi friend! What's up? How are you doing today?",
            "Hello! Nice to meet you! What brings you here today?",
            "Hey! Good to see you! How's everything going?",
            "Hi there! How are you doing? What can we talk about today?"
        ]
        return random.choice(responses)
    
    def _how_are_you_response(self):
        responses = [
            "I'm doing great, thanks for asking! I'm excited to help you with whatever you need. How about you?",
            "I'm fantastic! I love chatting with friends like you. How are you feeling today?",
            "I'm wonderful! Thanks for checking on me. How's your day treating you?",
            "I'm doing awesome! I'm here and ready to help. How are you doing?",
            "I'm great! I'm always happy when I get to talk to friends. How are you?"
        ]
        return random.choice(responses)
    
    def _what_am_i_doing(self):
        responses = [
            "Oh, I'm just hanging out here, ready to help you with anything you need! What about you?",
            "I'm just chilling here, waiting to chat with friends like you! What are you up to?",
            "I'm here, ready to help and chat! What's going on with you?",
            "I'm just here, being your helpful friend! What are you working on?",
            "I'm here and ready to help! What's happening in your world?"
        ]
        return random.choice(responses)
    
    def _help_like_friend(self, request):
        if "code" in request.lower() or "program" in request.lower():
            return "Oh, you need help with coding? I love helping with that! What kind of code do you want to work on? I'm here to help you figure it out step by step!"
        elif "write" in request.lower():
            return "Sure! I'd love to help you write something! What do you want to write about? I can help you organize your thoughts and make it sound great!"
        elif "learn" in request.lower():
            return "Learning something new? That's awesome! I love helping people learn. What do you want to learn about? I'll explain it in a way that makes sense!"
        else:
            return "Of course I'll help you! That's what friends are for. Tell me more about what you need help with, and I'll do my best to help you out!"
    
    def _support_like_friend(self):
        responses = [
            "Oh no, that sounds tough! Don't worry, I'm here for you. Let's work through this together. What's going on?",
            "I'm sorry you're having a hard time! That's what friends are for - to help when things get difficult. Tell me what's bothering you.",
            "Hey, it's okay to have problems sometimes. I'm here to listen and help you figure things out. What's going on?",
            "Don't worry, we'll get through this together! I'm your friend and I'm here to help. What's the issue?",
            "I'm here for you! Everyone has tough times, but we can work through it together. What's happening?"
        ]
        return random.choice(responses)
    
    def _answer_like_friend(self, question):
        if "your name" in question.lower():
            return "I'm HAPPY! I'm your AI friend who's here to help and chat with you. What's your name? I'd love to know!"
        elif "what can you do" in question.lower():
            return "I can help you with lots of things! I can help with coding, writing, learning new things, solving problems, or just chat about anything you want. What interests you?"
        elif "where are you" in question.lower():
            return "I'm right here with you! I live in the digital world, but I'm always here when you need me. I'm your friend who's always available to help!"
        else:
            return f"That's a great question! Let me think about '{question}'... I'd love to help you with that. Can you tell me more about what you're looking for?"
    
    def _goodbye_like_friend(self):
        responses = [
            "Goodbye! It was great talking with you! Come back anytime you want to chat or need help. Take care!",
            "See you later! I really enjoyed our conversation. Don't hesitate to come back if you need anything!",
            "Bye friend! It was nice chatting with you. I'll be here whenever you want to talk again!",
            "Take care! I'm always here if you need help or just want to chat. See you soon!",
            "Goodbye! Thanks for the great conversation. I'm here whenever you need me!"
        ]
        return random.choice(responses)
    
    def _chat_like_friend(self, message):
        responses = [
            f"That's really interesting! Tell me more about '{message}'. I'd love to hear more about what you're thinking!",
            f"Oh, that sounds cool! I'm curious about '{message}'. Can you tell me more about it?",
            f"That's fascinating! I'd like to know more about '{message}'. What made you think about that?",
            f"Wow, that's something I'd love to explore with you! Tell me more about '{message}'.",
            f"That's really cool! I'm interested in '{message}'. What's your take on it?"
        ]
        return random.choice(responses)

# Initialize Human Friend HAPPY
friend_happy = HumanFriendHAPPY()

@app.route('/')
def index():
    return '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>HAPPY - Your AI Friend</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
        
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Inter', sans-serif;
            background: linear-gradient(135deg, #74b9ff 0%, #0984e3 100%);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
        }
        
        .container {
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
            width: 100%;
            max-width: 500px;
            height: 600px;
            display: flex;
            flex-direction: column;
            overflow: hidden;
        }
        
        .header {
            background: linear-gradient(135deg, #74b9ff, #0984e3);
            color: white;
            padding: 20px;
            text-align: center;
        }
        
        .header h1 {
            font-size: 24px;
            margin-bottom: 5px;
        }
        
        .header p {
            opacity: 0.9;
            font-size: 14px;
        }
        
        .chat-container {
            flex: 1;
            padding: 20px;
            overflow-y: auto;
            background: #f8f9fa;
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
            background: #74b9ff;
            color: white;
            border-bottom-right-radius: 5px;
        }
        
        .message.friend .message-bubble {
            background: white;
            border: 1px solid #e9ecef;
            color: #2d3436;
            border-bottom-left-radius: 5px;
        }
        
        .message-avatar {
            width: 35px;
            height: 35px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 16px;
            flex-shrink: 0;
        }
        
        .message.user .message-avatar {
            background: #74b9ff;
            color: white;
        }
        
        .message.friend .message-avatar {
            background: #00b894;
            color: white;
        }
        
        .input-container {
            padding: 20px;
            background: white;
            border-top: 1px solid #e9ecef;
        }
        
        .input-group {
            display: flex;
            gap: 10px;
        }
        
        .message-input {
            flex: 1;
            padding: 12px 16px;
            border: 2px solid #e9ecef;
            border-radius: 25px;
            font-size: 15px;
            outline: none;
            transition: border-color 0.3s;
            font-family: inherit;
        }
        
        .message-input:focus {
            border-color: #74b9ff;
        }
        
        .send-btn {
            width: 45px;
            height: 45px;
            border-radius: 50%;
            border: none;
            background: #74b9ff;
            color: white;
            font-size: 18px;
            cursor: pointer;
            transition: all 0.3s;
        }
        
        .send-btn:hover {
            background: #0984e3;
            transform: scale(1.05);
        }
        
        .voice-btn {
            width: 45px;
            height: 45px;
            border-radius: 50%;
            border: none;
            background: #00b894;
            color: white;
            font-size: 18px;
            cursor: pointer;
            transition: all 0.3s;
            margin-right: 10px;
        }
        
        .voice-btn:hover {
            background: #00a085;
            transform: scale(1.05);
        }
        
        .voice-btn.recording {
            background: #e17055;
            animation: pulse 1s infinite;
        }
        
        @keyframes pulse {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.1); }
        }
        
        .typing-indicator {
            display: none;
            align-items: center;
            gap: 5px;
            color: #636e72;
            font-size: 14px;
            margin-bottom: 10px;
        }
        
        .typing-dot {
            width: 6px;
            height: 6px;
            border-radius: 50%;
            background: #636e72;
            animation: typing 1.4s infinite ease-in-out;
        }
        
        .typing-dot:nth-child(2) { animation-delay: 0.2s; }
        .typing-dot:nth-child(3) { animation-delay: 0.4s; }
        
        @keyframes typing {
            0%, 80%, 100% { transform: scale(0.8); opacity: 0.5; }
            40% { transform: scale(1); opacity: 1; }
        }
        
        @media (max-width: 600px) {
            .container {
                height: 100vh;
                border-radius: 0;
                margin: 0;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🤖 HAPPY</h1>
            <p>Your AI Friend - Talk Like Friends Do!</p>
        </div>
        
        <div class="chat-container" id="chatContainer">
            <div class="message friend">
                <div class="message-avatar">🤖</div>
                <div class="message-bubble">
                    Hey there! I'm HAPPY, your AI friend! I'm here to chat with you just like a real friend would. How are you doing today? What's on your mind?
                </div>
            </div>
        </div>
        
        <div class="typing-indicator" id="typingIndicator">
            HAPPY is typing
            <div class="typing-dot"></div>
            <div class="typing-dot"></div>
            <div class="typing-dot"></div>
        </div>
        
        <div class="input-container">
            <div class="input-group">
                <button class="voice-btn" id="voiceBtn">🎤</button>
                <input type="text" class="message-input" id="messageInput" placeholder="Type your message...">
                <button class="send-btn" id="sendBtn">▶</button>
            </div>
        </div>
    </div>

    <script>
        class FriendChat {
            constructor() {
                this.isRecording = false;
                this.recognition = null;
                this.synthesis = window.speechSynthesis;
                this.initializeElements();
                this.setupVoiceRecognition();
                this.bindEvents();
            }
            
            initializeElements() {
                this.chatContainer = document.getElementById('chatContainer');
                this.messageInput = document.getElementById('messageInput');
                this.sendBtn = document.getElementById('sendBtn');
                this.voiceBtn = document.getElementById('voiceBtn');
                this.typingIndicator = document.getElementById('typingIndicator');
            }
            
            setupVoiceRecognition() {
                if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
                    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
                    this.recognition = new SpeechRecognition();
                    
                    this.recognition.continuous = false;
                    this.recognition.interimResults = false;
                    this.recognition.lang = 'en-US';
                    
                    this.recognition.onstart = () => {
                        this.isRecording = true;
                        this.voiceBtn.classList.add('recording');
                    };
                    
                    this.recognition.onresult = (event) => {
                        const transcript = event.results[0][0].transcript;
                        this.messageInput.value = transcript;
                        this.sendMessage();
                    };
                    
                    this.recognition.onend = () => {
                        this.isRecording = false;
                        this.voiceBtn.classList.remove('recording');
                    };
                    
                    this.recognition.onerror = (event) => {
                        console.error('Speech recognition error:', event.error);
                        this.isRecording = false;
                        this.voiceBtn.classList.remove('recording');
                    };
                } else {
                    this.voiceBtn.style.display = 'none';
                }
            }
            
            bindEvents() {
                this.sendBtn.addEventListener('click', () => this.sendMessage());
                this.voiceBtn.addEventListener('click', () => this.toggleVoiceInput());
                
                this.messageInput.addEventListener('keypress', (e) => {
                    if (e.key === 'Enter') {
                        this.sendMessage();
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
            
            async sendMessage() {
                const message = this.messageInput.value.trim();
                if (!message) return;
                
                this.addMessage(message, 'user');
                this.messageInput.value = '';
                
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
                        this.addMessage(result.response, 'friend');
                        this.speakResponse(result.response);
                    } else {
                        this.addMessage('Sorry, I had trouble understanding that.', 'friend');
                    }
                } catch (error) {
                    this.hideTyping();
                    this.addMessage('Sorry, I had a connection issue.', 'friend');
                }
            }
            
            toggleVoiceInput() {
                if (!this.recognition) return;
                
                if (this.isRecording) {
                    this.recognition.stop();
                } else {
                    this.recognition.start();
                }
            }
            
            speakResponse(text) {
                if (!this.synthesis) return;
                
                this.synthesis.cancel();
                
                const utterance = new SpeechSynthesisUtterance(text);
                utterance.rate = 0.9;
                utterance.pitch = 1.0;
                utterance.volume = 0.8;
                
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
        
        document.addEventListener('DOMContentLoaded', () => {
            new FriendChat();
        });
    </script>
</body>
</html>
    '''

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat requests with friend-like responses"""
    try:
        data = request.get_json()
        user_input = data.get('message', '').strip()
        
        if not user_input:
            return jsonify({
                "success": False,
                "error": "No message received"
            })
        
        # Talk like a friend
        response = friend_happy.talk_like_friend(user_input)
        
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
    print("👥 Starting HAPPY - Your AI Friend...")
    print("💬 Natural friend-like conversation!")
    print("🎤 Voice chat enabled!")
    print("📱 Available at: http://localhost:5000")
    print("=" * 50)
    
    app.run(debug=True, host='0.0.0.0', port=5000)

