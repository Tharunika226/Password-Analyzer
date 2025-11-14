import math
import string

# Character sets
lower = string.ascii_lowercase
upper = string.ascii_uppercase
digits = string.digits
symbols = string.punctuation

def password_entropy(password):
    charset = 0
    if any(c in lower for c in password):
        charset += len(lower)
    if any(c in upper for c in password):
        charset += len(upper)
    if any(c in digits for c in password):
        charset += len(digits)
    if any(c in symbols for c in password):
        charset += len(symbols)
    
    entropy = len(password) * math.log2(charset) if charset else 0
    return round(entropy, 2)

def crack_time(entropy, guesses_per_second=1e6):
    seconds = 2 ** entropy / guesses_per_second
    years = seconds / (60 * 60 * 24 * 365)
    return years

def strength_level(entropy):
    if entropy < 28:
        return "Very Weak"
    elif entropy < 36:
        return "Weak"
    elif entropy < 60:
        return "Moderate"
    elif entropy < 128:
        return "Strong"
    else:
        return "Very Strong"

def analyze_password(password):
    entropy = password_entropy(password)
    years = crack_time(entropy)
    strength = strength_level(entropy)
    
    print("\n------ PASSWORD ANALYSIS REPORT ------")
    print(f"Password: {password}")
    print(f"Entropy: {entropy} bits")
    print(f"Estimated Crack Time: {years:.2e} years")
    print(f"Strength: {strength}")
    
    if strength in ["Very Weak", "Weak"]:
        print("Suggestion: Use uppercase, lowercase, digits, and symbols.")
    elif strength == "Moderate":
        print("Suggestion: Increase password length or add special characters.")
    else:
        print("Good password! Keep it secure.")
    print("--------------------------------------")

# Main Program
if __name__ == "__main__":
    pwd = input("Enter your password: ")
    analyze_password(pwd)
