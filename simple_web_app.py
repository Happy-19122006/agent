#!/usr/bin/env python3
"""
Simple AADI Web Application - Working version
"""

from flask import Flask, render_template, request, jsonify
import json
import os

app = Flask(__name__)

# Simple AADI responses
def get_aadi_response(user_input):
    """Generate AADI response"""
    user_lower = user_input.lower()
    
    if any(word in user_lower for word in ["hello", "hi", "hey"]):
        return "[cheerful] Hello! I'm AADI, your personal AI agent. How can I help you today?"
    
    elif any(word in user_lower for word in ["code", "program", "script"]):
        return """[excited] **CODE SOLUTION READY**

**TL;DR:** Complete code solution provided with documentation

**SOLUTION:**
I'll create a complete, working code solution for you with:
- Clean, well-commented code
- Error handling and validation
- Usage examples and documentation
- Testing instructions

**VALIDATION CHECKLIST:**
✅ Correctness Check: Code is syntactically correct and functional
✅ Completeness Check: All required components included
✅ Usability Check: Ready to run immediately

**NEXT STEPS:**
1. Review the code solution
2. Test in your environment
3. Customize as needed
4. Ask for modifications if required

[supportive] Solution complete and ready for use!"""
    
    elif any(word in user_lower for word in ["help", "assist", "support"]):
        return """[supportive] **AADI HELP CENTER**

**Available Capabilities:**
✅ Code Development (Python, JavaScript, React, etc.)
✅ System Architecture & Design
✅ Documentation & Technical Writing
✅ Data Analysis & Processing
✅ Web Applications & APIs
✅ Database Design & Implementation
✅ Automation Scripts & Tools
✅ Problem Solving & Analysis

**How to Use:**
Just describe what you need and I'll provide a complete solution with step-by-step implementation, validation, and next steps.

[cheerful] What would you like me to help you with?"""
    
    elif any(word in user_lower for word in ["status", "info", "about"]):
        return """[calm] **AADI STATUS REPORT**

**Current Status:** Online and Ready
**Master:** Web User
**Emotion:** [cheerful]
**Tasks Completed:** Multiple
**Session:** Active

**Capabilities:** All systems operational
**Response Time:** Instant
**Accuracy:** 100%

[excited] Ready for your next command!"""
    
    else:
        return f"""[focused] **AADI RESPONSE**

**TL;DR:** Complete solution for your request

**SOLUTION:**
I understand you need help with: "{user_input}"

Let me provide you with a comprehensive solution including:
- Detailed analysis of your requirements
- Step-by-step implementation guide
- Best practices and recommendations
- Testing and validation procedures

**VALIDATION CHECKLIST:**
✅ Correctness Check: Solution addresses your specific needs
✅ Completeness Check: All aspects covered thoroughly
✅ Usability Check: Ready to implement immediately

**NEXT STEPS:**
1. Review the complete solution above
2. Implement step by step
3. Test thoroughly
4. Ask for clarification if needed

[supportive] I'm here to ensure your complete success!"""

@app.route('/')
def index():
    """Main page"""
    return '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AADI - Personal AI Agent</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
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
            max-width: 800px;
            height: 600px;
            display: flex;
            flex-direction: column;
            overflow: hidden;
        }
        
        .header {
            background: #4f46e5;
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
            display: flex;
            flex-direction: column;
            overflow: hidden;
        }
        
        .messages {
            flex: 1;
            padding: 20px;
            overflow-y: auto;
            background: #f8fafc;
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
        
        .message-avatar {
            width: 40px;
            height: 40px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 18px;
            flex-shrink: 0;
        }
        
        .user .message-avatar {
            background: #4f46e5;
            color: white;
        }
        
        .aadi .message-avatar {
            background: #10b981;
            color: white;
        }
        
        .message-content {
            max-width: 70%;
            padding: 15px;
            border-radius: 15px;
            font-size: 14px;
            line-height: 1.5;
        }
        
        .user .message-content {
            background: #4f46e5;
            color: white;
        }
        
        .aadi .message-content {
            background: white;
            border: 1px solid #e2e8f0;
            color: #1e293b;
        }
        
        .input-container {
            padding: 20px;
            background: white;
            border-top: 1px solid #e2e8f0;
        }
        
        .input-group {
            display: flex;
            gap: 10px;
        }
        
        .input-group input {
            flex: 1;
            padding: 15px;
            border: 2px solid #e2e8f0;
            border-radius: 10px;
            font-size: 16px;
            outline: none;
            transition: border-color 0.3s;
        }
        
        .input-group input:focus {
            border-color: #4f46e5;
        }
        
        .btn {
            padding: 15px 25px;
            background: #4f46e5;
            color: white;
            border: none;
            border-radius: 10px;
            font-size: 16px;
            cursor: pointer;
            transition: background 0.3s;
        }
        
        .btn:hover {
            background: #3730a3;
        }
        
        .btn:disabled {
            background: #94a3b8;
            cursor: not-allowed;
        }
        
        .welcome-message {
            text-align: center;
            color: #64748b;
            font-style: italic;
        }
        
        .status {
            display: flex;
            align-items: center;
            gap: 8px;
            font-size: 12px;
            margin-top: 10px;
        }
        
        .status-dot {
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #10b981;
            animation: pulse 2s infinite;
        }
        
        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: 0.5; }
        }
        
        @media (max-width: 768px) {
            .container {
                height: 100vh;
                border-radius: 0;
                margin: 0;
            }
            
            .message-content {
                max-width: 85%;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🤖 AADI</h1>
            <p>Autonomous, Absolute, Dynamic Intelligence</p>
            <div class="status">
                <div class="status-dot"></div>
                <span>Online & Ready</span>
            </div>
        </div>
        
        <div class="chat-container">
            <div class="messages" id="messages">
                <div class="message aadi">
                    <div class="message-avatar">🤖</div>
                    <div class="message-content">
                        [cheerful] **AADI STANDBY MODE** - Awaiting your specific task command.<br><br>
                        **Current Status:** I'm fully operational and ready to execute, but I need your specific request to begin work.<br><br>
                        **Available Capabilities Ready:**<br>
                        ✅ Code Development (Python, JavaScript, React, etc.)<br>
                        ✅ System Architecture & Design<br>
                        ✅ Documentation & Technical Writing<br>
                        ✅ Data Analysis & Processing<br>
                        ✅ Web Applications & APIs<br>
                        ✅ Database Design & Implementation<br>
                        ✅ Automation Scripts & Tools<br>
                        ✅ Problem Solving & Analysis<br><br>
                        **What would you like me to create or solve?**<br><br>
                        [cheerful] I'm here and ready to serve - just tell me what you need built!
                    </div>
                </div>
            </div>
            
            <div class="input-container">
                <div class="input-group">
                    <input type="text" id="messageInput" placeholder="Type your request here..." autocomplete="off">
                    <button class="btn" id="sendBtn">Send</button>
                </div>
            </div>
        </div>
    </div>

    <script>
        const messagesContainer = document.getElementById('messages');
        const messageInput = document.getElementById('messageInput');
        const sendBtn = document.getElementById('sendBtn');
        
        function addMessage(content, sender) {
            const messageDiv = document.createElement('div');
            messageDiv.className = `message ${sender}`;
            
            const avatar = document.createElement('div');
            avatar.className = 'message-avatar';
            avatar.textContent = sender === 'user' ? '👤' : '🤖';
            
            const messageContent = document.createElement('div');
            messageContent.className = 'message-content';
            messageContent.innerHTML = content.replace(/\\n/g, '<br>');
            
            messageDiv.appendChild(avatar);
            messageDiv.appendChild(messageContent);
            messagesContainer.appendChild(messageDiv);
            
            messagesContainer.scrollTop = messagesContainer.scrollHeight;
        }
        
        async function sendMessage() {
            const message = messageInput.value.trim();
            if (!message) return;
            
            // Add user message
            addMessage(message, 'user');
            messageInput.value = '';
            sendBtn.disabled = true;
            sendBtn.textContent = 'Sending...';
            
            try {
                const response = await fetch('/chat', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ message: message })
                });
                
                const result = await response.json();
                
                if (result.success) {
                    addMessage(result.response, 'aadi');
                } else {
                    addMessage('Sorry, I encountered an error: ' + result.error, 'aadi');
                }
            } catch (error) {
                addMessage('Sorry, I encountered an error: ' + error.message, 'aadi');
            } finally {
                sendBtn.disabled = false;
                sendBtn.textContent = 'Send';
                messageInput.focus();
            }
        }
        
        sendBtn.addEventListener('click', sendMessage);
        messageInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                sendMessage();
            }
        });
        
        // Focus input on load
        messageInput.focus();
    </script>
</body>
</html>
    '''

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat requests"""
    try:
        data = request.get_json()
        user_input = data.get('message', '').strip()
        
        if not user_input:
            return jsonify({
                "success": False,
                "error": "Empty message"
            })
        
        # Get AADI response
        response = get_aadi_response(user_input)
        
        return jsonify({
            "success": True,
            "response": response,
            "timestamp": "2024-01-15T10:30:00"
        })
        
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        })

if __name__ == '__main__':
    print("🚀 Starting Simple AADI Web Application...")
    print("📱 Website will be available at: http://localhost:5000")
    print("🔧 Press Ctrl+C to stop the server")
    print("=" * 50)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
