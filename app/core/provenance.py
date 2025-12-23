from typing import List
from app.schemas import EntityCandidate

def build_provenance(ambiguity, decision_score, candidates: List[EntityCandidate], settings):
    return {
        "ambiguity_vector": ambiguity,
        "decision_risk_score": round(decision_score, 3),
        "total_candidates_found": len(candidates),
        "rejected_count": max(0, len(candidates) - 1),
        "system_metadata": {
            "ontology_version": settings.ONTOLOGY_VERSION,
            "algorithm": settings.ALGORITHM_ID
        }
    }