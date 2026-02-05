# 🤖 SignToSpeak - AI Sign Language Assistant

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Gemini AI](https://img.shields.io/badge/Google%20Gemini-8E75B2?style=for-the-badge&logo=google&logoColor=white)](https://deepmind.google/technologies/gemini/)

An advanced AI-powered assistant that bridges the communication gap between sign language users and non-signers. It translates hand gestures to text, understands context using Gemini AI, and speaks back responses.

---

## ✨ Features

### 1. 👁️ Real-time Sign Recognition
- Uses **MediaPipe** and **OpenCV** to track hand landmarks.
- Predicts ASL characters (A-Z, 0-9) instantly using a trained model.

### 2. 🧠 Context-Aware AI Chat
- Connects to **Google Gemini AI** to understand your sentences even if they are broken or incomplete.
- Example: *User signs "Water bottle where"* → *AI replies "The water bottle is on the table."*

### 3. 🗣️ Bidirectional Communication
- **Text-to-Speech**: The AI speaks out the response so the hearing person can listen.
- **Visual Dashboard**: A sleek dark-mode UI for easy interaction.

### 4. 🎓 Gamified Learning Mode
- Learn ASL interactively! The app challenges you to show specific signs and verifies your accuracy.

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- Webcam
- Google API Key (Get it from [Google AI Studio](https://aistudio.google.com/))

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/mohammedriyan-dev/SignToSpeak.git
   cd SignToSpeak
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure API Key**
   - Rename `.env` to `.env` (it's already there)
   - Open it and paste your key:
     ```env
     GOOGLE_API_KEY=your_actual_api_key_here
     ```

4. **Run the App**
   ```bash
   streamlit run main.py
   ```

---

## 🏗️ Architecture

```
SignToSpeak/
├── main.py              # Streamlit Dashboard Entry
├── config.py            # Global Settings
├── modules/
│   ├── camera.py        # Computer Vision Logic (MediaPipe)
│   ├── chat.py          # Gemini AI & TTS Integration
│   └── quiz.py          # Learning Mode Logic
└── models/
    └── model.p          # Trained ASL Prediction Model
```

---

## 👨‍💻 Author

**Riyan Mohammed**
[![GitHub](https://img.shields.io/badge/GitHub-mohammedriyan--dev-181717?style=flat-square&logo=github)](https://github.com/mohammedriyan-dev)
