import re

email = input("Enter email text:\n")

keywords = ["urgent", "verify", "suspended", "click here", "password"]

score = 0
reasons = []

# Keyword check
for word in keywords:
    if word in email.lower():
        score += 10
        reasons.append(f"Keyword: {word}")

# Link detection
urls = re.findall(r'https?://[^\s]+', email)

for url in urls:
    if "bit.ly" in url or "tinyurl" in url:
        score += 40
        reasons.append(f"Shortened link: {url}")
    elif not any(trusted in url for trusted in ["google.com", "amazon.in", "microsoft.com"]):
        score += 35
        reasons.append(f"Unknown domain: {url}")

# AI function
def ai_analysis(email):
    suspicious_phrases = [
        "unusual activity",
        "verify your account",
        "update your information",
        "login to continue",
        "review your account",
        "account activity",
        "security alert"
    ]

    ai_score = 0
    ai_reasons = []
    seen_phrases = set()

    for phrase in suspicious_phrases:
        if phrase.lower() in email.lower():
            if phrase not in seen_phrases:
                ai_score += 20
                ai_reasons.append(f"AI flag: {phrase}")
                seen_phrases.add(phrase)

    if "account" in email.lower() and "review" in email.lower():
        if not any("review your account" in r for r in ai_reasons):
            ai_score += 15
            ai_reasons.append("AI pattern: account + review")

    return ai_score, ai_reasons
    import requests

def real_ai_analysis(email):
    url = "http://localhost:1234/v1/chat/completions"

    prompt = f"""
    Analyze the following email and decide if it is phishing or safe.
    Give a short reason.

    Email:
    {email}
    """

    data = {
        "model": "local-model",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.3
    }

    response = requests.post(url, json=data)
    result = response.json()

    ai_text = result["choices"][0]["message"]["content"]

    return ai_text
    print("\n--- AI ANALYSIS ---")
ai_result = real_ai_analysis(email)
print(ai_result)

# Apply AI
ai_score, ai_reasons = ai_analysis(email)
score += min(ai_score, 40)
reasons.extend(ai_reasons)

# Cap score
score = min(score, 100)

print("\n--- RESULT ---")

if score >= 40:
    print("⚠️ PHISHING DETECTED")
else:
    print("SAFE EMAIL")

print(f"Risk Score: {score}%")

print("Reasons:")
for r in reasons:
    print("-", r)