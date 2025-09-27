#!/usr/bin/env python3
"""
AADI Quick Start Script
Simple launcher for AADI - Autonomous, Absolute, Dynamic Intelligence
"""

import sys
import os
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("❌ Error: AADI requires Python 3.7 or higher")
        print(f"   Current version: {sys.version}")
        print("   Please upgrade Python and try again.")
        return False
    return True

def check_files():
    """Check if all required AADI files are present"""
    required_files = [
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
        print("❌ Error: Missing required AADI files:")
        for file in missing_files:
            print(f"   - {file}")
        print("   Please ensure all AADI files are in the same directory.")
        return False
    
    return True

def main():
    """Main launcher function"""
    print("🤖 AADI - Autonomous, Absolute, Dynamic Intelligence")
    print("=" * 60)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Check required files
    if not check_files():
        sys.exit(1)
    
    print("✅ Python version: OK")
    print("✅ Required files: OK")
    print("=" * 60)
    
    # Import and run AADI
    try:
        from main_interface import AADIMainInterface
        
        # Get master name from command line or prompt
        master_name = "Master"
        if len(sys.argv) > 1:
            master_name = sys.argv[1]
        else:
            try:
                master_name = input("Enter your name (or press Enter for 'Master'): ").strip()
                if not master_name:
                    master_name = "Master"
            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                sys.exit(0)
        
        # Create and run AADI
        print(f"\n🚀 Starting AADI for {master_name}...")
        aadi = AADIMainInterface(master_name)
        aadi.run()
        
    except ImportError as e:
        print(f"❌ Import Error: {e}")
        print("   Please ensure all AADI files are in the same directory.")
        sys.exit(1)
    except KeyboardInterrupt:
        print(f"\n👋 AADI session ended. Goodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Error starting AADI: {e}")
        print("   Please check the error and try again.")
        sys.exit(1)

if __name__ == "__main__":
    main()
