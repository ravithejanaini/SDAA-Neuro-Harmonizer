from pydantic import BaseModel
from typing import List, Dict, Any

class Evidence(BaseModel):
    signal: str
    value: float
    explanation: str

class EntityCandidate(BaseModel):
    name: str
    hierarchy: str
    score: float
    evidence: List[Evidence]

class QueryResponse(BaseModel):
    query: str
    ambiguity_vector: Dict[str, float]
    final_decision: str
    decision_mode: str
    candidates: List[EntityCandidate]
    provenance: Dict[str, Any]