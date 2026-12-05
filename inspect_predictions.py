
from detector.features import extract_url_features
from detector.ml_model import model, feature_names
import pandas as pd

test_urls = [
    "https://www.google.com",
    "https://www.google.com/search",
    "https://www.google.com/search?q=chatgpt",
    "http://www.google.com",
]

print("=" * 60)
print("DETAILED PREDICTION ANALYSIS")
print("=" * 60)

for url in test_urls:
    features = extract_url_features(url)

    input_data = pd.DataFrame(
        [[features[name] for name in feature_names]],
        columns=feature_names
    )

    probabilities = model.predict_proba(input_data)[0]

    phishing_probability = probabilities[
        list(model.classes_).index(0)
    ]

    legitimate_probability = probabilities[
        list(model.classes_).index(1)
    ]

    print("\nURL:", url)
    print(f"Phishing Probability: {phishing_probability * 100:.2f}%")
    print(f"Legitimate Probability: {legitimate_probability * 100:.2f}%")
