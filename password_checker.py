import re

def check_password_strength(password):
    score = 0
    feedback = []


    # Length check
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    if len(password) >= 12:
        score += 1


    # Lowercase check
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters.")


    # Uppercase check
    if re.search(r"[A-Z]",password):
        score += 1
    else:
        feedback.append("Add uppercase letters.")

    # Digit check
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add numbers.")


    # Specil charcter check
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Add special charactrs.")

    return score, feedback


def main():
    password = input("Enter a password to evaluate: ").strip()

    if not password:
        print("Password cannot be empty.")
        return
    score, feedback = check_password_strength(password)

    print("\n" + "="*30)
    print("Password Strength Evaluation")
    print("="*30)

    if score <= 2:
        print("Strength: weak")
    elif score <= 4:
        print("Strength: Moderate")
    else:
        print("Strength: Strong")

    if feedback:
        print("\nSuggestions:")
        for suggestion in feedback:
            print("-", suggestion)


if __name__ == "__main__":
    main()




