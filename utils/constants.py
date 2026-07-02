"""
Project Constants
"""

# -----------------------------------
# Risk Weight Configuration
# -----------------------------------

RISK_WEIGHTS = {

    "emails": 5,

    "phones": 5,

    "pan_numbers": 20,

    "aadhaar_numbers": 25,

    "credit_cards": 30,

    "bank_accounts": 25,

    "ifsc_codes": 10,

    "employee_ids": 10,

    "passwords": 40,

    "api_keys": 50,

    "confidential_keywords": 15

}

# -----------------------------------
# Confidential Business Keywords
# -----------------------------------

CONFIDENTIAL_KEYWORDS = [

    "confidential",

    "restricted",

    "internal use only",

    "private",

    "salary",

    "employee",

    "bank",

    "financial",

    "trade secret",

    "proprietary",

    "nda",

    "customer",

    "classified",

    "do not share"

]