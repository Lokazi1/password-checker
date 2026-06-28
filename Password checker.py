#!/usr/bin/env python3
"""
Password Strength Checker
A beginner cybersecurity project that checks how strong a password is
and explains exactly why — so you learn what makes a good password.
"""

import re
import getpass

# Top 20 most common leaked passwords
# Real attackers use lists of millions — this is a tiny sample to show the concept.
COMMON_PASSWORDS = {
    "password", "123456", "123456789", "12345678", "12345",
    "1234567", "password1", "iloveyou", "admin", "welcome",
    "monkey", "login", "abc123", "starwars", "dragon",
    "passw0rd", "master", "hello", "freedom", "qwerty",
    "letmein", "trustno1", "superman", "batman", "sunshine",
}

# Each rule gives points and feedback
def check_length(password: str) -> tuple[int, str]:
    length = len(password)
    if length >= 16:
        return 3, "[+] Length is excellent (16+ characters)"
    elif length >= 12:
        return 2, "[+] Length is good (12+ characters)"
    elif length >= 8:
        return 1, "[~] Length is okay but 12+ is recommended"
    else:
        return 0, "[-] Too short — use at least 8 characters"


def check_uppercase(password: str) -> tuple[int, str]:
    if re.search(r"[A-Z]", password):
        return 1, "[+] Contains uppercase letters"
    return 0, "[-] Add at least one uppercase letter (A-Z)"


def check_lowercase(password: str) -> tuple[int, str]:
    if re.search(r"[a-z]", password):
        return 1, "[+] Contains lowercase letters"
    return 0, "[-] Add at least one lowercase letter (a-z)"


def check_numbers(password: str) -> tuple[int, str]:
    if re.search(r"[0-9]", password):
        return 1, "[+] Contains numbers"
    return 0, "[-] Add at least one number (0-9)"


def check_special(password: str) -> tuple[int, str]:
    if re.search(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>/?`~]", password):
        return 1, "[+] Contains special characters (!@#$ etc.)"
    return 0, "[-] Add at least one special character (!@#$%^&*)"


def check_common(password: str) -> tuple[int, str]:
    if password.lower() in COMMON_PASSWORDS:
        return -2, "[-] This is one of the most common passwords — change it immediately!"
    return 0, "[+] Not a known commonly used password"


def check_repeated(password: str) -> tuple[int, str]:
    # Warn if more than 3 of the same character in a row (e.g. aaaa, 1111)
    if re.search(r"(.)\1{3,}", password):
        return -1, "[~] Avoid repeating the same character 4+ times (e.g. aaaa)"
    return 0, "[+] No excessive repeated characters"


def check_sequential(password: str) -> tuple[int, str]:
    # Warn about obvious sequences like 1234, abcd, qwerty
    sequences = ["1234", "2345", "3456", "4567", "5678", "6789",
                 "abcd", "bcde", "cdef", "defg", "efgh", "fghi",
                 "qwerty", "asdf", "zxcv"]
    for seq in sequences:
        if seq in password.lower():
            return -1, f"[~] Avoid predictable sequences like '{seq}'"
    return 0, "[+] No obvious sequences detected"


def score_label(score: int, max_score: int) -> tuple[str, str]:
    ratio = score / max_score
    if score <= 0:
        return "VERY WEAK", "red"
    elif ratio < 0.4:
        return "WEAK", "red"
    elif ratio < 0.6:
        return "FAIR", "yellow"
    elif ratio < 0.8:
        return "STRONG", "green"
    else:
        return "VERY STRONG", "green"


def strength_bar(score: int, max_score: int) -> str:
    filled = max(0, int((score / max_score) * 20))
    empty  = 20 - filled
    return f"  [{'#' * filled}{'.' * empty}]  {score}/{max_score} points"


def check_password(password: str) -> None:
    SEP  = "-" * 52
    DSEP = "=" * 52

    print(f"\n{DSEP}")
    print("  PASSWORD STRENGTH CHECKER")
    print(DSEP)

    checks = [
        check_length(password),
        check_uppercase(password),
        check_lowercase(password),
        check_numbers(password),
        check_special(password),
        check_common(password),
        check_repeated(password),
        check_sequential(password),
    ]

    max_score = 3 + 1 + 1 + 1 + 1
    total = sum(points for points, _ in checks)

    print("\n  RULES CHECKED")
    print(SEP)
    for _, message in checks:
        print(f"  {message}")

    print(f"\n{SEP}")
    print("  SCORE")
    print(SEP)
    print(strength_bar(total, max_score))

    label, _ = score_label(total, max_score)
    print(f"\n  Strength : {label}")

    print(f"\n{SEP}")
    print("  WHAT TO DO")
    print(SEP)
    if total >= max_score * 0.8:
        print("  Great password! A few tips to keep it safe:")
        print("  - Use a different password for every account")
        print("  - Store it in a password manager (e.g. Bitwarden - free)")
        print("  - Enable two-factor authentication (2FA) where possible")
    else:
        print("  To make your password stronger:")
        print("  - Make it longer — every extra character helps a lot")
        print("  - Mix uppercase, lowercase, numbers, and symbols")
        print("  - Avoid real words, names, or dates")
        print("  - Try a passphrase: 4 random words joined together")
        print("    e.g.  correct-horse-battery-staple")
        print("  - Use a password manager to generate and store strong ones")

    print(f"\n{SEP}")
    print("\n  WHY LENGTH MATTERS MOST")
    print(SEP)
    print("  A brute-force attack tries every possible combination.")
    print("  Here is how long that takes on a modern computer:\n")
    examples = [
        (" 6 chars, letters only",    "->  2 seconds"),
        (" 8 chars, letters only",    "->  2 hours"),
        (" 8 chars, mixed",           "->  8 days"),
        ("10 chars, mixed",           "->  10 years"),
        ("12 chars, mixed",           "->  34,000 years"),
        ("16 chars, mixed",           "->  practically impossible"),
    ]
    for desc, time in examples:
        print(f"  {desc:<28} {time}")
    print()


def main() -> None:
    print("\n  Password Strength Checker")
    print("  A beginner cybersecurity project\n")
    print("  Your password is never stored or sent anywhere.")
    print("  It is checked locally on your machine only.\n")

    while True:
        try:
            password = getpass.getpass("  Enter a password to check (input hidden): ")
        except Exception:
            password = input("  Enter a password to check: ")

        if not password:
            print("  [!] Please enter a password.\n")
            continue

        check_password(password)

        again = input("  Check another password? [yes/no]: ").strip().lower()
        if again not in ("yes", "y"):
            print("\n  Stay safe out there. Use a password manager!\n")
            break


if __name__ == "__main__":
    main()
