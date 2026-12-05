
from detector.ml_model import predict_url

test_urls = [
    "http://127.0.0.1:8000/",
    "https://www.google.com",
    "https://www.google.com/search?q=chatgpt",
    "https://www.wikipedia.org/wiki/Cybersecurity",
    "https://github.com/user/repository",
    "http://secure-login-verify-example.com"
]

print("=" * 65)
print("AI PHISHING URL DETECTOR - MODEL TEST")
print("=" * 65)

for url in test_urls:

    try:
        result = predict_url(url)

        print("\nURL:", result["url"])
        print("Prediction:", result["result"])
        print("Confidence:", result["confidence"], "%")
        print(
            "Phishing Probability:",
            result["phishing_probability"], "%"
        )
        print(
            "Legitimate Probability:",
            result["legitimate_probability"], "%"
        )

    except Exception as e:
        print("\nURL:", url)
        print("Error:", str(e))

print("\n" + "=" * 65)
