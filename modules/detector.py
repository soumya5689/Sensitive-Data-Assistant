import re

from utils.regex_patterns import *
from utils.constants import (
    CONFIDENTIAL_KEYWORDS,
    RISK_WEIGHTS
)


class SensitiveDataDetector:

    def _clean(self, values):

        cleaned = []

        for item in values:

            if isinstance(item, tuple):
                item = item[0]

            item = item.strip()

            if item and item not in cleaned:
                cleaned.append(item)

        return cleaned

    def _create_result(self, values, risk):

        cleaned = self._clean(values)

        return {

            "count": len(cleaned),

            "values": cleaned,

            "risk_weight": risk

        }

    def detect(self, text):

        lower_text = text.lower()

        confidential = []

        for keyword in CONFIDENTIAL_KEYWORDS:

            if keyword.lower() in lower_text:
                confidential.append(keyword)

        results = {

            "emails":
                self._create_result(
                    re.findall(EMAIL_PATTERN, text),
                    RISK_WEIGHTS["emails"]
                ),

            "phones":
                self._create_result(
                    re.findall(PHONE_PATTERN, text),
                    RISK_WEIGHTS["phones"]
                ),

            "pan_numbers":
                self._create_result(
                    re.findall(PAN_PATTERN, text),
                    RISK_WEIGHTS["pan_numbers"]
                ),

            "aadhaar_numbers":
                self._create_result(
                    re.findall(AADHAAR_PATTERN, text),
                    RISK_WEIGHTS["aadhaar_numbers"]
                ),

            "credit_cards":
                self._create_result(
                    re.findall(CREDIT_CARD_PATTERN, text),
                    RISK_WEIGHTS["credit_cards"]
                ),

            "bank_accounts":
                self._create_result(
                    re.findall(BANK_ACCOUNT_PATTERN, text),
                    RISK_WEIGHTS["bank_accounts"]
                ),

            "ifsc_codes":
                self._create_result(
                    re.findall(IFSC_PATTERN, text),
                    RISK_WEIGHTS["ifsc_codes"]
                ),

            "employee_ids":
                self._create_result(
                    re.findall(EMPLOYEE_ID_PATTERN, text),
                    RISK_WEIGHTS["employee_ids"]
                ),

            "passwords":
                self._create_result(
                    re.findall(PASSWORD_PATTERN, text, re.IGNORECASE),
                    RISK_WEIGHTS["passwords"]
                ),

            "api_keys":
                self._create_result(
                    re.findall(API_KEY_PATTERN, text, re.IGNORECASE),
                    RISK_WEIGHTS["api_keys"]
                ),

            "confidential_keywords":
                self._create_result(
                    confidential,
                    RISK_WEIGHTS["confidential_keywords"]
                )

        }

        return results