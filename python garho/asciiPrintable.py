# Determine if an input character belongs to the ASCII printable range.
def is_ascii_printable(char: str) -> bool:
    """Returns True if the single character belongs to the standard ASCII printable range."""
    # 1. Validation: Ensure input is exactly one single character
    if len(char) != 1:
        raise ValueError("Invalid input! Please provide exactly one character.")
        
    # 2. Get the integer byte index value using ord()
    ascii_val = ord(char)
    
    # Printable range boundary bounds: 32 (Space) to 126 (Tilde '~')
    return 32 <= ascii_val <= 126

# ---- Test System Logs ----
test_cases = ["A", "5", "#", " ", "\n", "\t", "🇳🇵", "apple"]

print("--- ASCII Printability Report ---")
for t in test_cases:
    try:
        printable = is_ascii_printable(t)
        status = "✅ Printable" if printable else "❌ Control/Extended character"
        print(f"Character: {repr(t)} (Code: {ord(t) if len(t)==1 else 'N/A'}) -> {status}")
    except ValueError as e:
        print(f"Rejected {repr(t)}: {e}")
