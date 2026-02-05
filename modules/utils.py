import pickle
import os
import streamlit as st
from config import Config

@st.cache_resource
def load_model():
    """Loads the trained ASL model from pickle file."""
    if not os.path.exists(Config.MODEL_PATH):
        st.error(f"❌ Model not found at {Config.MODEL_PATH}")
        return None
    
    try:
        model_dict = pickle.load(open(Config.MODEL_PATH, 'rb'))
        return model_dict['model']
    except Exception as e:
        st.error(f"❌ Error loading model: {e}")
        return None

def process_hand_landmarks(hand_landmarks):
    """Normalized hand landmarks for prediction."""
    data_aux = []
    x_ = []
    y_ = []
    
    for landmark in hand_landmarks.landmark:
        x_.append(landmark.x)
        y_.append(landmark.y)
    
    for landmark in hand_landmarks.landmark:
        data_aux.append(landmark.x - min(x_))
        data_aux.append(landmark.y - min(y_))
    
    # Pad to expected length if needed (42 features)
    while len(data_aux) < 42:
        data_aux.append(0)
        
    return data_aux[:42]
