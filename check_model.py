
import joblib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
MODEL_DIR = BASE_DIR / "models"

model_path = MODEL_DIR / "phishing_url_model.pkl"
features_path = MODEL_DIR / "url_features.pkl"

# Check files
print("Checking model files...")

if not model_path.exists():
    raise FileNotFoundError("phishing_url_model.pkl not found!")

if not features_path.exists():
    raise FileNotFoundError("url_features.pkl not found!")

# Load model and features
model = joblib.load(model_path)
features = joblib.load(features_path)

print("\nModel loaded successfully!")
print("Model type:", type(model).__name__)

print("\nFeature count:", len(features))
print("Expected model features:", model.n_features_in_)

print("\nFeature list:")
for index, feature in enumerate(features, start=1):
    print(f"{index}. {feature}")

# Verify feature count
if len(features) == model.n_features_in_:
    print("\nSUCCESS: Feature count matches!")
else:
    print("\nERROR: Feature count does not match!")
