# Flask Web Application for Cat & Dog Classification

This Flask application provides a web-based interface to classify images as either cats or dogs using a pre-trained convolutional neural network.

## Project Structure

```
├── app.py                          # Flask application
├── cat_dog_classifier.keras        # Pre-trained model
├── requirements.txt                # Python dependencies
├── templates/
│   └── index.html                  # Web interface
└── uploads/                        # Temporary image storage (auto-created)
```

## Setup & Installation

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Flask Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## Features

✨ **Interactive Web Interface**

- Drag & drop or click to upload images
- Real-time image preview
- Instant predictions with confidence scores
- Beautiful, responsive UI

🎯 **Model Capabilities**

- Classifies images as Cat or Dog
- Shows confidence percentage
- Supports multiple image formats (PNG, JPG, JPEG, GIF, BMP)
- Maximum file size: 16MB

## Usage

1. Open your browser and navigate to `http://localhost:5000`
2. Upload an image by:
   - Clicking the upload area to browse files
   - Dragging and dropping an image onto the area
3. Click the "Predict" button to classify the image
4. View the prediction result with confidence percentage
5. Click "Predict Another" to classify another image

## API Endpoints

### GET `/`

Returns the main web interface (HTML)

### POST `/predict`

**Request:**

- Multipart form with image file under key `file`

**Response:**

```json
{
  "success": true,
  "prediction": "Cat",
  "confidence": 95.67,
  "image": "data:image/jpeg;base64,..."
}
```

### GET `/health`

Returns application and model health status

```json
{
  "status": "ok",
  "model_status": "loaded"
}
```

## Model Details

- **Input Size:** 150×150 pixels
- **Model Type:** Convolutional Neural Network (CNN)
- **Output:** Binary classification (Cat: 0-0.5, Dog: 0.5-1.0)
- **Framework:** TensorFlow/Keras

## Troubleshooting

**Model not loading?**

- Ensure `cat_dog_classifier.keras` exists in the project root
- Check that TensorFlow and Keras are properly installed

**Port already in use?**

- Edit the port number in `app.py`: `app.run(port=5001)`

**Upload fails?**

- Check file format (must be image: PNG, JPG, GIF, BMP)
- Ensure file size is under 16MB

**Predictions seem off?**

- The model was trained on a specific dataset; results may vary
- Ensure images are clear and well-lit for best results

## Customization

### Change Prediction Threshold

Edit line in `app.py`:

```python
if confidence > 0.5:  # Adjust this value (0-1)
```

### Change Model Path

Edit line in `app.py`:

```python
MODEL_PATH = 'cat_dog_classifier.keras'  # or 'cat_dog_classifier.h5'
```

### Change Input Image Size

Edit line in `app.py`:

```python
def prepare_image(image_path, target_size=(150, 150)):  # Modify dimensions
```

### Change Port and Host

Edit line in `app.py`:

```python
app.run(debug=True, host='0.0.0.0', port=5000)  # Change port/host
```

## Performance Tips

- Use GPU acceleration if available (requires GPU and CUDA setup)
- Optimize images before upload (reduced file sizes)
- Close other applications to free up system resources

## Security Notes

- File uploads are limited to 16MB
- Uploaded files are deleted after prediction
- Only image files are accepted
- Input validation is performed on file types

## Future Enhancements

- Add batch image processing
- Export prediction results (CSV/JSON)
- Model accuracy statistics
- Usage analytics
- Multiple model support
- Mobile app version

## Support

For issues or feature requests, refer to the main project documentation.

---

**Created:** 2026
**Last Updated:** April 11, 2026
