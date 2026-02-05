import cv2
import mediapipe as mp
import numpy as np
import streamlit as st
from config import Config
from modules.utils import process_hand_landmarks

class CameraService:
    def __init__(self, model):
        self.model = model
        self.mp_hands = mp.solutions.hands
        self.mp_drawing = mp.solutions.drawing_utils
        self.hands = self.mp_hands.Hands(
            static_image_mode=False, 
            min_detection_confidence=Config.MIN_DETECTION_CONFIDENCE, 
            max_num_hands=Config.MAX_NUM_HANDS
        )

    def process_frame(self, frame):
        """
        Processes a single frame: detects hands, predicts sign, and draws landmarks.
        Returns: (processed_frame, detected_character)
        """
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(frame_rgb)
        
        detected_char = None
        
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                # Draw landmarks
                self.mp_drawing.draw_landmarks(
                    frame, hand_landmarks, self.mp_hands.HAND_CONNECTIONS)
                
                # Predict sign
                if self.model:
                    try:
                        features = process_hand_landmarks(hand_landmarks)
                        prediction = self.model.predict([np.asarray(features)])
                        predicted_index = int(prediction[0])
                        detected_char = Config.LABELS_DICT.get(predicted_index, '?')
                    except Exception as e:
                        print(f"Prediction error: {e}")

        return frame, detected_char

    def draw_overlay(self, frame, prediction, current_word, current_sentence, instruction=None):
        """Draws UI overlay on the camera frame."""
        height, width, _ = frame.shape
        
        # Draw green box for hand placement
        box_size = int(min(width, height) * 0.6)
        cv2.rectangle(frame, 
                     (width//2 - box_size//2, height//2 - box_size//2),
                     (width//2 + box_size//2, height//2 + box_size//2), 
                     (0, 255, 0), 2)

        # Bottom info panel
        cv2.rectangle(frame, (0, height-100), (width, height), (0, 0, 0), -1)
        
        # Display text
        font = cv2.FONT_HERSHEY_SIMPLEX
        cv2.putText(frame, f"Sign: {prediction or '-'}", (20, height-60), font, 1, (0, 255, 0), 2)
        cv2.putText(frame, f"Word: {current_word}", (200, height-60), font, 1, (255, 255, 0), 2)
        cv2.putText(frame, f"Sentence: {current_sentence}", (20, height-20), font, 0.7, (255, 255, 255), 1)

        if instruction:
             cv2.putText(frame, instruction, (20, 40), font, 0.8, (0, 255, 255), 2)

        return frame
