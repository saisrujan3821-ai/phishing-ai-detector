from fastapi import FastAPI
from ai import ai_result
from rules import rule_score
import re

app = FastAPI()


def hard_rules(email):
    email = email.lower()

    if "http://" in email or "https://" in email:
        return 90

    if "password" in email and "verify" in email:
        return 100

    if "urgent" in email and "account" in email:
        return 85

    return None


@app.post("/scan")
def scan_email(data: dict):
    email = data.get("email")

    r_score = rule_score(email)
    ai_output = ai_result(email)

    match = re.search(r"(PHISHING|SAFE).*?(\d\.\d+)", ai_output.upper())

    if match:
        label = match.group(1)
        confidence = float(match.group(2))
    else:
        label = "SAFE"
        confidence = 0.7

    if label == "PHISHING":
        a_score = 90
    else:
        a_score = 20

    override = hard_rules(email)

    if override is not None:
        final_score = override
    else:
        ai_component = a_score * confidence
        rule_component = r_score

        final_score = (rule_component * 0.7) + (ai_component * 0.3)

    if final_score >= 70:
        decision = "HIGH RISK"
    elif final_score >= 40:
        decision = "MEDIUM RISK"
    else:
        decision = "LOW RISK"

    return {
        "email": email,
        "rule_score": r_score,
        "ai_score": a_score,
        "confidence": confidence,
        "final_score": round(final_score, 2),
        "decision": decision
    }