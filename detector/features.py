
import ipaddress
import re
from urllib.parse import urlparse

import tldextract


def extract_url_features(url):
    """
    Extract URL-based features from a URL.
    """

    parsed = urlparse(url)
    extracted = tldextract.extract(url)

    suffix = extracted.suffix
    full_domain = extracted.fqdn

    url_length = len(url)
    domain_length = len(full_domain)

    try:
        ipaddress.ip_address(parsed.hostname or "")
        is_domain_ip = 1
    except ValueError:
        is_domain_ip = 0

    tld_length = len(suffix)
    no_of_subdomain = len(extracted.subdomain.split(".")) if extracted.subdomain else 0

    obfuscated_chars = re.findall(r"%[0-9a-fA-F]{2}", url)
    no_of_obfuscated_char = len(obfuscated_chars)

    has_obfuscation = 1 if no_of_obfuscated_char > 0 else 0
    obfuscation_ratio = (
        no_of_obfuscated_char / url_length if url_length else 0
    )

    no_of_letters = sum(c.isalpha() for c in url)
    letter_ratio = no_of_letters / url_length if url_length else 0

    no_of_digits = sum(c.isdigit() for c in url)
    digit_ratio = no_of_digits / url_length if url_length else 0

    no_of_equals = url.count("=")
    no_of_qmark = url.count("?")
    no_of_ampersand = url.count("&")

    special_chars = sum(
        not c.isalnum() for c in url
    )

    special_char_ratio = (
        special_chars / url_length if url_length else 0
    )

    is_https = 1 if parsed.scheme.lower() == "https" else 0

    return {
        "URLLength": url_length,
        "DomainLength": domain_length,
        "IsDomainIP": is_domain_ip,
        "TLDLength": tld_length,
        "NoOfSubDomain": no_of_subdomain,
        "HasObfuscation": has_obfuscation,
        "NoOfObfuscatedChar": no_of_obfuscated_char,
        "ObfuscationRatio": obfuscation_ratio,
        "NoOfLettersInURL": no_of_letters,
        "LetterRatioInURL": letter_ratio,
        "NoOfDegitsInURL": no_of_digits,
        "DegitRatioInURL": digit_ratio,
        "NoOfEqualsInURL": no_of_equals,
        "NoOfQMarkInURL": no_of_qmark,
        "NoOfAmpersandInURL": no_of_ampersand,
        "NoOfOtherSpecialCharsInURL": special_chars,
        "SpacialCharRatioInURL": special_char_ratio,
        "IsHTTPS": is_https,
    }
