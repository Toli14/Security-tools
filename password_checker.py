import re

def check_password_strength(password):
    """
    Check password strength and return score

      Rules:
    - Minimum 8 characters
    - Contains uppercase letter
    - Contains lowercase letter
    - Contains number
    - Contains special character
    """
    score = 0
    feedback = []

    # check length
    if len(password) >= 8:
        score +=1
    else:
        feedback.append("❌Password must be at least 8 characters")

    # check for uppercase
    if re.search(r"[A-Z]", password):
        score +=1
    else:
        feedback.append("❌Add uppercase letters")
    
    # check for lowercase
    if re.search(r"[a-z]", password):
        score +=1
    else:
        feedback.append("❌Add lowercase letters")

    # check for numbers
    if re.search(r"\d", password):
        score +=1
    else:
        feedback.append("❌Add numbers")

    # check for special characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("❌ Add special characters")

    # determine strength
    if score ==5:
        strength = "🟢 STRONG"
    elif score >= 3:
        strength = "🟡 MEDIUM"
    else:
        strength = "🔴 WEAK"
    
    return strength, score, feedback

def main():
    print("=" * 50)
    print("Password Strength Checker")
    print("=" * 50)

    # test passwords 
    test_passwords = [
        "pass",
        "password",
        "Password123",
        "P@ssw0rd!",
        "MySecureP@ssw0rd2024!"
    ]

    for pwd in test_passwords:
        strength, score, feedback = check_password_strength(pwd)
        print(f"\nPassword: {pwd}")
        print(f"Strength: {strength} (Score: {score}/5)")
        for fb in feedback:
            print(f"  {fb}")
    
    print("\n" + "=" * 50)
    
    # interactive mode
    print("\nTry your own password:")
    user_password = input("Enter password to test: ")
    strength, score, feedback = check_password_strength(user_password)
    print(f"\nYour password strength: {strength} (Score: {score}/5)")
    for fb in feedback:
        print(f"  {fb}")

if __name__ == "__main__":
    main()