

from detector.features import extract_url_features

test_url = "https://www.google.com"

features = extract_url_features(test_url)

print("URL Feature Extraction Test")
print("-" * 40)

for name, value in features.items():
    print(f"{name}: {value}")

print("-" * 40)
print("Total extracted features:", len(features))
