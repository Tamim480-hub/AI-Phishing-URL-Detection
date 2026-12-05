
from detector.features import extract_url_features
from detector.ml_model import predict_url

url = "https://www.google.com"

features = extract_url_features(url)

result = predict_url(features)

print("URL:", url)
print("Prediction:", result["result"])
print("Confidence:", result["confidence"], "%")
