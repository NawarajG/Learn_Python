import re
def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if re.match(pattern, email):
        return True
    else:
        return False
    
test_emails = [
    "example@domain.com",      # सही
    "user.name+tag@school.edu", # सही
    "invalid-email.com",       # गलत (@ संकेत छैन)
    "abc@domain",              # गलत (.com/.org जस्ता TLD छैन)
    "abc@.com"                 # गलत (डोमेन नाम छैन)
]

for email in test_emails:
    print(f"{email}: {validate_email(email)}")