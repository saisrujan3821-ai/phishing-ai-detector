import requests

def real_ai_analysis(email):
    url = "http://localhost:1234/v1/chat/completions"

    data = {
        "model": "mistral-7b-v0.1",
        "messages": [
            {
                "role": "user",
                "content": f"""
You are a cybersecurity expert.
Classify this email as PHISHING or SAFE.
Be strict and short.

Email:
{email}
"""
            }
        ],
        "temperature": 0.3
    }

    response = requests.post(url, json=data)

    result = response.json()

    return result["choices"][0]["message"]["content"]