# password-strength-checker

A beginner cybersecurity project that checks how strong a password is and explains exactly why — so you learn what makes a good password.

---

## What it does

- Checks your password against 8 security rules
- Gives each rule a pass or fail with a plain-English explanation
- Shows a visual score bar so you can see strength at a glance
- Rates the overall strength: Very Weak, Weak, Fair, Strong, or Very Strong
- Tells you exactly what to fix to make it stronger
- Shows a brute-force time table explaining why length matters most
- Your password is never stored or sent anywhere — checked locally only

---

## Rules checked

| Rule | Points |
|------|--------|
| Length 16+ characters | 3 points |
| Length 12+ characters | 2 points |
| Length 8+ characters | 1 point |
| Contains uppercase letters | 1 point |
| Contains lowercase letters | 1 point |
| Contains numbers | 1 point |
| Contains special characters (!@#$ etc.) | 1 point |
| Not a commonly leaked password | -2 if found |
| No repeated characters (aaaa) | -1 if found |
| No sequential patterns (1234, qwerty) | -1 if found |

---

## Requirements

- Python 3.10 or newer
- No third-party libraries — standard library only

---

## Installation

```bash
git clone https://github.com/your-username/password-strength-checker.git
cd password-strength-checker
```

---

## Usage

```bash
python password_checker.py
```

The program will prompt you to enter a password. Input is hidden as you type, just like a real login screen.

---

## Example output

```
  ================================================
  PASSWORD STRENGTH CHECKER
  ================================================

  RULES CHECKED
  ------------------------------------------------
  [+] Length is good (12+ characters)
  [+] Contains uppercase letters
  [+] Contains lowercase letters
  [+] Contains numbers
  [+] Contains special characters (!@#$ etc.)
  [+] Not a known commonly used password
  [+] No excessive repeated characters
  [+] No obvious sequences detected

  SCORE
  ------------------------------------------------
  [################....] 7/7 points

  Strength : VERY STRONG
```

---

## What I learned

- How password rules map to real attack vectors
- Why length is more important than complexity
- How attackers use leaked password lists (credential stuffing)
- How brute-force attacks work and how long they take
- Why a passphrase like `correct-horse-battery-staple` is stronger than `P@ssw0rd`

---

## Resources

- [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- [HaveIBeenPwned — check if your password was leaked](https://haveibeenpwned.com/Passwords)
- [Bitwarden — free open source password manager](https://bitwarden.com)

---

## Roadmap

- [ ] Check password against the HaveIBeenPwned API (real leaked password database)
- [ ] Add a secure random password generator
- [ ] Export results to a text report

---

## License

MIT
