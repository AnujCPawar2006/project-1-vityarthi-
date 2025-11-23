import string

def analyze_password(password):
    score = 0
    suggestions = []

    
    common_passwords = ["123456", "password", "admin", "qwerty", "abc123"]

    
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    
    if any(c.isupper() for c in password):
        score += 1
    else:
        suggestions.append("Add uppercase letters.")

    
    if any(c.islower() for c in password):
        score += 1
    else:
        suggestions.append("Add lowercase letters.")

    
    if any(c.isdigit() for c in password):
        score += 1
    else:
        suggestions.append("Add numbers.")

    
    specials = string.punctuation
    if any(c in specials for c in password):
        score += 1
    else:
        suggestions.append("Add special characters (!,@,#...).")

    
    if password.lower() in common_passwords:
        score -= 2
        suggestions.append("Avoid common passwords like '123456', 'password'...")

    
    if len(set(password)) <= len(password) / 2:
        score -= 1
        suggestions.append("Avoid repeating the same characters.")

    
    patterns = ["qwerty", "asdf", "1234", "abcd"]
    if any(p in password.lower() for p in patterns):
        score -= 1
        suggestions.append("Avoid common patterns like '1234', 'abcd', 'qwerty'.")


    if score >= 6:
        strength = "Very Strong"
    elif score >= 4:
        strength = "Strong"
    elif score >= 2:
        strength = "Medium"
    else:
        strength = "Weak"

    return strength, suggestions



password = input("Enter a password to analyze: ")

strength, suggestions = analyze_password(password)

print("\nPassword Strength:", strength)
print("\nSuggestions:")
if not suggestions:
    print("Your password looks good!")
else:
    for s in suggestions:
        print("-", s)