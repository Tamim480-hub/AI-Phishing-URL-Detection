import traceback
import ipaddress
import requests
from urllib.parse import urlparse

from django.contrib import messages
from django.core.exceptions import ValidationError
from django.core.validators import URLValidator
from django.shortcuts import render

from .ml_model import predict_url
from .models import ScanHistory


# ১. বিশ্বস্ত ডোমেইনসমূহের লিস্ট (হোয়াইটলিস্ট)
def is_trusted_domain(url):
    trusted_domains = [
        'chatgpt.com', 'openai.com', 'facebook.com', 'l.facebook.com', 'fb.watch',
        'google.com', 'youtube.com', 'twitter.com', 'x.com', 'linkedin.com',
        'instagram.com', 'github.com', 'microsoft.com', 'apple.com',
        'wikipedia.org', 'amazon.com', 'deepseek.com', 'yahoo.com', 'reddit.com'
    ]
    host = urlparse(url).hostname or ""
    # হোস্টনেম যদি ট্রাস্টেড ডোমেইন দিয়ে শেষ হয়
    return any(host == domain or host.endswith("." + domain) for domain in trusted_domains)


def is_local_url(url):
    """চেক করে URL টি লোকালহোস্ট বা প্রাইভেট আইপি কিনা"""
    host = urlparse(url).hostname or ""
    if host in ("localhost", "127.0.0.1", "0.0.0.0", "::1"):
        return True
    try:
        ip = ipaddress.ip_address(host)
        return ip.is_private or ip.is_loopback
    except ValueError:
        return False


def is_site_live(url):
    """স্মার্ট চেক: সাইটটি আসলেই লাইভ কি না তা দেখার জন্য"""
    try:
        response = requests.get(url, timeout=3, headers={'User-Agent': 'Mozilla/5.0'})
        # ৪০৩ (Forbidden) বা ২০০ (OK) মানেই সাইটটি অস্তিত্বশীল
        if response.status_code in [200, 403]:
            return True
    except Exception:
        pass
    return False


def has_suspicious_structure(url):
    """চেক করে URL-এর ভেতরে কোনো লুকানো বা ওভারল্যাপিং লিঙ্ক আছে কিনা"""
    if url.count("http://") > 1 or url.count("https://") > 1:
        return True
    parsed = urlparse(url)
    if "@" in parsed.netloc:
        return True
    return False


def history(request):
    scans = ScanHistory.objects.all().order_by('-id')[:50]
    return render(request, 'detector/history.html', {'scans': scans})


def home(request):
    result = None
    scanned_url = ""
    confidence = None

    if request.method == "POST":
        scanned_url = request.POST.get("url", "").strip()

        # ধাপ ১: লোকালহোস্ট চেক
        if is_local_url(scanned_url):
            messages.warning(request, "Local/Development URL detected. Model skipped.")
            return render(request, "detector/home.html", {
                "result": "Local URL (Skipped)",
                "scanned_url": scanned_url,
                "confidence": "N/A",
            })

        try:
            # ধাপ ২: URL ভ্যালিডেশন
            validator = URLValidator()
            validator(scanned_url)

            # ধাপ ৩: ট্রাস্টেড ডোমেইন চেক (Whitelist)
            if is_trusted_domain(scanned_url):
                result = "Legitimate (Trusted Domain)"
                confidence = 99.9
            # ধাপ ৪: সন্দেহজনক স্ট্রাকচার চেক
            elif has_suspicious_structure(scanned_url):
                result = "Phishing (Suspicious URL Structure)"
                confidence = 100.0
            else:
                # ধাপ ৫: মডেল প্রেডিকশন
                prediction = predict_url(scanned_url)
                result = prediction.get("result")
                confidence = prediction.get("confidence")

                # ধাপ ৬: স্মার্ট ফলব্যাক লজিক
                if result == "Phishing":
                    if is_site_live(scanned_url):
                        result = "Legitimate (Verified)"
                        confidence = 95.0

            # ধাপ ৭: ডেটাবেসে সেভ
            ScanHistory.objects.create(
                url=scanned_url, result=result, confidence=confidence
            )

        except ValidationError:
            messages.error(request, "Please enter a valid URL.")
        except Exception:
            print("\n========== FULL URL SCAN ERROR ==========")
            traceback.print_exc()
            print("==========================================\n")
            messages.error(request, "URL analysis failed. Please check the terminal.")

    return render(request, "detector/home.html", {
        "result": result,
        "scanned_url": scanned_url,
        "confidence": confidence,
    })