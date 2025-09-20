import streamlit as st
import tempfile
import os
from typing import Optional

# Import voice libraries with error handling
try:
    import speech_recognition as sr
    SPEECH_RECOGNITION_AVAILABLE = True
except ImportError:
    sr = None
    SPEECH_RECOGNITION_AVAILABLE = False

try:
    import pyttsx3
    PYTTSX3_AVAILABLE = True
except ImportError:
    pyttsx3 = None
    PYTTSX3_AVAILABLE = False

try:
    from gtts import gTTS
    GTTS_AVAILABLE = True
except ImportError:
    gTTS = None
    GTTS_AVAILABLE = False

try:
    import pygame
    PYGAME_AVAILABLE = True
except ImportError:
    pygame = None
    PYGAME_AVAILABLE = False

class VoiceManager:
    """Manages text-to-speech and speech-to-text functionality"""
    
    def __init__(self):
        self.recognizer = None
        self.tts_engine = None
        self._initialize_components()
    
    def _initialize_components(self):
        """Initialize all voice components"""
        # Initialize speech recognition
        if SPEECH_RECOGNITION_AVAILABLE and sr:
            self.recognizer = sr.Recognizer()
        
        # Initialize TTS
        self._initialize_tts()
        
        # Initialize pygame mixer
        if PYGAME_AVAILABLE and pygame:
            try:
                pygame.mixer.init()
            except Exception as e:
                st.warning(f"Pygame mixer initialization error: {e}")
    
    def _initialize_tts(self):
        """Initialize text-to-speech engine"""
        try:
            if PYTTSX3_AVAILABLE and pyttsx3:
                self.tts_engine = pyttsx3.init()
                # Set voice properties
                voices = self.tts_engine.getProperty('voices')
                if voices:
                    # Try to set a female voice if available
                    for voice in voices:
                        if 'female' in voice.name.lower() or 'zira' in voice.name.lower():
                            self.tts_engine.setProperty('voice', voice.id)
                            break
                self.tts_engine.setProperty('rate', 150)  # Speed
                self.tts_engine.setProperty('volume', 0.8)  # Volume
            else:
                self.tts_engine = None
        except Exception as e:
            st.warning(f"TTS initialization error: {e}")
            self.tts_engine = None
    
    def text_to_speech_gtts(self, text: str, lang: str = 'en') -> bool:
        """Convert text to speech using gTTS and play it"""
        try:
            if not GTTS_AVAILABLE or not gTTS:
                st.warning("gTTS not available. Please install: pip install gtts")
                return False
            
            if not PYGAME_AVAILABLE or not pygame:
                st.warning("Pygame not available. Please install: pip install pygame")
                return False
            
            # Create gTTS object
            tts = gTTS(text=text, lang=lang, slow=False)
            
            # Save to temporary file
            with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as tmp_file:
                tts.save(tmp_file.name)
                
                # Play the audio file
                pygame.mixer.music.load(tmp_file.name)
                pygame.mixer.music.play()
                
                # Wait for playback to finish
                while pygame.mixer.music.get_busy():
                    pygame.time.wait(100)
                
                # Clean up
                os.unlink(tmp_file.name)
                return True
                
        except Exception as e:
            st.error(f"TTS Error: {e}")
            return False
    
    def text_to_speech_pyttsx3(self, text: str) -> bool:
        """Convert text to speech using pyttsx3"""
        try:
            if self.tts_engine:
                self.tts_engine.say(text)
                self.tts_engine.runAndWait()
                return True
            return False
        except Exception as e:
            st.error(f"TTS Error: {e}")
            return False
    
    def speech_to_text(self, audio_source=None) -> Optional[str]:
        """Convert speech to text using speech_recognition"""
        try:
            if not SPEECH_RECOGNITION_AVAILABLE or not self.recognizer:
                st.error("Speech recognition not available. Please install: pip install SpeechRecognition pyaudio")
                return None
            
            with sr.Microphone() as source:
                st.info("🎤 Listening... Speak now!")
                # Adjust for ambient noise
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                # Listen for audio
                audio = self.recognizer.listen(source, timeout=10, phrase_time_limit=30)
                
            st.info("🔄 Processing speech...")
            # Use Google's free speech recognition
            text = self.recognizer.recognize_google(audio)
            return text
            
        except sr.WaitTimeoutError:
            st.error("⏰ Listening timeout. Please try again.")
            return None
        except sr.UnknownValueError:
            st.error("🤔 Could not understand the audio. Please try again.")
            return None
        except sr.RequestError as e:
            st.error(f"🌐 Speech recognition service error: {e}")
            return None
        except Exception as e:
            st.error(f"🎤 Microphone error: {e}")
            return None
    
    def create_audio_player_widget(self, text: str, key: str = None):
        """Create a Streamlit widget for playing audio"""
        col1, col2 = st.columns([1, 4])
        
        with col1:
            if st.button("🔊 Play", key=f"play_{key}"):
                with st.spinner("Generating audio..."):
                    success = self.text_to_speech_gtts(text)
                    if success:
                        st.success("Audio played!")
                    else:
                        st.error("Audio playback failed")
        
        with col2:
            st.write(f"*\"{text[:100]}{'...' if len(text) > 100 else ''}\"*")

# Global instance
voice_manager = VoiceManager()
