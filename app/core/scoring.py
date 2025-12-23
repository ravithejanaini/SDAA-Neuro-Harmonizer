from app.schemas import Evidence

class CandidateScorer:
    def score(self, candidate: dict) -> tuple:
        evidence = []
        score = 0.0
        
        # FIX: Reward Specificity (+0.1 per depth level)
        depth_bonus = min(0.5, candidate["depth"] * 0.1)
        score += 0.4 + depth_bonus
        
        evidence.append(Evidence(
            signal="hierarchy_depth",
            value=round(depth_bonus, 2),
            explanation=f"Specificity reward for depth {candidate['depth']}"
        ))

        # Match Quality
        official_name = candidate["path"].split(">")[-1].strip().lower()
        if candidate["term"] == official_name:
            score += 0.3
            evidence.append(Evidence(signal="exact_match", value=0.3, explanation="Exact official name"))
        else:
            score += 0.2
            evidence.append(Evidence(signal="synonym_match", value=0.2, explanation="Synonym inferred"))

        return round(min(score, 1.0), 4), evidence