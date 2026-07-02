class DataRedactor:
    """
    Masks sensitive values before displaying
    them in the UI.
    """

    def mask_email(self, email):

        if "@" not in email:
            return email

        username, domain = email.split("@")

        if len(username) <= 3:
            masked = "*" * len(username)
        else:
            masked = username[:3] + "*" * (len(username) - 3)

        return f"{masked}@{domain}"

    # -------------------------------------

    def mask_phone(self, phone):

        if len(phone) < 10:
            return phone

        return phone[:2] + "*" * 6 + phone[-2:]

    # -------------------------------------

    def mask_pan(self, pan):

        if len(pan) != 10:
            return pan

        return pan[:5] + "****" + pan[-1]

    # -------------------------------------

    def mask_aadhaar(self, aadhaar):

        digits = aadhaar.replace(" ", "")

        if len(digits) != 12:
            return aadhaar

        return "XXXX XXXX " + digits[-4:]

    # -------------------------------------

    def mask_bank(self, account):

        if len(account) < 8:
            return account

        return "*" * (len(account) - 4) + account[-4:]

    # -------------------------------------

    def mask_password(self, password):

        return "********"

    # -------------------------------------

    def mask_api_key(self, key):

        if len(key) < 10:
            return "********"

        return key[:8] + "********"

    # -------------------------------------

    def redact(self, detections):

        result = {}

        for category, info in detections.items():

            values = []

            for item in info["values"]:

                if category == "emails":
                    values.append(self.mask_email(item))

                elif category == "phones":
                    values.append(self.mask_phone(item))

                elif category == "pan_numbers":
                    values.append(self.mask_pan(item))

                elif category == "aadhaar_numbers":
                    values.append(self.mask_aadhaar(item))

                elif category == "bank_accounts":
                    values.append(self.mask_bank(item))

                elif category == "passwords":
                    values.append(self.mask_password(item))

                elif category == "api_keys":
                    values.append(self.mask_api_key(item))

                else:
                    values.append(item)

            result[category] = {

                "count": info["count"],

                "values": values,

                "risk_weight": info["risk_weight"]

            }

        return result