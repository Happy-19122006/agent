#!/usr/bin/env python3
"""
AADI Web Application Launcher
Simple script to start the AADI web interface
"""

import sys
import os
import subprocess
from pathlib import Path

def check_requirements():
    """Check if Flask is installed"""
    try:
        import flask
        print("✅ Flask is installed")
        return True
    except ImportError:
        print("❌ Flask is not installed")
        print("Installing Flask...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "flask"])
            print("✅ Flask installed successfully")
            return True
        except subprocess.CalledProcessError:
            print("❌ Failed to install Flask")
            return False

def check_files():
    """Check if all required files are present"""
    required_files = [
        "web_app.py",
        "templates/index.html",
        "static/style.css",
        "static/script.js",
        "main_interface.py",
        "aadi_agent.py",
        "personality_engine.py",
        "task_protocol.py",
        "response_formatter.py"
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    if missing_files:
        print("❌ Missing required files:")
        for file in missing_files:
            print(f"   - {file}")
        return False
    
    print("✅ All required files present")
    return True

def main():
    """Main launcher function"""
    print("🌐 AADI Web Application Launcher")
    print("=" * 50)
    
    # Check requirements
    if not check_requirements():
        sys.exit(1)
    
    # Check files
    if not check_files():
        sys.exit(1)
    
    print("🚀 Starting AADI Web Application...")
    print("📱 Mobile-friendly interface will be available at:")
    print("   http://localhost:5000")
    print("   http://127.0.0.1:5000")
    print()
    print("📱 To access from mobile device:")
    print("   1. Connect mobile to same WiFi network")
    print("   2. Find your computer's IP address")
    print("   3. Visit http://[YOUR_IP]:5000 on mobile")
    print()
    print("🔧 Press Ctrl+C to stop the server")
    print("=" * 50)
    
    try:
        # Import and run the web app
        from web_app import app
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n👋 AADI Web Application stopped. Goodbye!")
    except Exception as e:
        print(f"❌ Error starting web application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
