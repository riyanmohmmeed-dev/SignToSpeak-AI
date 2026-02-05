import google.generativeai as genai
import streamlit as st
from gtts import gTTS
import tempfile
from config import Config

class ChatService:
    def __init__(self):
        if not Config.GOOGLE_API_KEY:
            st.error("⚠️ GOOGLE_API_KEY is missing in .env file!")
            return
            
        genai.configure(api_key=Config.GOOGLE_API_KEY)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
        
    def get_response(self, user_text, history=[]):
        """Get AI response from Gemini."""
        try:
            chat = self.model.start_chat(history=history)
            response = chat.send_message(user_text)
            return response.text
        except Exception as e:
            return f"Thinking error: {str(e)}"

    def text_to_speech(self, text):
        """Convert text to audio file path."""
        try:
            tts = gTTS(text=text, lang='en')
            # Create a unique temp file
            with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as fp:
                tts.save(fp.name)
                return fp.name
        except Exception as e:
            st.error(f"Audio Error: {e}")
            return None
