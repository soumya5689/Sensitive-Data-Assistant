"""
All Regular Expressions used in the project.
"""

# -----------------------------
# Email
# -----------------------------
EMAIL_PATTERN = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b'

# -----------------------------
# Indian Phone Number
# -----------------------------
PHONE_PATTERN = r'\b(?:\+91[-\s]?)?[6-9]\d{9}\b'

# -----------------------------
# PAN Card
# Example: ABCDE1234F
# -----------------------------
PAN_PATTERN = r'\b[A-Z]{5}[0-9]{4}[A-Z]{1}\b'

# -----------------------------
# Aadhaar
# Example: 1234 5678 9012
# -----------------------------
AADHAAR_PATTERN = r'\b\d{4}\s\d{4}\s\d{4}\b'

# -----------------------------
# Credit Card
# -----------------------------
CREDIT_CARD_PATTERN = r'\b(?:\d[ -]*?){13,16}\b'

# -----------------------------
# IFSC Code
# Example: HDFC0001234
# -----------------------------
IFSC_PATTERN = r'\b[A-Z]{4}0[A-Z0-9]{6}\b'

# -----------------------------
# Bank Account
# (Simple Generic Pattern)
# -----------------------------
BANK_ACCOUNT_PATTERN = (
    r'(?i)(?:account\s*(?:number|no)?|a/c)\s*[:\-]?\s*(\d{9,18})'
)

# -----------------------------
# Employee ID
# Example:
# EMP1001
# EMP-1001
# EMP_1001
# -----------------------------
EMPLOYEE_ID_PATTERN = r'\bEMP[-_]?\d+\b'

# -----------------------------
# API Keys
# -----------------------------
API_KEY_PATTERN = r'(?:api[_-]?key|apikey)\s*[:=]\s*[A-Za-z0-9_\-]{16,}'

# -----------------------------
# Passwords
# Example:
# password=admin123
# password : hello
# -----------------------------
PASSWORD_PATTERN = r'(?:password|passwd|pwd)\s*[:=]\s*\S+'