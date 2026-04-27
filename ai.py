import requests

def ai_result(email):
    url = "http://localhost:1234/v1/chat/completions"

    data = {
        "model": "mistral-7b-v0.1",
        "messages": [
            {
                "role": "user",
                "content": f"""
You are a cybersecurity classifier.

Analyze ONLY this email.

Return ONLY in this format:
Label: PHISHING or SAFE
Confidence: 0.00 to 1.00

Email:
{email}
"""
            }
        ],
        "temperature": 0.2
    }

    response = requests.post(url, json=data)
    result = response.json()

    return result["choices"][0]["message"]["content"]