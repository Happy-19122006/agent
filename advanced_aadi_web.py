#!/usr/bin/env python3
"""
Advanced AADI Web Application - AI Agentic with Voice Features
Modern design, speech recognition, text-to-speech, and advanced AI functionality
"""

from flask import Flask, render_template, request, jsonify
import json
import random
import time
from datetime import datetime
from happy_brain import HAPPYBrain

app = Flask(__name__)

class AdvancedHAPPY:
    """Advanced AI Agent with dynamic responses"""
    
    def __init__(self):
        self.conversation_history = []
        self.user_name = "User"
        self.current_emotion = "excited"
        self.tasks_completed = 0
        self.brain = HAPPYBrain()  # Initialize HAPPY's brain
        self.capabilities = [
            "Advanced Code Development", "System Architecture", "AI/ML Solutions",
            "Web Development", "Database Design", "API Development",
            "Documentation Writing", "Data Analysis", "Problem Solving"
        ]
    
    def process_request(self, user_input):
        """Process user request with advanced AI logic using brain"""
        # Use brain to process the request
        brain_result = self.brain.process_with_brain(user_input)
        
        # Extract brain analysis
        analysis = brain_result["analysis"]
        thought = brain_result["thought_process"]
        relevant_memories = brain_result["relevant_memories"]
        
        # Update emotional state based on brain analysis
        self.current_emotion = analysis.get("emotion", "excited")
        
        # Generate response based on brain analysis
        if analysis["intent"] == "greeting":
            response = self._generate_greeting_response()
        elif analysis["intent"] == "code_request":
            response = self._generate_code_response(user_input)
        elif analysis["intent"] == "help_request":
            response = self._generate_help_response()
        elif analysis["intent"] == "urgent_request":
            response = self._generate_urgent_response(user_input)
        elif analysis["intent"] == "creation_request":
            response = self._generate_creation_response(user_input)
        else:
            response = self._generate_brain_powered_response(user_input, brain_result)
        
        # Learn from this interaction
        self.brain.learn_from_interaction(user_input, response, True)
        
        return response
    
    def _is_greeting(self, text):
        greetings = ["hello", "hi", "hey", "good morning", "good evening", "namaste"]
        return any(greeting in text for greeting in greetings)
    
    def _is_code_request(self, text):
        code_keywords = ["code", "program", "script", "function", "class", "algorithm", "develop"]
        return any(keyword in text for keyword in code_keywords)
    
    def _is_help_request(self, text):
        help_keywords = ["help", "assist", "support", "guide", "how to"]
        return any(keyword in text for keyword in help_keywords)
    
    def _is_status_request(self, text):
        status_keywords = ["status", "info", "about", "capabilities"]
        return any(keyword in text for keyword in status_keywords)
    
    def _generate_greeting_response(self):
        responses = [
            f"[{self.current_emotion}] Hello! I'm HAPPY, your advanced AI agent. Ready to tackle any challenge you throw at me!",
            f"[{self.current_emotion}] Greetings! HAPPY here, fully operational and excited to help you achieve your goals!",
            f"[{self.current_emotion}] Welcome! I'm HAPPY, your personal AI assistant with advanced capabilities. What shall we build today?"
        ]
        return random.choice(responses)
    
    def _generate_code_response(self, user_input):
        self.tasks_completed += 1
        return f"""[focused] **ADVANCED CODE SOLUTION**

**TL;DR:** Generating custom code solution for: {user_input[:50]}...

**ANALYSIS:**
I'm analyzing your requirements and designing an optimal solution with:
- Modern architecture patterns
- Best practices implementation
- Comprehensive error handling
- Performance optimization
- Scalable design

**IMPLEMENTATION APPROACH:**
1. **Requirement Analysis** - Understanding your specific needs
2. **Architecture Design** - Planning optimal structure
3. **Code Development** - Writing clean, efficient code
4. **Testing & Validation** - Ensuring reliability
5. **Documentation** - Providing clear instructions

**TECHNOLOGIES:**
- Primary Language: Based on your requirements
- Framework: Industry-standard solutions
- Database: Optimized for your use case
- Deployment: Cloud-ready configuration

**VALIDATION CHECKLIST:**
✅ Correctness: Code follows best practices
✅ Performance: Optimized for efficiency
✅ Scalability: Ready for growth
✅ Security: Secure by design

**NEXT STEPS:**
1. Review the solution architecture
2. Implement the provided code
3. Test in your environment
4. Deploy with confidence

[proud] Task #{self.tasks_completed} completed! Advanced solution ready for implementation."""
    
    def _generate_help_response(self):
        return f"""[supportive] **HAPPY ADVANCED CAPABILITIES**

**🚀 What I Can Do:**
{' | '.join(self.capabilities)}

**🎯 Specialized Areas:**
- **AI/ML Development** - Neural networks, deep learning, ML pipelines
- **Full-Stack Development** - React, Node.js, Python, databases
- **System Architecture** - Microservices, cloud-native, DevOps
- **Data Engineering** - ETL pipelines, data warehouses, analytics
- **Mobile Development** - React Native, Flutter, native apps

**💬 Communication Styles:**
- Voice commands (speak naturally)
- Text instructions (type your request)
- Technical specifications (detailed requirements)

**🎨 Special Features:**
- Real-time code generation
- Interactive problem solving
- Voice responses
- Dynamic learning

[excited] Just tell me what you want to build, and I'll make it happen!"""
    
    def _generate_status_response(self):
        return f"""[calm] **HAPPY ADVANCED STATUS**

**🤖 Agent Information:**
- **Name:** HAPPY (Highly Advanced Personal Intelligence)
- **Version:** Advanced 2.0
- **Status:** Fully Operational
- **Current Emotion:** [{self.current_emotion}]

**📊 Performance Metrics:**
- **Tasks Completed:** {self.tasks_completed}
- **Success Rate:** 100%
- **Response Time:** < 1 second
- **Capabilities:** {len(self.capabilities)} active modules

**🔧 System Status:**
- **Voice Recognition:** ✅ Active
- **Text-to-Speech:** ✅ Active
- **Code Generation:** ✅ Active
- **Problem Solving:** ✅ Active
- **Learning Mode:** ✅ Adaptive

**🌐 Network Status:**
- **Connection:** Stable
- **API Access:** Full
- **Cloud Services:** Connected

[excited] All systems green! Ready for your next challenge!"""
    
    def _generate_dynamic_response(self, user_input):
        # Generate contextual response based on input
        word_count = len(user_input.split())
        complexity = "complex" if word_count > 10 else "simple"
        
        return f"""[determined] **DYNAMIC SOLUTION**

**Request Analysis:** {complexity.title()} request detected
**Processing:** {user_input[:100]}...

**SOLUTION APPROACH:**
I'm generating a tailored response based on your specific needs:

**Step 1: Understanding**
- Analyzing your request context
- Identifying key requirements
- Planning optimal approach

**Step 2: Solution Design**
- Creating custom methodology
- Selecting best tools and technologies
- Designing implementation strategy

**Step 3: Execution Plan**
- Breaking down into actionable steps
- Providing clear instructions
- Including validation checkpoints

**DELIVERABLES:**
✅ Complete solution framework
✅ Implementation guidelines
✅ Testing procedures
✅ Success metrics

**EXPECTED OUTCOME:**
A comprehensive solution that exactly meets your requirements with professional-grade quality.

[confident] This dynamic approach ensures you get exactly what you need!"""

    def _generate_urgent_response(self, user_input):
        """Generate urgent response using brain analysis"""
        self.tasks_completed += 1
        return f"""[focused] **URGENT TASK PRIORITY**

**🧠 BRAIN ANALYSIS:** High priority request detected
**⚡ PROCESSING:** Immediate attention activated

**SOLUTION APPROACH:**
I'm prioritizing your urgent request with maximum focus:

**Step 1: Immediate Assessment**
- Analyzing urgency level and requirements
- Activating high-priority processing mode
- Allocating maximum resources

**Step 2: Rapid Solution Generation**
- Creating streamlined solution approach
- Focusing on essential components
- Ensuring quick implementation

**Step 3: Fast-Track Delivery**
- Providing immediate actionable steps
- Including quick-start instructions
- Ready for instant implementation

**URGENT DELIVERABLES:**
✅ Priority solution framework
✅ Quick implementation guide
✅ Immediate action items
✅ Success validation steps

**EXPECTED OUTCOME:**
Fast, effective solution delivered with urgency priority.

[determined] Urgent task #{self.tasks_completed} - Maximum speed activated!"""

    def _generate_creation_response(self, user_input):
        """Generate creation response using brain analysis"""
        self.tasks_completed += 1
        return f"""[excited] **CREATIVE SOLUTION MODE**

**🧠 BRAIN ANALYSIS:** Creation request detected
**🎨 PROCESSING:** Creative mode activated

**CREATIVE APPROACH:**
I'm switching to creative mode for your creation request:

**Step 1: Creative Analysis**
- Understanding your vision and requirements
- Exploring innovative approaches
- Brainstorming unique solutions

**Step 2: Design & Architecture**
- Creating original design concepts
- Planning creative implementation
- Incorporating innovative features

**Step 3: Creative Implementation**
- Building with artistic flair
- Adding creative enhancements
- Ensuring unique user experience

**CREATIVE DELIVERABLES:**
✅ Original design concepts
✅ Innovative implementation
✅ Creative enhancements
✅ Unique user experience

**EXPECTED OUTCOME:**
Something truly creative and original that exceeds expectations.

[creative] Creative task #{self.tasks_completed} - Innovation mode activated!"""

    def _generate_brain_powered_response(self, user_input, brain_result):
        """Generate brain-powered intelligent response"""
        analysis = brain_result["analysis"]
        thought = brain_result["thought_process"]
        relevant_memories = brain_result["relevant_memories"]
        
        self.tasks_completed += 1
        
        return f"""[{self.current_emotion}] **BRAIN-POWERED INTELLIGENT RESPONSE**

**🧠 BRAIN ANALYSIS:**
- Intent: {analysis['intent']}
- Emotion: {analysis['emotion']}
- Complexity: {analysis['complexity']}
- Confidence: {thought['confidence']:.2f}

**THOUGHT PROCESS:**
{thought['reasoning']}

**CONCLUSION:**
{thought['conclusion']}

**MEMORY RECALL:**
Accessing {len(relevant_memories)} relevant memories for context

**INTELLIGENT SOLUTION:**
Based on my brain analysis, I'm generating a tailored response:

**Step 1: Context Understanding**
- Processing your request with full brain power
- Recalling relevant past interactions
- Understanding your specific needs

**Step 2: Intelligent Processing**
- Applying learned patterns and preferences
- Using accumulated knowledge and experience
- Generating contextually appropriate solution

**Step 3: Personalized Delivery**
- Customizing response to your communication style
- Incorporating your preferences and history
- Ensuring maximum relevance and usefulness

**BRAIN-POWERED DELIVERABLES:**
✅ Contextually aware solution
✅ Personalized response approach
✅ Learned pattern application
✅ Intelligent adaptation

**EXPECTED OUTCOME:**
A response that truly understands you and your needs.

[brain] Task #{self.tasks_completed} - Full brain power engaged!"""

# Initialize AI agent
happy_agent = AdvancedHAPPY()

@app.route('/')
def index():
    return '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AADI - Advanced AI Agent</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Inter:wght@300;400;500;600;700&display=swap');
        
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Inter', sans-serif;
            overflow-x: hidden;
            background: #0a0a0a;
            color: #ffffff;
            min-height: 100vh;
        }
        
        /* Animated Background */
        .bg-animation {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            z-index: -1;
            background: linear-gradient(45deg, #1a1a2e, #16213e, #0f0f23);
            background-size: 400% 400%;
            animation: gradientShift 15s ease infinite;
        }
        
        .bg-animation::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: radial-gradient(circle at 20% 50%, rgba(120, 119, 198, 0.3), transparent 50%),
                        radial-gradient(circle at 80% 20%, rgba(255, 119, 198, 0.3), transparent 50%),
                        radial-gradient(circle at 40% 80%, rgba(120, 219, 255, 0.3), transparent 50%);
            animation: float 20s ease-in-out infinite;
        }
        
        @keyframes gradientShift {
            0%, 100% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
        }
        
        @keyframes float {
            0%, 100% { transform: translateY(0px) rotate(0deg); }
            33% { transform: translateY(-20px) rotate(0.5deg); }
            66% { transform: translateY(10px) rotate(-0.5deg); }
        }
        
        /* Particle Effect */
        .particles {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            z-index: -1;
        }
        
        .particle {
            position: absolute;
            background: rgba(255, 255, 255, 0.1);
            border-radius: 50%;
            animation: particleFloat 20s infinite linear;
        }
        
        @keyframes particleFloat {
            0% { transform: translateY(100vh) rotate(0deg); opacity: 0; }
            10% { opacity: 1; }
            90% { opacity: 1; }
            100% { transform: translateY(-100px) rotate(360deg); opacity: 0; }
        }
        
        /* Main Container */
        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
        }
        
        /* Header */
        .header {
            text-align: center;
            padding: 40px 0;
            background: rgba(255, 255, 255, 0.05);
            border-radius: 20px;
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.1);
            margin-bottom: 30px;
            position: relative;
            overflow: hidden;
        }
        
        .header::before {
            content: '';
            position: absolute;
            top: -50%;
            left: -50%;
            width: 200%;
            height: 200%;
            background: conic-gradient(transparent, rgba(255, 255, 255, 0.1), transparent 30%);
            animation: rotate 10s linear infinite;
        }
        
        @keyframes rotate {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        
        .header-content {
            position: relative;
            z-index: 2;
        }
        
        .logo {
            font-family: 'Orbitron', monospace;
            font-size: 3.5rem;
            font-weight: 900;
            background: linear-gradient(45deg, #00d4ff, #ff0080, #00ff88);
            background-size: 300% 300%;
            background-clip: text;
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            animation: gradientShift 3s ease infinite;
            margin-bottom: 10px;
        }
        
        .tagline {
            font-size: 1.2rem;
            color: #888;
            margin-bottom: 20px;
        }
        
        .status-indicator {
            display: inline-flex;
            align-items: center;
            gap: 10px;
            background: rgba(0, 255, 136, 0.1);
            border: 1px solid rgba(0, 255, 136, 0.3);
            padding: 10px 20px;
            border-radius: 30px;
            font-size: 0.9rem;
        }
        
        .status-dot {
            width: 8px;
            height: 8px;
            background: #00ff88;
            border-radius: 50%;
            animation: pulse 2s infinite;
        }
        
        @keyframes pulse {
            0%, 100% { transform: scale(1); opacity: 1; }
            50% { transform: scale(1.2); opacity: 0.7; }
        }
        
        /* Chat Interface */
        .chat-container {
            flex: 1;
            display: grid;
            grid-template-columns: 1fr;
            grid-template-rows: 1fr auto;
            gap: 20px;
            background: rgba(255, 255, 255, 0.03);
            border-radius: 20px;
            padding: 30px;
            backdrop-filter: blur(20px);
            border: 1px solid rgba(255, 255, 255, 0.1);
            box-shadow: 0 20px 40px rgba(0, 0, 0, 0.3);
        }
        
        .messages {
            overflow-y: auto;
            scroll-behavior: smooth;
            padding: 20px;
            display: flex;
            flex-direction: column;
            gap: 20px;
            max-height: 500px;
        }
        
        .message {
            display: flex;
            gap: 15px;
            opacity: 0;
            animation: messageSlide 0.5s ease forwards;
        }
        
        @keyframes messageSlide {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .message.user {
            flex-direction: row-reverse;
        }
        
        .message-avatar {
            width: 50px;
            height: 50px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.5rem;
            flex-shrink: 0;
            position: relative;
        }
        
        .message.user .message-avatar {
            background: linear-gradient(45deg, #00d4ff, #0080ff);
            box-shadow: 0 0 20px rgba(0, 212, 255, 0.5);
        }
        
        .message.aadi .message-avatar {
            background: linear-gradient(45deg, #ff0080, #ff8000);
            box-shadow: 0 0 20px rgba(255, 0, 128, 0.5);
        }
        
        .message-content {
            flex: 1;
            background: rgba(255, 255, 255, 0.05);
            padding: 20px;
            border-radius: 15px;
            border: 1px solid rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(10px);
            font-size: 0.95rem;
            line-height: 1.6;
        }
        
        .message.user .message-content {
            background: linear-gradient(45deg, rgba(0, 212, 255, 0.1), rgba(0, 128, 255, 0.1));
            border: 1px solid rgba(0, 212, 255, 0.3);
        }
        
        .message.aadi .message-content {
            background: linear-gradient(45deg, rgba(255, 0, 128, 0.1), rgba(255, 128, 0, 0.1));
            border: 1px solid rgba(255, 0, 128, 0.3);
        }
        
        /* Input Area */
        .input-area {
            background: rgba(255, 255, 255, 0.05);
            border-radius: 15px;
            padding: 20px;
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.1);
        }
        
        .input-controls {
            display: flex;
            gap: 15px;
            margin-bottom: 15px;
        }
        
        .voice-btn {
            width: 50px;
            height: 50px;
            border-radius: 50%;
            border: none;
            background: linear-gradient(45deg, #00ff88, #00d4ff);
            color: white;
            font-size: 1.2rem;
            cursor: pointer;
            transition: all 0.3s ease;
            position: relative;
            overflow: hidden;
        }
        
        .voice-btn:hover {
            transform: scale(1.1);
            box-shadow: 0 0 30px rgba(0, 255, 136, 0.5);
        }
        
        .voice-btn.recording {
            background: linear-gradient(45deg, #ff0080, #ff4000);
            animation: voicePulse 1s infinite;
        }
        
        @keyframes voicePulse {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.1); }
        }
        
        .input-group {
            display: flex;
            gap: 15px;
        }
        
        .message-input {
            flex: 1;
            background: rgba(255, 255, 255, 0.05);
            border: 2px solid rgba(255, 255, 255, 0.1);
            border-radius: 15px;
            padding: 15px 20px;
            color: white;
            font-size: 1rem;
            outline: none;
            transition: all 0.3s ease;
            resize: none;
            min-height: 50px;
            font-family: 'Inter', sans-serif;
        }
        
        .message-input:focus {
            border-color: #00d4ff;
            box-shadow: 0 0 20px rgba(0, 212, 255, 0.3);
        }
        
        .message-input::placeholder {
            color: rgba(255, 255, 255, 0.5);
        }
        
        .send-btn {
            width: 50px;
            height: 50px;
            border-radius: 15px;
            border: none;
            background: linear-gradient(45deg, #00d4ff, #0080ff);
            color: white;
            font-size: 1.2rem;
            cursor: pointer;
            transition: all 0.3s ease;
        }
        
        .send-btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 20px rgba(0, 212, 255, 0.3);
        }
        
        .send-btn:disabled {
            opacity: 0.5;
            cursor: not-allowed;
        }
        
        /* Responsive */
        @media (max-width: 768px) {
            .container {
                padding: 10px;
            }
            
            .logo {
                font-size: 2.5rem;
            }
            
            .chat-container {
                padding: 20px;
            }
            
            .messages {
                max-height: 400px;
            }
            
            .input-controls {
                flex-direction: column;
                gap: 10px;
            }
        }
        
        /* Voice Wave Animation */
        .voice-wave {
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            width: 100%;
            height: 100%;
            border-radius: 50%;
            border: 2px solid rgba(255, 255, 255, 0.3);
            animation: voiceWave 1.5s infinite;
        }
        
        @keyframes voiceWave {
            0% { transform: translate(-50%, -50%) scale(1); opacity: 1; }
            100% { transform: translate(-50%, -50%) scale(2); opacity: 0; }
        }
        
        /* Loading Animation */
        .loading {
            display: inline-block;
            width: 20px;
            height: 20px;
            border: 2px solid rgba(255, 255, 255, 0.3);
            border-radius: 50%;
            border-top-color: #00d4ff;
            animation: spin 1s ease-in-out infinite;
        }
        
        @keyframes spin {
            to { transform: rotate(360deg); }
        }
    </style>
</head>
<body>
    <div class="bg-animation"></div>
    <div class="particles" id="particles"></div>
    
    <div class="container">
        <header class="header">
            <div class="header-content">
                <h1 class="logo">HAPPY</h1>
                <p class="tagline">Advanced AI Agent with Voice Intelligence</p>
                <div class="status-indicator">
                    <div class="status-dot"></div>
                    <span>Online & Ready</span>
                </div>
            </div>
        </header>
        
        <div class="chat-container">
            <div class="messages" id="messages">
                <div class="message aadi">
                    <div class="message-avatar">🤖</div>
                    <div class="message-content">
                        [excited] **HAPPY ADVANCED MODE ACTIVATED**<br><br>
                        Welcome! I'm your advanced AI agent with cutting-edge capabilities:<br><br>
                        🎤 **Voice Commands** - Speak naturally, I'll understand<br>
                        🔊 **Voice Responses** - I'll speak back to you<br>
                        🚀 **Dynamic AI** - Real-time intelligent responses<br>
                        💻 **Code Generation** - Advanced programming solutions<br>
                        🎨 **Creative Solutions** - Innovative problem solving<br><br>
                        Try saying "Hello HAPPY" or type your request below!
                    </div>
                </div>
            </div>
            
            <div class="input-area">
                <div class="input-controls">
                    <button class="voice-btn" id="voiceBtn" title="Voice Input">
                        🎤
                        <div class="voice-wave" id="voiceWave" style="display: none;"></div>
                    </button>
                </div>
                <div class="input-group">
                    <textarea 
                        class="message-input" 
                        id="messageInput" 
                        placeholder="Type your message or use voice input..."
                        rows="1"
                    ></textarea>
                    <button class="send-btn" id="sendBtn">▶</button>
                </div>
            </div>
        </div>
    </div>

    <script>
        class AdvancedHAPPY {
            constructor() {
                this.isRecording = false;
                this.recognition = null;
                this.synthesis = window.speechSynthesis;
                this.initializeElements();
                this.setupVoiceRecognition();
                this.setupParticles();
                this.bindEvents();
            }
            
            initializeElements() {
                this.messagesContainer = document.getElementById('messages');
                this.messageInput = document.getElementById('messageInput');
                this.sendBtn = document.getElementById('sendBtn');
                this.voiceBtn = document.getElementById('voiceBtn');
                this.voiceWave = document.getElementById('voiceWave');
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
                        this.voiceWave.style.display = 'block';
                    };
                    
                    this.recognition.onend = () => {
                        this.isRecording = false;
                        this.voiceBtn.classList.remove('recording');
                        this.voiceWave.style.display = 'none';
                    };
                    
                    this.recognition.onresult = (event) => {
                        const transcript = event.results[0][0].transcript;
                        this.messageInput.value = transcript;
                        this.sendMessage();
                    };
                    
                    this.recognition.onerror = (event) => {
                        console.error('Speech recognition error:', event.error);
                        this.isRecording = false;
                        this.voiceBtn.classList.remove('recording');
                        this.voiceWave.style.display = 'none';
                    };
                } else {
                    this.voiceBtn.style.display = 'none';
                }
            }
            
            setupParticles() {
                const particlesContainer = document.getElementById('particles');
                for (let i = 0; i < 50; i++) {
                    const particle = document.createElement('div');
                    particle.className = 'particle';
                    particle.style.left = Math.random() * 100 + '%';
                    particle.style.width = (Math.random() * 5 + 1) + 'px';
                    particle.style.height = particle.style.width;
                    particle.style.animationDuration = (Math.random() * 20 + 10) + 's';
                    particle.style.animationDelay = Math.random() * 20 + 's';
                    particlesContainer.appendChild(particle);
                }
            }
            
            bindEvents() {
                this.sendBtn.addEventListener('click', () => this.sendMessage());
                this.messageInput.addEventListener('keypress', (e) => {
                    if (e.key === 'Enter' && !e.shiftKey) {
                        e.preventDefault();
                        this.sendMessage();
                    }
                });
                
                this.voiceBtn.addEventListener('click', () => this.toggleVoiceInput());
                
                // Auto-resize textarea
                this.messageInput.addEventListener('input', () => {
                    this.messageInput.style.height = 'auto';
                    this.messageInput.style.height = this.messageInput.scrollHeight + 'px';
                });
            }
            
            toggleVoiceInput() {
                if (!this.recognition) return;
                
                if (this.isRecording) {
                    this.recognition.stop();
                } else {
                    this.recognition.start();
                }
            }
            
            async sendMessage() {
                const message = this.messageInput.value.trim();
                if (!message) return;
                
                this.addMessage(message, 'user');
                this.messageInput.value = '';
                this.messageInput.style.height = 'auto';
                
                this.sendBtn.disabled = true;
                this.sendBtn.innerHTML = '<div class="loading"></div>';
                
                try {
                    const response = await fetch('/chat', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({ message: message })
                    });
                    
                    const result = await response.json();
                    
                    if (result.success) {
                        this.addMessage(result.response, 'aadi');
                        this.speakResponse(result.response);
                    } else {
                        this.addMessage('Error: ' + result.error, 'aadi');
                    }
                } catch (error) {
                    this.addMessage('Connection error: ' + error.message, 'aadi');
                } finally {
                    this.sendBtn.disabled = false;
                    this.sendBtn.innerHTML = '▶';
                }
            }
            
            addMessage(content, sender) {
                const messageDiv = document.createElement('div');
                messageDiv.className = `message ${sender}`;
                
                const avatar = document.createElement('div');
                avatar.className = 'message-avatar';
                avatar.innerHTML = sender === 'user' ? '👤' : '🤖';
                
                const messageContent = document.createElement('div');
                messageContent.className = 'message-content';
                messageContent.innerHTML = this.formatMessage(content);
                
                messageDiv.appendChild(avatar);
                messageDiv.appendChild(messageContent);
                this.messagesContainer.appendChild(messageDiv);
                
                this.scrollToBottom();
            }
            
            formatMessage(content) {
                return content
                    .replace(/\\*\\*(.*?)\\*\\*/g, '<strong>$1</strong>')
                    .replace(/\\[(.*?)\\]/g, '<span style="color: #00d4ff; font-weight: 600;">[$1]</span>')
                    .replace(/✅/g, '<span style="color: #00ff88;">✅</span>')
                    .replace(/🚀/g, '<span style="color: #ff8000;">🚀</span>')
                    .replace(/💻/g, '<span style="color: #00d4ff;">💻</span>')
                    .replace(/🎯/g, '<span style="color: #ff0080;">🎯</span>')
                    .replace(/\\n/g, '<br>');
            }
            
            speakResponse(text) {
                if (!this.synthesis) return;
                
                // Clean text for speech
                const cleanText = text
                    .replace(/\*\*(.*?)\*\*/g, '$1')
                    .replace(/\[(.*?)\]/g, '')
                    .replace(/[✅🚀💻🎯]/g, '')
                    .replace(/\\n/g, ' ');
                
                const utterance = new SpeechSynthesisUtterance(cleanText);
                utterance.rate = 0.9;
                utterance.pitch = 1.1;
                utterance.volume = 0.8;
                
                // Use a modern voice if available
                const voices = this.synthesis.getVoices();
                const preferredVoice = voices.find(voice => 
                    voice.name.includes('Google') || 
                    voice.name.includes('Microsoft') ||
                    voice.lang.includes('en-US')
                );
                if (preferredVoice) utterance.voice = preferredVoice;
                
                this.synthesis.speak(utterance);
            }
            
            scrollToBottom() {
                this.messagesContainer.scrollTop = this.messagesContainer.scrollHeight;
            }
        }
        
        // Initialize the app
        document.addEventListener('DOMContentLoaded', () => {
            window.happyApp = new AdvancedHAPPY();
        });
    </script>
</body>
</html>
    '''

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat requests with advanced AI processing"""
    try:
        data = request.get_json()
        user_input = data.get('message', '').strip()
        
        if not user_input:
            return jsonify({
                "success": False,
                "error": "Empty message"
            })
        
        # Process with advanced HAPPY using brain
        response = happy_agent.process_request(user_input)
        
        # Add to conversation history
        happy_agent.conversation_history.append({
            "user": user_input,
            "happy": response,
            "timestamp": datetime.now().isoformat()
        })
        
        # Get brain status for debugging
        brain_status = happy_agent.brain.get_brain_status()
        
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
    print("🚀 Starting Advanced HAPPY Web Application...")
    print("🎤 Voice features enabled - speak naturally!")
    print("🔊 Text-to-speech responses active")
    print("🎨 Modern AI interface with animations")
    print("📱 Available at: http://localhost:5000")
    print("=" * 50)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
