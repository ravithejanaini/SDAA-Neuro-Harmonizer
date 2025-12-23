from fastapi import FastAPI, Depends
from functools import lru_cache
from app.core.brain import ResearchBrain
from app.schemas import QueryResponse
from app.config import settings

app = FastAPI(title=settings.APP_NAME, version=settings.VERSION)

@lru_cache()
def get_brain():
    return ResearchBrain()

@app.get("/query", response_model=QueryResponse)
def query_endpoint(q: str, brain: ResearchBrain = Depends(get_brain)):
    ambiguity, candidates, final, mode, provenance = brain.run(q)
    return QueryResponse(
        query=q,
        ambiguity_vector=ambiguity,
        final_decision=final,
        decision_mode=mode,
        candidates=candidates,
        provenance=provenance
    )