import os
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model

# Load model globally to avoid reloading on every request
MODEL_PATH = os.path.join(os.path.dirname(__file__), '..', 'models', 'traffic_classifier.h5')
LABEL_PATH = os.path.join(os.path.dirname(__file__), '..', 'labels.txt')

model = None

def get_model():
    """Lazy loading of the model"""
    global model
    if model is None:
        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError(f"Model file not found at {MODEL_PATH}")
        model = load_model(MODEL_PATH)
    return model

def load_labels():
    """Read labels from labels.txt"""
    if not os.path.exists(LABEL_PATH):
        return []
    with open(LABEL_PATH, 'r') as f:
        labels = [line.strip() for line in f.readlines()]
    return labels

def predict_sign(processed_image):
    """
    Perform prediction on the preprocessed image
    Returns: label (str), confidence (float)
    """
    # Get model
    m = get_model()
    
    # Predict probabilities
    predictions = m.predict(processed_image)
    
    # Get the class index with highest probability
    class_idx = np.argmax(predictions[0])
    confidence = float(predictions[0][class_idx])
    
    # Map index to label
    labels = load_labels()
    if class_idx < len(labels):
        label = labels[class_idx]
    else:
        label = f"Unknown Class {class_idx}"
        
    return label, confidence
