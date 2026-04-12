#!/usr/bin/env python
"""
Quick start script for Flask Cat & Dog Classifier
Run this to install dependencies and start the web server
"""

import subprocess
import sys
import os

def main():
    print("\n" + "="*50)
    print("Flask Cat & Dog Classifier")
    print("="*50 + "\n")
    
    # Check Python version
    if sys.version_info < (3, 7):
        print("ERROR: Python 3.7+ required")
        sys.exit(1)
    
    print(f"Python {sys.version.split()[0]} detected ✓\n")
    
    # Install dependencies
    print("Installing/updating dependencies...")
    print("-" * 50)
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
    except subprocess.CalledProcessError as e:
        print(f"ERROR: Failed to install dependencies: {e}")
        sys.exit(1)
    
    print("\n" + "-" * 50)
    print("Dependencies installed successfully! ✓\n")
    
    # Check if model file exists
    if not os.path.exists("cat_dog_classifier.keras") and not os.path.exists("cat_dog_classifier.h5"):
        print("WARNING: Model file not found!")
        print("Please ensure 'cat_dog_classifier.keras' or 'cat_dog_classifier.h5' exists")
        print()
    
    # Start the Flask app
    print("="*50)
    print("Starting Flask application...")
    print("="*50)
    print("\n🌐 Open your browser and go to:")
    print("   http://localhost:5000")
    print("\n📌 Press Ctrl+C to stop the server\n")
    
    try:
        subprocess.call([sys.executable, "app.py"])
    except KeyboardInterrupt:
        print("\n\nServer stopped.")
        sys.exit(0)

if __name__ == "__main__":
    main()
