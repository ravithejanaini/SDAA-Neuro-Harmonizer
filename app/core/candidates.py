class CandidateGenerator:
    def __init__(self, ontology):
        self.ontology = ontology

    def generate(self, terms: list) -> list:
        candidates = []
        seen_paths = set()
        
        for t in terms:
            paths = self.ontology.lookup(t)
            for path in paths:
                if path in seen_paths: continue
                seen_paths.add(path)
                
                candidates.append({
                    "term": t,
                    "path": path,
                    "depth": path.count(">") # e.g. "Brain > Cortex" = depth 1
                })
        return candidates