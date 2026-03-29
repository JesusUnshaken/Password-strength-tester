# ============================================
# Password Strength Analyzer
# Author: Issa Mahmoud Sabah
# Date: March 2025
# Description: Analyzes password strength based
#              on security criteria
# ============================================

import string

# Common weak passwords list
COMMON_PASSWORDS = [
    "password", "123456", "password123", "admin",
    "letmein", "qwerty", "abc123", "111111", "123123"
]

def check_length(password):
    return len(password) >= 8

def check_uppercase(password):
    return any(char.isupper() for char in password)

def check_lowercase(password):
    return any(char.islower() for char in password)

def check_digits(password):
    return any(char.isdigit() for char in password)

def check_symbols(password):
    symbols = string.punctuation
    return any(char in symbols for char in password)

def check_common(password):
    return password.lower() not in COMMON_PASSWORDS

def analyze_password(password):
    print("\n" + "="*45)
    print(f"  Analyzing: {password}")
    print("="*45)

    checks = {
        "Length >= 8 characters" : check_length(password),
        "Contains uppercase letter": check_uppercase(password),
        "Contains lowercase letter": check_lowercase(password),
        "Contains digit"          : check_digits(password),
        "Contains symbol"         : check_symbols(password),
        "Not a common password"   : check_common(password),
    }

    passed = 0
    for criterion, result in checks.items():
        status = "✅" if result else "❌"
        print(f"  {status} {criterion}")
        if result:
            passed += 1

    score = int((passed / len(checks)) * 100)

    print("-"*45)
    print(f"  Strength Score: {score}%")

    if score == 100:
        print("  Rating: 🔒 Very Strong")
    elif score >= 80:
        print("  Rating: 💪 Strong")
    elif score >= 60:
        print("  Rating: ⚠️  Moderate — improve it")
    else:
        print("  Rating: 🚨 Weak — change it now")

    print("="*45 + "\n")

# ── Main Program ──
print("╔══════════════════════════════════════════╗")
print("║       Password Strength Analyzer         ║")
print("║            by Issa Sabah                 ║")
print("╚══════════════════════════════════════════╝")

while True:
    pwd = input("Enter password to analyze (or 'quit' to exit): ")
    if pwd.lower() == "quit":
        print("Goodbye!")
        break
    analyze_password(pwd)