#!/usr/bin/env python3
"""
AADI Web Application - Mobile-friendly web interface for AADI agent
Flask-based web application with responsive design
"""

from flask import Flask, render_template, request, jsonify, session
import json
import uuid
from datetime import datetime
import threading
import queue
import time

# Import AADI components
from main_interface import AADIMainInterface
from response_formatter import ResponseFormatter, FormatStyle

app = Flask(__name__)
app.secret_key = 'aadi_secret_key_2024'

# Global AADI instance
aadi_instance = None
response_queue = queue.Queue()

class WebAADI:
    """Web wrapper for AADI agent"""
    
    def __init__(self):
        self.aadi = None
        self.session_id = None
        self.conversation_history = []
        
    def initialize(self, master_name="Master"):
        """Initialize AADI for web session"""
        self.session_id = str(uuid.uuid4())
        self.aadi = AADIMainInterface(master_name, f"web_config_{self.session_id}.json")
        self.aadi.formatter = ResponseFormatter(FormatStyle.HTML)
        return True
    
    def process_request(self, user_input):
        """Process user request and return response"""
        try:
            # Process with AADI
            response = self.aadi.process_user_input(user_input)
            
            # Store in conversation history
            self.conversation_history.append({
                "timestamp": datetime.now().isoformat(),
                "user_input": user_input,
                "response": response,
                "session_id": self.session_id
            })
            
            return {
                "success": True,
                "response": response,
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "timestamp": datetime.now().isoformat()
            }
    
    def get_status(self):
        """Get current status"""
        if self.aadi:
            return {
                "master_name": self.aadi.master_name,
                "conversation_count": self.aadi.conversation_count,
                "tasks_completed": self.aadi.tasks_completed,
                "session_duration": str(datetime.now() - self.aadi.session_start),
                "current_emotion": self.aadi.personality.current_emotion.value
            }
        return None

# Initialize global AADI instance
web_aadi = WebAADI()

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/api/initialize', methods=['POST'])
def initialize_aadi():
    """Initialize AADI with master name"""
    try:
        data = request.get_json()
        master_name = data.get('master_name', 'Master')
        
        success = web_aadi.initialize(master_name)
        
        if success:
            return jsonify({
                "success": True,
                "message": f"AADI initialized for {master_name}",
                "session_id": web_aadi.session_id
            })
        else:
            return jsonify({
                "success": False,
                "error": "Failed to initialize AADI"
            })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        })

@app.route('/api/chat', methods=['POST'])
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
        
        # Process with AADI
        result = web_aadi.process_request(user_input)
        
        return jsonify(result)
        
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        })

@app.route('/api/status', methods=['GET'])
def get_status():
    """Get AADI status"""
    try:
        status = web_aadi.get_status()
        return jsonify({
            "success": True,
            "status": status
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        })

@app.route('/api/history', methods=['GET'])
def get_history():
    """Get conversation history"""
    try:
        return jsonify({
            "success": True,
            "history": web_aadi.conversation_history[-10:]  # Last 10 messages
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        })

@app.route('/api/clear', methods=['POST'])
def clear_history():
    """Clear conversation history"""
    try:
        web_aadi.conversation_history = []
        return jsonify({
            "success": True,
            "message": "History cleared"
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        })

if __name__ == '__main__':
    # Create templates directory if it doesn't exist
    import os
    if not os.path.exists('templates'):
        os.makedirs('templates')
    if not os.path.exists('static'):
        os.makedirs('static')
    
    print("🚀 Starting AADI Web Application...")
    print("📱 Mobile-friendly interface available at: http://localhost:5000")
    print("🔧 API endpoints available at: http://localhost:5000/api/")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
