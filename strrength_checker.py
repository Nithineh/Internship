import re

# List of common passwords
COMMON_PASSWORDS = {
    "password",
    "123456",
    "123456789",
    "admin",
    "qwerty",
    "password123",
    "letmein"
}


def check_password(password):
    score = 0
    feedback = []

    # Length Check
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    # Uppercase Check
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    # Lowercase Check
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    # Number Check
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add at least one number.")

    # Special Character Check
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Add at least one special character.")

    # Uniqueness Check
    if password.lower() in COMMON_PASSWORDS:
        unique = False
    else:
        unique = True

    return score, feedback, unique


def get_rank(score):
    if score <= 2:
        return "Weak"
    elif score == 3:
        return "Moderate"
    elif score == 4:
        return "Strong"
    else:
        return "Very Strong"


def main():
    print("=== Password Strength Analyzer ===\n")

    password = input("Enter your password: ")

    score, feedback, unique = check_password(password)

    print("\n----- Result -----")
    print(f"Score      : {score}/5")
    print(f"Rank       : {get_rank(score)}")
    print(f"Uniqueness : {'Unique' if unique else 'Common Password'}")

    if feedback:
        print("\nSuggestions:")
        for item in feedback:
            print(f"- {item}")
    else:
        print("\nExcellent! Your password meets all basic security checks.")


if __name__ == "__main__":
    main()