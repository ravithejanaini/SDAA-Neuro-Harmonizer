from app.config import settings

class DeliberationPolicy:
    def decide(self, ambiguity: dict) -> tuple:
        risk_score = (
            0.5 * ambiguity["ontology_entropy"] + 
            0.3 * ambiguity["acronym_density"] +
            0.2 * (1.0 if ambiguity["term_count"] == 0 else 0.0)
        )
        mode = "DELIBERATIVE" if risk_score >= settings.DELIBERATION_THRESHOLD else "LINEAR"
        return risk_score, mode