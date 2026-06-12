from flask import Flask, request, jsonify, render_template
from utils import preprocess_image
from predict import predict_sign
import io
import sys
import os

# Add current directory to path so modules can find each other
sys.path.append(os.path.dirname(__file__))

app = Flask(__name__, static_folder='static', template_folder='templates')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """
    Endpoint to receive an image and return traffic sign prediction and AI description
    """
    if 'image' not in request.files:
        return jsonify({"error": "No image file provided"}), 400
    
    file = request.files['image']
    
    try:
        # Preprocess the image
        img_bytes = io.BytesIO(file.read())
        processed_img = preprocess_image(img_bytes)
        
        # Predict
        label, confidence = predict_sign(processed_img)
        
        # Threshold Check: Reject images that are likely not traffic signs
        if confidence < 0.65:
            return jsonify({
                "label": "Unrecognized / Not a Traffic Sign",
                "confidence": round(confidence, 4)
            })

        return jsonify({
            "label": label,
            "confidence": round(confidence, 4)
        })
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    # Running the API on localhost:5000
    print("API starting...")
    app.run(host='0.0.0.0', port=5000, debug=True)
