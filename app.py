import os
import numpy as np
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import load_img, img_to_array
from PIL import Image
import io
import base64

app = Flask(__name__)

# Configuration
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp'}

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Load the trained model
MODEL_PATH = 'cat_dog_classifier.keras'
try:
    model = load_model(MODEL_PATH)
    print(f"Model loaded successfully from {MODEL_PATH}")
except Exception as e:
    print(f"Error loading model: {e}")
    model = None

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def prepare_image(image_path, target_size=(150, 150)):
    """Load and preprocess image for prediction"""
    img = load_img(image_path, target_size=target_size)
    img_array = img_to_array(img)
    img_array = img_array / 255.0  # Normalize
    img_array = np.expand_dims(img_array, axis=0)  # Add batch dimension
    return img_array

def get_image_base64(image_path):
    """Convert image to base64 for displaying in frontend"""
    with open(image_path, 'rb') as f:
        return base64.b64encode(f.read()).decode()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    # Check if model is loaded
    if model is None:
        return jsonify({'error': 'Model not loaded. Please ensure cat_dog_classifier.keras exists.'}), 500
    
    # Check if file is present
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file type. Allowed: png, jpg, jpeg, gif, bmp'}), 400
    
    try:
        # Save the uploaded file
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Prepare image and make prediction
        img_array = prepare_image(filepath)
        prediction = model.predict(img_array, verbose=0)
        
        # Get prediction result (assuming binary classification with sigmoid)
        confidence = float(prediction[0][0])
        
        # Determine class (adjust threshold if needed)
        if confidence > 0.5:
            predicted_class = 'Dog'
            confidence_percent = confidence * 100
        else:
            predicted_class = 'Cat'
            confidence_percent = (1 - confidence) * 100
        
        # Get base64 image for display
        img_base64 = get_image_base64(filepath)
        
        # Clean up - optionally delete the uploaded file
        os.remove(filepath)
        
        return jsonify({
            'success': True,
            'prediction': predicted_class,
            'confidence': round(confidence_percent, 2),
            'image': f'data:image/jpeg;base64,{img_base64}'
        })
    
    except Exception as e:
        return jsonify({'error': f'Prediction error: {str(e)}'}), 500

@app.route('/health', methods=['GET'])
def health():
    model_status = 'loaded' if model is not None else 'not_loaded'
    return jsonify({'status': 'ok', 'model_status': model_status})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
