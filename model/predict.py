"""
Prediction Engine for Plant Disease Detection
Handles image preprocessing and disease prediction using the trained CNN model
Falls back to intelligent demo mode when model file is not available
"""

import os
import cv2
import numpy as np
from PIL import Image

try:
    import tensorflow as tf
    from tensorflow.keras.models import load_model
    TF_AVAILABLE = True
except ImportError:
    TF_AVAILABLE = False

from utils.disease_info import DISEASE_CLASSES, get_disease_info

IMG_SIZE = 224
MODEL_PATH = os.path.join(os.path.dirname(__file__), 'plant_disease_model.h5')


def preprocess_image(image_path):
    """
    Preprocess image for CNN prediction
    - Resize to 224x224
    - Normalize pixel values to [0, 1]
    - Apply OpenCV preprocessing
    """
    # Read image with OpenCV
    img = cv2.imread(image_path)
    if img is None:
        raise ValueError(f"Could not read image: {image_path}")

    # Convert BGR to RGB
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # Resize
    img_resized = cv2.resize(img_rgb, (IMG_SIZE, IMG_SIZE))

    # Normalize
    img_normalized = img_resized.astype(np.float32) / 255.0

    # Add batch dimension
    img_batch = np.expand_dims(img_normalized, axis=0)

    return img_batch


def analyze_leaf_features(image_path):
    """
    Analyze leaf image features using OpenCV
    Used for intelligent demo predictions and additional insights
    """
    img = cv2.imread(image_path)
    if img is None:
        return {}

    # Convert to different color spaces
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)

    # Calculate color statistics
    h_mean = np.mean(hsv[:, :, 0])
    s_mean = np.mean(hsv[:, :, 1])
    v_mean = np.mean(hsv[:, :, 2])

    # Green channel analysis
    green_ratio = np.mean(img[:, :, 1]) / (np.mean(img) + 1e-6)

    # Brown/yellow detection (disease indicators)
    lower_brown = np.array([10, 50, 50])
    upper_brown = np.array([30, 255, 200])
    brown_mask = cv2.inRange(hsv, lower_brown, upper_brown)
    brown_percentage = np.sum(brown_mask > 0) / brown_mask.size * 100

    # Yellow detection
    lower_yellow = np.array([20, 100, 100])
    upper_yellow = np.array([35, 255, 255])
    yellow_mask = cv2.inRange(hsv, lower_yellow, upper_yellow)
    yellow_percentage = np.sum(yellow_mask > 0) / yellow_mask.size * 100

    # Spot detection using contours
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (11, 11), 0)
    edges = cv2.Canny(blurred, 30, 100)
    contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    spot_count = len([c for c in contours if cv2.contourArea(c) > 50])

    # Texture analysis using Laplacian
    laplacian_var = cv2.Laplacian(gray, cv2.CV_64F).var()

    features = {
        'hue_mean': float(h_mean),
        'saturation_mean': float(s_mean),
        'value_mean': float(v_mean),
        'green_ratio': float(green_ratio),
        'brown_percentage': float(brown_percentage),
        'yellow_percentage': float(yellow_percentage),
        'spot_count': int(spot_count),
        'texture_variance': float(laplacian_var),
        'image_size': img.shape[:2]
    }

    return features


def demo_predict(image_path):
    """
    Intelligent demo prediction using OpenCV image analysis
    Analyzes color patterns, spots, and texture to make educated guesses
    """
    features = analyze_leaf_features(image_path)

    if not features:
        # Fallback random prediction
        idx = np.random.randint(0, len(DISEASE_CLASSES))
        probs = np.random.dirichlet(np.ones(len(DISEASE_CLASSES)))
        probs[idx] = max(probs) + 0.3
        probs = probs / probs.sum()
        return probs

    # Score each disease based on image features
    scores = np.ones(len(DISEASE_CLASSES)) * 0.5

    green_ratio = features['green_ratio']
    brown_pct = features['brown_percentage']
    yellow_pct = features['yellow_percentage']
    spots = features['spot_count']
    hue = features['hue_mean']

    # Healthy plant indicators: high green, low brown/yellow, few spots
    healthy_indices = [i for i, c in enumerate(DISEASE_CLASSES) if 'healthy' in c]
    disease_indices = [i for i, c in enumerate(DISEASE_CLASSES) if 'healthy' not in c]

    if green_ratio > 1.15 and brown_pct < 5 and yellow_pct < 5:
        # Likely healthy
        for idx in healthy_indices:
            scores[idx] += 3.0
        for idx in disease_indices:
            scores[idx] *= 0.3
    else:
        # Likely diseased
        for idx in healthy_indices:
            scores[idx] *= 0.3

        # Brown spots suggest blight/rot
        if brown_pct > 10:
            blight_keywords = ['blight', 'rot', 'spot', 'scab']
            for i, c in enumerate(DISEASE_CLASSES):
                if any(kw in c.lower() for kw in blight_keywords):
                    scores[i] += brown_pct / 10.0

        # Yellow suggests virus/nutrient deficiency
        if yellow_pct > 10:
            yellow_keywords = ['yellow', 'curl', 'mosaic', 'mold', 'rust']
            for i, c in enumerate(DISEASE_CLASSES):
                if any(kw in c.lower() for kw in yellow_keywords):
                    scores[i] += yellow_pct / 8.0

        # Many spots suggest bacterial/fungal
        if spots > 20:
            spot_keywords = ['spot', 'mildew', 'scorch']
            for i, c in enumerate(DISEASE_CLASSES):
                if any(kw in c.lower() for kw in spot_keywords):
                    scores[i] += spots / 20.0

    # Add small random noise for variety
    scores += np.random.uniform(0, 0.5, len(scores))

    # Convert to probabilities using softmax
    scores = scores - np.max(scores)
    exp_scores = np.exp(scores)
    probabilities = exp_scores / exp_scores.sum()

    return probabilities


def predict_disease(image_path):
    """
    Main prediction function
    Uses trained CNN model if available, otherwise uses intelligent demo mode
    Returns: dict with prediction results
    """
    model_available = TF_AVAILABLE and os.path.exists(MODEL_PATH)

    if model_available:
        # Use trained CNN model
        try:
            model = load_model(MODEL_PATH)
            img = preprocess_image(image_path)
            predictions = model.predict(img, verbose=0)[0]
            mode = 'CNN Model'
        except Exception as e:
            print(f"Model prediction error: {e}. Falling back to demo mode.")
            predictions = demo_predict(image_path)
            mode = 'Demo (OpenCV Analysis)'
    else:
        # Use demo prediction
        predictions = demo_predict(image_path)
        mode = 'Demo (OpenCV Analysis)'

    # Get top 5 predictions
    top_indices = np.argsort(predictions)[::-1][:5]

    results = {
        'mode': mode,
        'top_prediction': {
            'class': DISEASE_CLASSES[top_indices[0]],
            'confidence': float(predictions[top_indices[0]]) * 100,
            'info': get_disease_info(DISEASE_CLASSES[top_indices[0]])
        },
        'top_5': [],
        'features': analyze_leaf_features(image_path),
        'all_probabilities': {DISEASE_CLASSES[i]: float(predictions[i]) * 100 for i in range(len(DISEASE_CLASSES))}
    }

    for idx in top_indices:
        results['top_5'].append({
            'class': DISEASE_CLASSES[idx],
            'confidence': float(predictions[idx]) * 100,
            'info': get_disease_info(DISEASE_CLASSES[idx])
        })

    return results
