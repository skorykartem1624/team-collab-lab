def check_password_strength(password: str) -> str:
    if len(password) < 8:
        return "Weak"

    has_digit = any(ch.isdigit() for ch in password)
    has_upper = any(ch.isupper() for ch in password)

    if has_digit and has_upper:
        return "Strong"
    return "Medium"
