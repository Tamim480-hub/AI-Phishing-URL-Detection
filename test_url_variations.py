from detector.ml_model import predict_url

test_urls = [
    "https://www.google.com",
    "https://www.google.com/search",
    "https://www.google.com/search?q=chatgpt",
    "https://www.google.com/search?q=chatgpt&oq=chatgpt",
    "http://www.google.com",
    "https://www.wikipedia.org",
]

print("=" * 65)
print("URL VARIATION TEST")
print("=" * 65)

for url in test_urls:
    prediction = predict_url(url)

    print("\nURL:", url)
    print("Result:", prediction["result"])
    print("Confidence:", prediction["confidence"], "%")

print("\n" + "=" * 65)