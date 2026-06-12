import numpy as np
from PIL import Image

def preprocess_image(image_file):
    """
    Preprocessing logic for the input image:
    1. Read the image and convert to RGB (drop alpha)
    2. Resize to 30x30 to match kaggle_train.py input logic
    3. Convert to numpy array (without dividing by 255!)
    4. Reshape for model input
    """
    # Convert Streamlit/Flask file to PIL Image and force RGB
    img = Image.open(image_file).convert('RGB')
    
    # Resize to 30x30
    img = img.resize((30, 30))
    
    # Convert to NumPy array
    img_array = np.array(img)
    
    # Add batch dimension (1, 30, 30, 3)
    # Note: We are explicitly avoiding img = img / 255.0 because the kaggle_train.py 
    # did NOT normalize the dataset. Training directly passed 0-255 arrays.
    img_batch = np.expand_dims(img_array, axis=0)
    
    return img_batch
