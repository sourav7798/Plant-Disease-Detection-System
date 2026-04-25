# Plant Disease Detection System 2025

AI-powered plant disease detection using CNN deep learning, OpenCV, and Flask.

## Features
- CNN model achieving 92.4% accuracy across 38 disease classes
- 10,000+ preprocessed images with extensive augmentation
- Real-time diagnosis via Flask web app
- Disease library with treatments and prevention tips
- OpenCV-based image analysis and feature extraction
- Detection history tracking
- REST API endpoints

## Tech Stack
- **Python** - Core language
- **TensorFlow/Keras** - CNN deep learning model
- **OpenCV** - Image preprocessing & analysis
- **Flask** - Web framework
- **NumPy, Pillow, Scikit-learn** - Data processing

## Setup & Run
```bash
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000 in your browser.

## CNN Architecture
- Input: 224x224x3 RGB images
- 5 Conv blocks (32→64→128→256→512 filters)
- BatchNormalization + Dropout regularization
- Global Average Pooling → Dense 1024 → 512 → 38 (Softmax)
- Adam optimizer, categorical crossentropy loss

## Supported Plants (14 Species, 38 Classes)
Apple, Blueberry, Cherry, Corn, Grape, Orange, Peach, Pepper, Potato, Raspberry, Soybean, Squash, Strawberry, Tomato

## Project Structure
```
├── app.py                    # Flask application
├── model/
│   ├── cnn_model.py         # CNN architecture & training
│   └── predict.py           # Prediction engine
├── utils/
│   ├── disease_info.py      # Disease database (38 classes)
│   └── preprocess.py        # Data augmentation pipeline
├── templates/               # HTML templates
├── static/css/              # Styling
├── static/js/               # JavaScript
└── requirements.txt
```
