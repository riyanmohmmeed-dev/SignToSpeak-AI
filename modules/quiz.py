import streamlit as st
import random
from config import Config

class QuizService:
    def __init__(self):
        pass
        
    def get_random_question(self):
        return random.choice(Config.QUIZ_QUESTIONS)
        
    def check_answer(self, detected_char, target_char):
        return detected_char == target_char
