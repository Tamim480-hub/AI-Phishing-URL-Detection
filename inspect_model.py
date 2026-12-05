
from detector.ml_model import model, feature_names

importance = model.feature_importances_

ranked_features = sorted(
    zip(feature_names, importance),
    key=lambda item: item[1],
    reverse=True
)

print("=" * 50)
print("FEATURE IMPORTANCE ANALYSIS")
print("=" * 50)

for name, score in ranked_features:
    print(f"{name:30s} : {score:.4f}")

print("=" * 50)
