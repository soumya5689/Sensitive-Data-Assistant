class RiskClassifier:

    def classify(self, detections):

        total_score = 0

        breakdown = []

        for category, info in detections.items():

            score = info["count"] * info["risk_weight"]

            total_score += score

            if info["count"] > 0:

                breakdown.append({

                    "category": category,

                    "count": info["count"],

                    "weight": info["risk_weight"],

                    "score": score

                })

        if total_score <= 25:

            risk_level = "Low"

        elif total_score <= 80:

            risk_level = "Medium"

        else:

            risk_level = "High"

        return {

            "risk_score": total_score,

            "risk_level": risk_level,

            "breakdown": breakdown

        }