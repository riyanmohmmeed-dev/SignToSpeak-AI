import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    MODEL_PATH = os.path.join(os.path.dirname(__file__), "models/model.p")
    
    # Hand detection settings
    MIN_DETECTION_CONFIDENCE = 0.5
    MAX_NUM_HANDS = 1
    
    # Label dictionary for ASL
    LABELS_DICT = {
        0: 'A', 1: 'B', 2: 'C', 3: 'D', 4: 'E', 5: 'F', 6: 'G', 7: 'H', 8: 'I', 9: 'J', 
        10: 'K', 11: 'L', 12: 'M', 13: 'N', 14: 'O', 15: 'P', 16: 'Q', 17: 'R', 18: 'S', 
        19: 'T', 20: 'U', 21: 'V', 22: 'W', 23: 'X', 24: 'Y', 25: 'Z', 
        26: '0', 27: '1', 28: '2', 29: '3', 30: '4', 31: '5', 32: '6', 33: '7', 34: '8', 35: '9',
        36: ' ', 37: '.'
    }

    # Quiz Questions for Learning Mode
    QUIZ_QUESTIONS = [
        {"question": "Show me the letter 'A'", "target": "A"},
        {"question": "Show me the letter 'B'", "target": "B"},
        {"question": "Show me the letter 'C'", "target": "C"},
        {"question": "Show me the letter 'H'", "target": "H"},
        {"question": "Show me the letter 'L'", "target": "L"},
        # Add more...
    ]
