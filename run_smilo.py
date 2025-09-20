#!/usr/bin/env python3
"""
Smilo Launcher Script
Run this script to start your Smilo AI Life Companion
"""

import subprocess
import sys
import os
from pathlib import Path

def check_dependencies():
    """Check if required dependencies are installed"""
    try:
        import streamlit
        import groq
        import google.generativeai
        print("✅ All core dependencies found!")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def check_optional_dependencies():
    """Check optional dependencies and provide guidance"""
    optional_deps = {
        'speechrecognition': 'Voice input functionality',
        'pyttsx3': 'Text-to-speech functionality', 
        'pygame': 'Audio playback',
        'pyaudio': 'Microphone input'
    }
    
    missing_optional = []
    
    for dep, description in optional_deps.items():
        try:
            __import__(dep)
        except ImportError:
            missing_optional.append(f"{dep} ({description})")
    
    if missing_optional:
        print("⚠️  Optional dependencies missing (voice features may be limited):")
        for dep in missing_optional:
            print(f"   - {dep}")
        print("   Install with: pip install -r requirements.txt")
    else:
        print("✅ All optional dependencies found!")

def main():
    """Main launcher function"""
    print("🚀 Starting Smilo - Your AI Life Companion...")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not Path("app.py").exists():
        print("❌ app.py not found. Please run this script from the Smilo directory.")
        sys.exit(1)
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    check_optional_dependencies()
    
    # Check for environment file
    if Path(".env").exists():
        print("✅ Found .env file with API keys")
    else:
        print("💡 No .env file found. You can still use demo mode!")
        print("   To enable full AI features, create a .env file with:")
        print("   GROQ_API_KEY=your_key_here")
        print("   GEMINI_API_KEY=your_key_here")
    
    print("=" * 50)
    print("🌟 Launching Smilo...")
    print("📱 Your browser should open automatically")
    print("🔗 If not, visit: http://localhost:8501")
    print("=" * 50)
    
    try:
        # Launch Streamlit with automatic port selection
        import socket
        
        def find_free_port():
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.bind(('', 0))
                s.listen(1)
                port = s.getsockname()[1]
            return port
        
        port = find_free_port()
        print(f"🌐 Starting Smilo on port {port}")
        
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "app.py",
            "--server.port", str(port),
            "--theme.base", "light",
            "--theme.primaryColor", "#667eea",
            "--theme.backgroundColor", "#ffffff",
            "--theme.secondaryBackgroundColor", "#f0f2f6"
        ])
    except KeyboardInterrupt:
        print("\n👋 Thanks for using Smilo! See you next time!")
    except Exception as e:
        print(f"❌ Error launching Smilo: {e}")
        print("Try running manually: streamlit run app.py")

if __name__ == "__main__":
    main()
