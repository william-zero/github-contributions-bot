"""
password_strength_philosopher.py
Rates password strength but also questions your life choices.
"""

import re

def evaluate_password(password: str) -> dict:
    score = 0
    critiques = []
    existential_notes = []

    if len(password) >= 8:
        score += 1
    else:
        critiques.append("Too short. Much like your attention span reading these requirements.")

    if re.search(r'[A-Z]', password):
        score += 1
    else:
        critiques.append("No uppercase. The shift key is right there. It's not asking much.")

    if re.search(r'\d', password):
        score += 1
    else:
        critiques.append("No numbers. Very poetic, but hackers don't appreciate poetry.")

    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        score += 1
    else:
        critiques.append("No special characters. Living dangerously, aren't we?")

    if 'password' in password.lower():
        score -= 2
        existential_notes.append("You put 'password' in your password. The hackers thank you.")

    if 'qwerty' in password.lower():
        score -= 1
        existential_notes.append("'qwerty' detected. Were you just slapping the keyboard?")

    ratings = {0: "Terrible", 1: "Bad", 2: "Mediocre", 3: "Okay", 4: "Good", 5: "Excellent"}
    rating = ratings.get(max(0, score), "Somehow Worse Than Terrible")

    return {
        "score": max(0, score),
        "rating": rating,
        "critiques": critiques,
        "existential_notes": existential_notes,
    }


if __name__ == "__main__":
    test_passwords = ["abc", "password123", "P@ssw0rd!", "correcthorsebatterystaple!", "qwerty2024"]
    for pwd in test_passwords:
        result = evaluate_password(pwd)
        print(f"\n'{pwd}' → {result['rating']} (score: {result['score']})")
        for c in result['critiques']:
            print(f"  ⚠ {c}")
        for e in result['existential_notes']:
            print(f"  🤔 {e}")
