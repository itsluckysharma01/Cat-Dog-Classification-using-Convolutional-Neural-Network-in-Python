# 🐱🐶 Cat and Dog Classification Using CNN (Streamlit Frontend)

An interactive Streamlit web app that uses a trained CNN model to classify uploaded images as **Cat** or **Dog** with confidence scores.

## 🚀 Quick Links

- [Features](#features)
- [Project Structure](#project-structure)
- [Setup](#setup)
- [Run The App](#run-the-app)
- [How To Use](#how-to-use)
- [Troubleshooting](#troubleshooting)

## ✨ Features

- **🎯 Instant Predictions** - Get classification results in real-time
- **📷 Multiple Input Methods** - Upload images or capture via camera
- **📊 Confidence Display** - View prediction confidence with visual progress bar
- **⚙️ Adjustable Threshold** - Set custom confidence thresholds
- **🎨 Beautiful UI** - Modern, responsive interface with gradient background
- **💾 Model Caching** - Efficient model loading for faster predictions
- **📱 Mobile Friendly** - Works seamlessly on desktop and mobile devices

## 📁 Project Structure

```
.
├── streamlit_app.py              # Main Streamlit application
├── cnn_cat_dog_classifier.keras  # Trained CNN model
├── requirements.txt              # Python dependencies
└── README.md                     # This file
```

## ⚙️ Setup

<details open>
<summary><strong>📝 Step 1: Create and Activate Virtual Environment</strong></summary>

**Windows (CMD):**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**Windows (PowerShell):**

```bash
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS/Linux:**

```bash
python -m venv .venv
source .venv/bin/activate
```

</details>

<details open>
<summary><strong>📦 Step 2: Install Dependencies</strong></summary>

```bash
pip install -r requirements.txt
```

</details>

## 🎬 Run The App

```bash
streamlit run streamlit_app.py
```

The app will automatically open in your browser at:

```
http://localhost:8501
```

## 📖 How To Use

1. **Open the App** - Launch the application using the command above
2. **Choose Input Method**:
   - **File Upload** - Drag and drop or click to select an image
   - **Camera Capture** - Take a photo directly from your device
3. **View Results** - The app displays:
   - Uploaded/captured image
   - Predicted class (Cat 🐱 or Dog 🐶)
   - Confidence percentage
   - Visual confidence bar
4. **Adjust Settings** (Optional) - Use the sidebar to change confidence threshold

### Supported Image Formats

- JPG / JPEG
- PNG
- WebP
- GIF

## 🔧 Troubleshooting

<details>
<summary><strong>❌ Model Not Found Error</strong></summary>

**Issue:** `FileNotFoundError: cnn_cat_dog_classifier.keras`

**Solution:** Ensure `cnn_cat_dog_classifier.keras` exists in the same directory as `streamlit_app.py`

</details>

<details>
<summary><strong>🐍 Python Version Issues</strong></summary>

**Issue:** Incompatible Python version or TensorFlow errors

**Solution:** Use Python 3.9 or higher

```bash
python --version  # Check version
```

</details>

<details>
<summary><strong>📦 Package Installation Fails</strong></summary>

**Issue:** `ERROR: Could not install packages`

**Solution:** Upgrade pip and try again

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

</details>

<details>
<summary><strong>🎨 Streamlit Port Already in Use</strong></summary>

**Issue:** `Error: Address already in use`

**Solution:** Run on a different port

```bash
streamlit run streamlit_app.py --server.port 8502
```

</details>

<details>
<summary><strong>⚡ Slow Predictions</strong></summary>

**Issue:** First prediction takes a long time

**Solution:** This is normal - the model is being loaded for the first time. Subsequent predictions will be faster due to Streamlit's caching.

</details>

## 🏗️ Model Details

- **Architecture**: Convolutional Neural Network (CNN)
- **Classes**: Cat, Dog
- **Input Size**: 224 × 224 pixels
- **Input Channels**: 3 (RGB)
- **Framework**: TensorFlow/Keras
- **Output**: Binary classification with confidence scores

## 📊 Model Output Interpretation

- **Cat 🐱**: Prediction confidence < 50%
- **Dog 🐶**: Prediction confidence ≥ 50%
- **Confidence Score**: Shows how certain the model is (0-100%)

## 🎓 Tips for Best Results

1. **Clear Images** - Use clear, well-lit photos
2. **Single Subject** - Images with one cat or dog work best
3. **Full View** - Include the entire animal in the frame
4. **Good Angle** - Front or side angles work better than extreme angles

## 🔄 Updating the Model

To use a different trained model:

1. Replace `cnn_cat_dog_classifier.keras` with your new model
2. Ensure the model expects 224×224 RGB images as input
3. Restart the Streamlit app

## 📚 Dependencies

| Package    | Version | Purpose             |
| ---------- | ------- | ------------------- |
| streamlit  | 1.28.1  | Web framework       |
| tensorflow | 2.15.0  | Deep learning       |
| keras      | 2.15.0  | Neural networks     |
| Pillow     | 10.0.0  | Image processing    |
| numpy      | 1.24.3  | Numerical computing |

## 📝 License

This project is provided as-is for educational purposes.

---

**Made with ❤️ using Streamlit and TensorFlow**
