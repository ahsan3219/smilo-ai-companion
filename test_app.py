#!/usr/bin/env python3
"""
Simple test script to verify Smilo app components work
"""

import sys
import os

def test_imports():
    """Test if all required modules can be imported"""
    print("🧪 Testing Smilo imports...")
    
    try:
        import streamlit as st
        print("✅ Streamlit imported successfully")
    except ImportError as e:
        print(f"❌ Streamlit import failed: {e}")
        return False
    
    try:
        from config import APP_TITLE, APP_ICON, TAGLINE
        print("✅ Config imported successfully")
    except ImportError as e:
        print(f"❌ Config import failed: {e}")
        return False
    
    try:
        from demo_mode import demo_llm_manager
        print("✅ Demo mode imported successfully")
    except ImportError as e:
        print(f"❌ Demo mode import failed: {e}")
        return False
    
    try:
        from demo_data import load_demo_data
        print("✅ Demo data imported successfully")
    except ImportError as e:
        print(f"❌ Demo data import failed: {e}")
        return False
    
    # Test optional imports
    try:
        from utils.llm_clients import llm_manager
        print("✅ LLM clients imported successfully")
    except ImportError as e:
        print(f"⚠️  LLM clients not available (will use demo mode): {e}")
    
    try:
        from utils.voice_utils import voice_manager
        print("✅ Voice utils imported successfully")
    except ImportError as e:
        print(f"⚠️  Voice utils not available: {e}")
    
    return True

def test_demo_functionality():
    """Test demo mode functionality"""
    print("\n🎮 Testing demo functionality...")
    
    try:
        from demo_mode import demo_llm_manager
        
        # Test sentiment analysis
        result = demo_llm_manager.analyze_sentiment("I'm feeling great today!")
        print(f"✅ Sentiment analysis: {result}")
        
        # Test task suggestions
        suggestions = demo_llm_manager.generate_task_suggestions("test context")
        print(f"✅ Task suggestions: {len(suggestions)} suggestions generated")
        
        # Test chat response
        response = demo_llm_manager.chat_with_groq([{"role": "user", "content": "Hello"}])
        print(f"✅ Chat response: {response[:50]}...")
        
        return True
    except Exception as e:
        print(f"❌ Demo functionality test failed: {e}")
        return False

def main():
    """Main test function"""
    print("🚀 Smilo App Test Suite")
    print("=" * 50)
    
    # Test imports
    if not test_imports():
        print("\n❌ Import tests failed. Please check your dependencies.")
        return False
    
    # Test demo functionality
    if not test_demo_functionality():
        print("\n❌ Demo functionality tests failed.")
        return False
    
    print("\n🎉 All tests passed! Smilo is ready to run.")
    print("\nTo start the app, run:")
    print("  streamlit run app.py")
    print("\nOr use the launcher:")
    print("  python run_smilo.py")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
