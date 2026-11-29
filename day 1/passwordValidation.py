def validate_password_procedural(password: str) -> tuple[bool, list[str]]:
    """Validates a password string and returns a list of failed security checks."""
    failed_reasons = []
    
    # 1. Length Check
    if len(password) < 8:
        failed_reasons.append("Password must be at least 8 characters long.")
        
    # 2. Sequential Attribute Verification
    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)
    
    if not has_upper:
        failed_reasons.append("Password must contain at least one uppercase letter.")
    if not has_lower:
        failed_reasons.append("Password must contain at least one lowercase letter.")
    if not has_digit:
        failed_reasons.append("Password must contain at least one numeric digit.")
        
    # If reasons list is empty, password is valid
    is_valid = len(failed_reasons) == 0
    return is_valid, failed_reasons

# ---- Test Driver ----
test_passwords = ["123", "Weakpass", "ALLCAPS123", "SecurePass123"]

print("--- Password Verification System ---")
for pwd in test_passwords:
    valid, errors = validate_password_procedural(pwd)
    if valid:
        print(f"Password '{pwd}': ✅ SECURE")
    else:
        print(f"Password '{pwd}': ❌ REJECTED")
        for err in errors:
            print(f"   -> {err}")
