import os
import io
import speech_recognition as sr
from pydub import AudioSegment

class VoiceService:
    """
    Handles audio recording processing and Speech-to-Text (STT).
    """
    def __init__(self):
        self.recognizer = sr.Recognizer()

    def transcribe_audio(self, audio_bytes):
        """
        Converts audio bytes (from streamlit-mic-recorder) to text.
        """
        if not audio_bytes:
            return None
        
        try:
            # streamlit-mic-recorder provides webm/wav bytes. 
            # We convert to wav using pydub for compatibility with SpeechRecognition.
            audio = AudioSegment.from_file(io.BytesIO(audio_bytes))
            wav_io = io.BytesIO()
            audio.export(wav_io, format="wav")
            wav_io.seek(0)
            
            with sr.AudioFile(wav_io) as source:
                audio_data = self.recognizer.record(source)
                text = self.recognizer.recognize_google(audio_data)
                return text
        except Exception as e:
            print(f"Transcription error: {e}")
            return f"Error: {e}"

    def save_voice_note(self, audio_bytes, filename="voice_note.wav"):
        """Saves audio bytes to a file for playback."""
        try:
            audio = AudioSegment.from_file(io.BytesIO(audio_bytes))
            path = os.path.join("assets", filename)
            audio.export(path, format="wav")
            return path
        except Exception as e:
            print(f"Save error: {e}")
            return None
