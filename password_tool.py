import random
import string
import re

LOWER = string.ascii_lowercase
UPPER = string.ascii_uppercase
DIGITS = string.digits
SYMBOLS = "!@#$%^&*()-_=+[]{}"


def generate_password(length=12, use_upper=True, use_digits=True, use_symbols=True):
    pool = LOWER
    required_chars = [random.choice(LOWER)]

    if use_upper:
        pool += UPPER
        required_chars.append(random.choice(UPPER))
    if use_digits:
        pool += DIGITS
        required_chars.append(random.choice(DIGITS))
    if use_symbols:
        pool += SYMBOLS
        required_chars.append(random.choice(SYMBOLS))

    if length < len(required_chars):
        length = len(required_chars)

    remaining = length - len(required_chars)
    password_chars = required_chars + [random.choice(pool) for _ in range(remaining)]
    random.shuffle(password_chars)
    return "".join(password_chars)


def validate_password(password):
    issues = []
    if len(password) < 8:
        issues.append("Must be at least 8 characters long.")
    if not re.search(r"[a-z]", password):
        issues.append("Must include a lowercase letter.")
    if not re.search(r"[A-Z]", password):
        issues.append("Must include an uppercase letter.")
    if not re.search(r"\d", password):
        issues.append("Must include a digit.")
    if not re.search(r"[!@#$%^&*()\-_=+\[\]{}]", password):
        issues.append("Must include a special character.")
    return (len(issues) == 0, issues)


def strength_score(password):
    score = 0
    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1
    if re.search(r"[a-z]", password) and re.search(r"[A-Z]", password):
        score += 1
    if re.search(r"\d", password):
        score += 1
    if re.search(r"[!@#$%^&*()\-_=+\[\]{}]", password):
        score += 1
    return score


def do_generate():
    try:
        length = int(input("Length (default 12): ").strip() or 12)
    except ValueError:
        length = 12
    use_upper = input("Uppercase? (Y/n): ").strip().lower() != "n"
    use_digits = input("Digits? (Y/n): ").strip().lower() != "n"
    use_symbols = input("Symbols? (Y/n): ").strip().lower() != "n"
    pw = generate_password(length, use_upper, use_digits, use_symbols)
    print(f"Generated: {pw}")
    print(f"Strength: {strength_score(pw)}/5")


def do_validate():
    pw = input("Password: ").strip()
    is_strong, issues = validate_password(pw)
    print(f"Strength: {strength_score(pw)}/5")
    if is_strong:
        print("Strong password.")
    else:
        for issue in issues:
            print(f"- {issue}")


MENU = """
1. Generate password
2. Validate password
3. Exit
"""


def main():
    while True:
        print(MENU)
        choice = input("Choose: ").strip()
        if choice == "1":
            do_generate()
        elif choice == "2":
            do_validate()
        elif choice == "3":
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
