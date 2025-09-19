import re

def check_password_strength(password):
    strength = 0
    remarks = ""

    # Length check
    if len(password) >= 8:
        strength += 1
    else:
        remarks += "- Password should be at least 8 characters long.\n"

    # Uppercase and lowercase
    if re.search(r'[A-Z]', password) and re.search(r'[a-z]', password):
        strength += 1
    else:
        remarks += "- Use both uppercase and lowercase letters.\n"

    # Digits
    if re.search(r'\d', password):
        strength += 1
    else:
        remarks += "- Include at least one digit.\n"

    # Special characters
    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        strength += 1
    else:
        remarks += "- Include at least one special character (e.g., !, @, #, etc).\n"

    # Common patterns
    common_patterns = ["password", "123", "qwerty", "admin"]
    if any(pattern in password.lower() for pattern in common_patterns):
        remarks += "- Avoid common patterns like '123', 'password', or 'admin'.\n"
    else:
        strength += 1

    return strength, remarks

# Main program
password = input("Enter your password: ")
score, feedback = check_password_strength(password)

print("\nPassword Strength:", score, "/ 5")

if score == 5:
    print("✔ Strong password!")
elif score >= 3:
    print("⚠ Moderate password. Consider improving it:")
    print(feedback)
else:
    print("❌ Weak password. Please improve it:")
    print(feedback)
