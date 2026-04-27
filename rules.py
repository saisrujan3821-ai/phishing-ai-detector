def rule_score(email):
    score = 0
    email = email.lower()

    if "urgent" in email:
        score += 20

    if "immediately" in email:
        score += 20

    if "verify" in email:
        score += 20

    if "login" in email:
        score += 15

    if "http" in email:
        score += 25

    return min(score, 100)