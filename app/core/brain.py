from app.core.ontology import Ontology
from app.core.signals import AmbiguitySignals
from app.core.candidates import CandidateGenerator
from app.core.scoring import CandidateScorer
from app.core.policy import DeliberationPolicy
from app.core.provenance import build_provenance
from app.schemas import EntityCandidate
from app.config import settings

class ResearchBrain:
    def __init__(self):
        print("🧠 Booting SDAA Research Brain v3.2...")
        self.ontology = Ontology(settings.ONTOLOGY_PATH)
        self.signals = AmbiguitySignals(self.ontology)
        self.generator = CandidateGenerator(self.ontology)
        self.scorer = CandidateScorer()
        self.policy = DeliberationPolicy()

    def run(self, query: str):
        ambiguity = self.signals.compute(query)
        terms = self.signals.extract_terms(query)
        
        raw_candidates = self.generator.generate(terms)
        
        scored_candidates = []
        for c in raw_candidates:
            score, evidence = self.scorer.score(c)
            scored_candidates.append(EntityCandidate(
                name=c["path"].split(">")[-1].strip(),
                hierarchy=c["path"],
                score=score,
                evidence=evidence
            ))
            
        scored_candidates.sort(key=lambda x: x.score, reverse=True)
        
        decision_score, mode = self.policy.decide(ambiguity)
        
        top_candidates = scored_candidates[:settings.MAX_CANDIDATES]
        final_decision = top_candidates[0].name if top_candidates else "UNRESOLVED"
        
        provenance = build_provenance(ambiguity, decision_score, scored_candidates, settings)
        
        return ambiguity, top_candidates, final_decision, mode, provenance