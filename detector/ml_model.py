import joblib
import pandas as pd

from pathlib import Path
from urllib.parse import urlparse
from ipaddress import ip_address

from detector.features import extract_url_features


# ==========================================
# PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "models"

MODEL_PATH = MODEL_DIR / "phishing_url_model.pkl"
FEATURES_PATH = MODEL_DIR / "url_features.pkl"


# ==========================================
# LOAD TRAINED MODEL
# ==========================================

if not MODEL_PATH.exists():
    raise FileNotFoundError(
        f"Model file not found: {MODEL_PATH}"
    )

if not FEATURES_PATH.exists():
    raise FileNotFoundError(
        f"Feature file not found: {FEATURES_PATH}"
    )

model = joblib.load(MODEL_PATH)
feature_names = joblib.load(FEATURES_PATH)


# ==========================================
# MODEL VALIDATION
# ==========================================

if not hasattr(model, "predict_proba"):
    raise TypeError("Loaded model does not support predict_proba().")

if list(model.classes_) != [0, 1]:
    raise ValueError(
        f"Unexpected model classes: {model.classes_}. Expected [0, 1]."
    )

if len(feature_names) != model.n_features_in_:
    raise ValueError(
        "Feature count mismatch! "
        f"Model expects {model.n_features_in_}, "
        f"but feature file contains {len(feature_names)}."
    )


# ==========================================
# URL PREDICTION
# ==========================================

def predict_url(url):

    if not isinstance(url, str) or not url.strip():
        raise ValueError("Please provide a valid URL.")

    url = url.strip()

    # Validate URL format
    parsed = urlparse(url)

    if parsed.scheme.lower() not in ("http", "https"):
        raise ValueError("URL must start with http:// or https://")

    if not parsed.hostname:
        raise ValueError("Invalid URL: hostname is missing.")

    try:
        parsed.port
    except ValueError:
        raise ValueError("Invalid URL port.")

    # Extract URL features
    try:
        url_feature_dict = extract_url_features(url)
    except Exception as e:
        raise ValueError(f"Failed to extract features: {e}")

    if not isinstance(url_feature_dict, dict):
        raise TypeError(
            "Feature extractor must return a dictionary."
        )

    # Check required features and fill missing with 0 (Safe Fallback)
    missing_features = [
        name for name in feature_names
        if name not in url_feature_dict
    ]

    # যদি কোনো ফিচার মিসিং থাকে, তবে সেটাকে 0 ধরে নেওয়া হচ্ছে (যাতে ক্র্যাশ না করে)
    for missing in missing_features:
        url_feature_dict[missing] = 0

    # Arrange features in exact training order
    feature_values = [
        url_feature_dict[name]
        for name in feature_names
    ]

    input_data = pd.DataFrame(
        [feature_values],
        columns=feature_names
    )

    # Prediction
    prediction = int(model.predict(input_data)[0])
    probabilities = model.predict_proba(input_data)[0]

    # Model classes: 0 = Phishing, 1 = Legitimate
    phishing_index = list(model.classes_).index(0)
    legitimate_index = list(model.classes_).index(1)

    phishing_probability = float(probabilities[phishing_index]) * 100
    legitimate_probability = float(probabilities[legitimate_index]) * 100

    # Map prediction
    result = "Phishing" if prediction == 0 else "Legitimate"

    confidence = (
        phishing_probability
        if prediction == 0
        else legitimate_probability
    )

    return {
        "url": url,
        "result": result,
        "confidence": round(confidence, 2),
        "phishing_probability": round(phishing_probability, 2),
        "legitimate_probability": round(legitimate_probability, 2),
    }