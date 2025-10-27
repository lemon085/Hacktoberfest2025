# password_strength_checker.py

import re

def check_password_strength(password: str) -> str:
    """
    Analyzes password strength and returns a human-readable message.
    Criteria: 
      - At least 8 characters
      - Contains uppercase & lowercase
      - Contains number
      - Contains special character
    """
    if len(password) < 8:
        return "❌ Too short! Use at least 8 characters."
    if not re.search(r"[a-z]", password):
        return "❌ Add a lowercase letter (e.g., a-z)."
    if not re.search(r"[A-Z]", password):
        return "❌ Add an uppercase letter (e.g., A-Z)."
    if not re.search(r"[0-9]", password):
        return "❌ Add a number (e.g., 0-9)."
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return "❌ Add a special character (e.g., !, @, #)."
    return "✅ Strong password! Great job."

if __name__ == "__main__":
    user_pass = input("Enter your password: ")
    print(check_password_strength(user_pass))
