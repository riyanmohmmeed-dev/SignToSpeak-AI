import streamlit as st
import cv2
import time
import os
import threading
from config import Config
from modules.utils import load_model
from modules.camera import CameraService
from modules.chat import ChatService
from modules.quiz import QuizService
from modules.voice import VoiceService
from streamlit_mic_recorder import mic_recorder

# --- Page Config ---
st.set_page_config(
    page_title="SignToSpeak AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CSS Styling ---
st.markdown("""
<style>
    /* Dark Theme Optimization */
    .stApp { background-color: #0E1117; color: white; }
    
    /* Chat Bubbles */
    .chat-container { display: flex; flex-direction: column; gap: 10px; margin-bottom: 20px; }
    .user-msg { 
        align_self: flex-end; 
        background: #2b5c8a; 
        padding: 10px 15px; 
        border-radius: 15px 15px 0 15px; 
        margin: 5px; 
        max_width: 80%;
    }
    .bot-msg { 
        align_self: flex-start; 
        background: #262730; 
        padding: 10px 15px; 
        border-radius: 15px 15px 15px 0; 
        margin: 5px; 
        max_width: 80%;
        border: 1px solid #444;
    }
    
    /* Dashboard Cards */
    .stat-card {
        background: #1e1e1e;
        padding: 15px;
        border-radius: 10px;
        text-align: center;
        border: 1px solid #333;
    }
    .stat-val { font-size: 24px; font-weight: bold; color: #00d2ff; }
    .stat-label { font-size: 14px; color: #888; }
</style>
""", unsafe_allow_html=True)

# --- Initialization ---
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
if 'current_word' not in st.session_state:
    st.session_state.current_word = ""
if 'current_sentence' not in st.session_state:
    st.session_state.current_sentence = ""
if 'score' not in st.session_state:
    st.session_state.score = 0

# Load Services
model = load_model()
camera_service = CameraService(model)
chat_service = ChatService()
quiz_service = QuizService()
voice_service = VoiceService()

# --- Sidebar ---
with st.sidebar:
    st.title("🤖 SignToSpeak")
    st.write("Disability Support Assistant")
    
    mode = st.radio("Choose Mode", ["💬 Chat Assistant", "🎓 Learning Mode", "ℹ️ About"])
    
    st.markdown("---")
    st.metric("Session Score", st.session_state.score)
    
    if st.button("Clear Chat"):
        st.session_state.chat_history = []
        st.rerun()
    
    if st.button("Clear Input (Words)", type="secondary"):
        st.session_state.current_word = ""
        st.session_state.current_sentence = ""
        st.toast("Input Cleared!")
        st.rerun()

# --- Main Functions ---
def run_camera_loop():
    """Runs the camera loop in the main UI placeholder."""
    cap = cv2.VideoCapture(0)
    frame_placeholder = st.empty()
    stop_button = st.button("Stop Camera")
    
    word_buffer = ""
    last_pred_time = time.time()
    
    while cap.isOpened() and not stop_button:
        ret, frame = cap.read()
        if not ret:
            st.error("Camera not accessible!")
            break
            
        # Process Frame
        frame, detected_char = camera_service.process_frame(frame)
        
        # Draw UI
        frame = camera_service.draw_overlay(
            frame, 
            detected_char, 
            st.session_state.current_word, 
            st.session_state.current_sentence
        )
        
        # Display in Streamlit
        frame_placeholder.image(frame, channels="BGR", use_container_width=True)
        
        # Word Logic (Simplified)
        if detected_char and detected_char != '?':
            # Simple debounce logic
            if time.time() - last_pred_time > 1.5:  # 1.5 sec delay per letter capture
                st.session_state.current_word += detected_char
                last_pred_time = time.time()
                st.toast(f"Captured: {detected_char}")
                
        # [TODO] Add gesture logic for SPACE (Add Word) and ENTER (Send Sentence)
        
        # Keyboard emulation for web (limited in Streamlit)
        # We use Sidebar buttons for sending in this version
        
    cap.release()

# --- Layouts ---

if mode == "💬 Chat Assistant":
    col1, col2 = st.columns([1.5, 1])
    
    with col1:
        st.header("Live Vision")
        run_camera_loop()
        
        # Manual Input
        st.session_state.current_sentence = st.text_input(
            "⌨️ Manual Input / Edit Sentence", 
            value=st.session_state.current_sentence,
            placeholder="Type here or use signs..."
        )
        
        # Correction Controls
        c1, c2, c3, c4 = st.columns(4)
        if c1.button("BACKSPACE"):
            st.session_state.current_word = st.session_state.current_word[:-1]
        if c2.button("ADD WORD"):
            st.session_state.current_sentence += " " + st.session_state.current_word
            st.session_state.current_word = ""
        if c3.button("CLEAR ALL"):
            st.session_state.current_word = ""
            st.session_state.current_sentence = ""
            st.rerun()
        if c4.button("SEND MESSAGE", type="primary"):
            msg = st.session_state.current_sentence.strip()
            if msg:
                st.session_state.chat_history.append({"role": "user", "content": msg})
                
                # Get Bot Response
                with st.spinner("Thinking..."):
                    bot_reply = chat_service.get_response(msg)
                    audio_file = chat_service.text_to_speech(bot_reply)
                    
                st.session_state.chat_history.append({
                    "role": "bot", 
                    "content": bot_reply,
                    "audio": audio_file
                })
                
                st.session_state.current_sentence = "" # Reset
                st.rerun()
        
        # --- Voice Controls ---
        st.write("🎤 **Voice Command / Note**")
        audio = mic_recorder(
            start_prompt="Start Recording",
            stop_prompt="Stop Recording",
            key='recorder'
        )
        
        if audio:
            audio_bytes = audio['bytes']
            with st.spinner("Processing Voice..."):
                transcription = voice_service.transcribe_audio(audio_bytes)
                if transcription and not transcription.startswith("Error"):
                    st.session_state.current_sentence += " " + transcription
                    st.toast(f"Transcribed: {transcription}")
                
                # Optional: Add as Voice Note to Chat
                if st.button("Send as Voice Note"):
                    filename = f"voice_{int(time.time())}.wav"
                    path = voice_service.save_voice_note(audio_bytes, filename)
                    st.session_state.chat_history.append({
                        "role": "user", 
                        "content": "🎤 *Voice Note*", 
                        "audio": path
                    })
                    st.rerun()

    with col2:
        st.header("Conversation")
        chat_container = st.container()
        with chat_container:
            for chat in st.session_state.chat_history:
                css_class = "user-msg" if chat["role"] == "user" else "bot-msg"
                st.markdown(f"""
                <div class="chat-container">
                    <div class="{css_class}">{chat["content"]}</div>
                </div>
                """, unsafe_allow_html=True)
                
                if "audio" in chat and chat["audio"]:
                    st.audio(chat["audio"])

elif mode == "🎓 Learning Mode":
    st.header("Gamified Learning")
    
    if 'quiz_q' not in st.session_state:
        st.session_state.quiz_q = quiz_service.get_random_question()
        
    st.info(f"👉 Task: {st.session_state.quiz_q['question']}")
    
    # Simple camera loop for verification
    # (In full version, this would check if prediction == target)
    if st.button("I'm doing it! verify"):
        st.success("Correct! +10 Points")
        st.session_state.score += 10
        del st.session_state['quiz_q'] # New question
        st.experimental_rerun()

elif mode == "ℹ️ About":
    st.title("About SignToSpeak")
    st.markdown("""
    **SignToSpeak** bridges the gap between sign language users and the world.
    
    ### Features
    - 👁️ **Real-time SL Recognition**: Translates hand signs to text.
    - 🧠 **AI Context**: Uses Google Gemini to understand incomplete sentences.
    - 🗣️ **Bidirectional**: Speaks back to the user.
    - 🎓 **Learning Mode**: Helps you practice your signs.
    
    *Built with Python, OpenCV, MediaPipe, and Gemini AI.*
    """)
