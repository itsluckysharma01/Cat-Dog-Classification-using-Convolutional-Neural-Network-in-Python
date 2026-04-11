# 🐱🐶 Cat & Dog Classification using Convolutional Neural Network

> A production-ready deep learning project with multiple frontend options for classifying images as cats or dogs using CNN

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-success.svg)](.)

---

## 📌 Table of Contents

| Section                                         | Quick Preview            |
| ----------------------------------------------- | ------------------------ |
| 🚀 [Quick Start](#-quick-start)                 | Get running in 2 minutes |
| ✨ [Features](#-features)                       | What's included          |
| 🎯 [Available Frontends](#-available-frontends) | Choose your interface    |
| 📁 [Project Structure](#-project-structure)     | File organization        |
| 🔧 [Installation](#-installation)               | Setup guide              |
| 📖 [Usage Guide](#-usage-guide)                 | How to use each app      |
| 🧠 [Model Details](#-model-details)             | Technical info           |
| 🐛 [Troubleshooting](#-troubleshooting)         | Common issues            |
| 🤝 [Contributing](#-contributing)               | Help improve             |

---

## 🚀 Quick Start

<details open>
<summary><strong>⚡ Start in 30 seconds (Windows)</strong></summary>

```bash
# Option 1: Using batch file
double-click run_app.bat

# Option 2: Using Python
python run_app.py

# Option 3: Manual
pip install Flask
python app.py
```

Then visit: **http://localhost:5000**

</details>

<details>
<summary><strong>⚡ Start in 30 seconds (macOS/Linux)</strong></summary>

```bash
pip install -r requirements.txt
python app.py
```

Then visit: **http://localhost:5000**

</details>

---

## ✨ Features

<details open>
<summary><strong>🎯 Core Features</strong></summary>

- ✅ **Real-time Predictions** - Instant classification with confidence scores
- ✅ **Multiple Image Formats** - PNG, JPG, JPEG, GIF, BMP support
- ✅ **Drag & Drop Upload** - Intuitive file handling
- ✅ **Confidence Visualization** - Animated progress bars
- ✅ **Responsive Design** - Works on desktop, tablet, mobile
- ✅ **Beautiful UI** - Modern gradient design with smooth animations
- ✅ **File Validation** - Security checks on uploads
- ✅ **Auto-cleanup** - Temporary files removed after prediction

</details>

<details>
<summary><strong>🎨 Visual Features</strong></summary>

- 🌟 Animated loading spinner
- 🌈 Gradient backgrounds and smooth transitions
- 📊 Live confidence bar animation
- 🎬 Slide-in transitions for results
- 📱 Mobile-optimized interface
- 🌙 Clean, modern aesthetics

</details>

<details>
<summary><strong>⚙️ Technical Features</strong></summary>

- 🔐 Secure file upload handling
- 📦 Efficient model loading
- 🚀 Optimized image preprocessing
- 💾 16MB file size limit
- 🛡️ Input validation
- 📋 Health check endpoints
- ⏱️ Fast inference times

</details>

---

## 🎯 Available Frontends

### 1. 🌐 Flask Web App (Recommended)

```
URL: http://localhost:5000
Start: python app.py or double-click run_app.bat
```

**Perfect for:**

- Web-based deployment
- Team sharing
- Production use
- Modern browser interface

[📖 Full Flask Guide](FLASK_APP_GUIDE.md) | [🚀 Start Flask](#️-installation)

<details>
<summary><strong>Flask Features</strong></summary>

- Modern, responsive web UI
- Drag & drop file upload
- Real-time predictions
- Confidence visualization
- Mobile-friendly design
- RESTful API endpoints

</details>

---

### 2. 🎬 Streamlit Interface

```
URL: http://localhost:8501
Start: streamlit run streamlit_app.py
```

**Perfect for:**

- Data science projects
- Quick prototyping
- Live demos
- Jupyter-like experience

<details>
<summary><strong>Streamlit Features</strong></summary>

- Camera capture support
- Adjustable threshold slider
- Model caching
- Built-in file uploader
- Lightweight deployment

</details>

---

## 📁 Project Structure

<details open>
<summary><strong>📂 File Organization</strong></summary>

```
.
├── 🌐 Flask Web App
│   ├── app.py                              # Flask server
│   ├── templates/
│   │   └── index.html                      # Web interface
│   ├── uploads/                            # Temporary storage
│   ├── run_app.bat                         # Windows launcher
│   └── run_app.py                          # Python launcher
│
├── 🎬 Streamlit App
│   └── streamlit_app.py                    # Streamlit application
│
├── 🧠 Model & Data
│   ├── cat_dog_classifier.keras            # Trained model (Keras)
│   ├── cat_dog_classifier.h5               # Trained model (H5)
│   ├── Cat & Dog Classification using CNN.ipynb
│   └── trained_Cat_&_Dog_Classification_using_CNN (1).ipynb
│
├── 📚 Documentation
│   ├── README.md                           # This file
│   ├── FLASK_APP_GUIDE.md                  # Flask documentation
│   └── requirements.txt                    # Python dependencies
```

</details>

---

## 🔧 Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)
- Modern web browser

<details open>
<summary><strong>📝 Step 1: Clone/Download Project</strong></summary>

```bash
# If using git
git clone https://github.com/itsluckysharma01/Cat-Dog-Classification-using-CNN.git
cd "Cat & Dog Classification using CNN"

# Or simply navigate to your project folder
```

</details>

<details open>
<summary><strong>🔗 Step 2: Create Virtual Environment (Recommended)</strong></summary>

**Windows (CMD):**

```bash
python -m venv venv
venv\Scripts\activate
```

**Windows (PowerShell):**

```bash
python -m venv venv
venv\Scripts\Activate.ps1
```

**macOS/Linux:**

```bash
python -m venv venv
source venv/bin/activate
```

</details>

<details open>
<summary><strong>📦 Step 3: Install Dependencies</strong></summary>

```bash
pip install -r requirements.txt
```

This installs:

- TensorFlow & Keras (model)
- Flask (web server)
- NumPy & Pillow (image processing)
- All other required packages

</details>

<details>
<summary><strong>✅ Step 4: Verify Installation</strong></summary>

```bash
python -c "import tensorflow; import flask; print('✓ All dependencies installed!')"
```

</details>

---

## 📖 Usage Guide

### 🌐 Using Flask Web App (Recommended)

<details open>
<summary><strong>🎯 Start the Application</strong></summary>

**Option 1: Windows Batch File** (Easiest)

```bash
double-click run_app.bat
```

**Option 2: Python Script**

```bash
python run_app.py
```

**Option 3: Direct Flask**

```bash
python app.py
```

The app opens automatically at **http://localhost:5000**

</details>

<details open>
<summary><strong>📸 Upload and Classify</strong></summary>

1. **Upload Image**
   - Click the upload area or drag & drop an image
   - Supported formats: PNG, JPG, GIF, BMP
   - Maximum size: 16MB

2. **Preview**
   - See the selected filename
   - View file preview before prediction

3. **Predict**
   - Click the "Predict" button
   - Wait for analysis (a few seconds)

4. **View Results**
   - See the uploaded image
   - Read prediction: **Cat** or **Dog**
   - Check confidence percentage (0-100%)

5. **Try Again**
   - Click "Predict Another"
   - Upload a new image

</details>

<details>
<summary><strong>🔗 API Usage (Advanced)</strong></summary>

**Health Check**

```bash
curl http://localhost:5000/health
```

**Make Prediction**

```bash
curl -X POST -F "file=@image.jpg" http://localhost:5000/predict
```

**Response Example:**

```json
{
  "success": true,
  "prediction": "Dog",
  "confidence": 94.23,
  "image": "data:image/jpeg;base64,..."
}
```

</details>

---

### 🎬 Using Streamlit App

<details>
<summary><strong>🎯 Start Streamlit</strong></summary>

```bash
streamlit run streamlit_app.py
```

Opens at: **http://localhost:8501**

</details>

<details>
<summary><strong>📸 Streamlit Features</strong></summary>

1. **Upload Image** - Click "Browse files" to select
2. **Capture with Camera** - Use webcam for live photo
3. **Adjust Threshold** - Slider in sidebar
4. **View Predictions** - Results display instantly
5. **Confidence Bar** - Visual progress indicator

</details>

---

## 🧠 Model Details

<details open>
<summary><strong>🔬 Technical Specifications</strong></summary>

| Property             | Value                              |
| -------------------- | ---------------------------------- |
| **Architecture**     | Convolutional Neural Network (CNN) |
| **Input Size**       | 150×150 pixels                     |
| **Color Channels**   | 3 (RGB)                            |
| **Output**           | Binary classification              |
| **Framework**        | TensorFlow 2.15 + Keras            |
| **Model Format**     | .keras (recommended) or .h5        |
| **Prediction Speed** | <500ms per image                   |
| **Accuracy**         | Trained on large cat/dog dataset   |

</details>

<details>
<summary><strong>📊 Classification Details</strong></summary>

```
Output Range: 0.0 to 1.0
├─ 0.0 - 0.5 → Classified as CAT
└─ 0.5 - 1.0 → Classified as DOG

Confidence = |output - 0.5| × 2 × 100%
```

Example:

- Output 0.95 → Dog with 90% confidence
- Output 0.15 → Cat with 70% confidence

</details>

<details>
<summary><strong>🎓 Training Info</strong></summary>

To view training details, open:

- `Cat & Dog Classification using CNN.ipynb`
- `trained_Cat_&_Dog_Classification_using_CNN (1).ipynb`

These notebooks contain:

- Data loading and preprocessing
- Model architecture
- Training history
- Performance metrics
- Evaluation results

</details>

---

## 🐛 Troubleshooting

<details>
<summary><strong>❌ "Module not found" error</strong></summary>

**Solution:**

```bash
# Make sure dependencies are installed
pip install -r requirements.txt

# If still failing, try upgrading pip
pip install --upgrade pip
pip install -r requirements.txt
```

</details>

<details>
<summary><strong>❌ Model file not found</strong></summary>

**Error:** "cat_dog_classifier.keras" not found

**Solution:**

1. Verify file exists in project root
2. Check spelling: `cat_dog_classifier.keras`
3. Or use: `cat_dog_classifier.h5`
4. Edit `app.py` line 17 to change model path

</details>

<details>
<summary><strong>❌ Port already in use (Address already in use)</strong></summary>

**Solution 1: Use different port**

```python
# In app.py, change line:
app.run(port=5001)  # Use 5001 instead of 5000
```

**Solution 2: Kill existing process**

Windows:

```bash
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

macOS/Linux:

```bash
lsof -i :5000
kill -9 <PID>
```

</details>

<details>
<summary><strong>❌ Image upload fails</strong></summary>

**Possible causes:**

| Error               | Solution                  |
| ------------------- | ------------------------- |
| "Invalid file type" | Use PNG, JPG, GIF, or BMP |
| "File too large"    | Max size is 16MB          |
| "Network error"     | Check internet connection |
| "Server error"      | Restart the application   |

</details>

<details>
<summary><strong>❌ Predictions seem wrong</strong></summary>

**Note:** Model performance depends on:

- Image quality and clarity
- Lighting conditions
- Cropping (face should be visible)
- Image resolution

**Tips for better results:**

- Use clear, well-lit photos
- Ensure animal face is visible
- Avoid blurry or distorted images
- Try multiple images to verify

</details>

<details>
<summary><strong>❌ Flask won't start</strong></summary>

**Check:**

1. Python is installed: `python --version`
2. Virtual environment activated
3. Dependencies installed: `pip list`
4. No port conflicts

**Debug:**

```bash
python -c "import flask; print(flask.__version__)"
```

</details>

---

## 🎨 Customization

<details>
<summary><strong>🔧 Change Prediction Threshold</strong></summary>

In `app.py`, modify line ~40:

```python
# Current: 0.5 (50%)
if confidence > 0.5:

# Change to:
if confidence > 0.6:  # Higher = more confident for Dog classification
```

</details>

<details>
<summary><strong>🔧 Change Input Image Size</strong></summary>

In `app.py`, modify the function ~35:

```python
def prepare_image(image_path, target_size=(150, 150)):
    # Change to: target_size=(224, 224) for different size
```

⚠️ Must match model training dimensions!

</details>

<details>
<summary><strong>🔧 Change Port Number</strong></summary>

In `app.py`, modify last line:

```python
app.run(debug=True, host='0.0.0.0', port=5000)
# Change 5000 to your preferred port
```

</details>

<details>
<summary><strong>🔧 Change Upload Folder</strong></summary>

In `app.py`, modify line ~14:

```python
UPLOAD_FOLDER = 'uploads'  # Change to 'temp' or other path
```

</details>

---

## 🤝 Contributing

<details>
<summary><strong>📝 How to Contribute</strong></summary>

1. Fork the repository
2. Create feature branch: `git checkout -b feature/improvement`
3. Make your changes
4. Test thoroughly
5. Commit: `git commit -m "Add improvement"`
6. Push: `git push origin feature/improvement`
7. Create Pull Request

</details>

<details>
<summary><strong>🐛 Bug Reports</strong></summary>

Found a bug? Please:

1. Check if already reported
2. Include error message
3. Share system info (OS, Python version)
4. Attach screenshot if applicable
5. Open GitHub issue with details

</details>

---

## 📜 License & Credits

<details>
<summary><strong>📄 License</strong></summary>

This project is open source and available under the MIT License.

</details>

<details>
<summary><strong>👤 Author</strong></summary>

Created by: **itsluckysharma01**

GitHub: [https://github.com/itsluckysharma01](https://github.com/itsluckysharma01)

</details>

---

## 🚀 What's Next?

- [ ] Deploy to cloud (Heroku, AWS, Google Cloud)
- [ ] Add confidence threshold slider
- [ ] Support batch processing
- [ ] Export results to CSV
- [ ] Model performance metrics dashboard
- [ ] Multi-model comparison

---

## 📞 Support

<details>
<summary><strong>💬 Get Help</strong></summary>

1. **Check Troubleshooting** - Most issues covered above
2. **Read Documentation** - FLASK_APP_GUIDE.md for details
3. **Review Notebooks** - See model training in Jupyter files
4. **Open Issue** - GitHub issues for bugs/features

</details>

---

<div align="center">

### ⭐ Found it helpful? Please star the repository!

**Happy classifying! 🐱🐶**

Last Updated: April 11, 2026

</div>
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
