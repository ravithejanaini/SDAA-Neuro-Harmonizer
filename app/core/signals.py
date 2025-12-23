import re

# Context-safe stopwords
BASIC_STOPWORDS = {"the", "and", "of", "is", "to", "for", "with"}

class AmbiguitySignals:
    def __init__(self, ontology):
        self.ontology = ontology

    def extract_terms(self, query: str) -> list:
        # FIX: Regex allows digits (e.g., "V1", "5-HT")
        tokens = re.findall(r'\b[a-zA-Z0-9]+(?:-[a-zA-Z0-9]+)*\b', query.lower())
        
        valid_terms = []
        for t in tokens:
            # FIX: Only strip stopword if it's NOT a brain region
            if t in BASIC_STOPWORDS and not self.ontology.contains(t):
                continue
            valid_terms.append(t)
        return valid_terms

    def acronym_density(self, query: str) -> float:
        raw_tokens = query.split()
        if not raw_tokens: return 0.0
        # Heuristic: Uppercase words len 2-5 are likely acronyms
        acronyms = [t for t in raw_tokens if t.isupper() and 2 <= len(t) <= 5]
        return len(acronyms) / len(raw_tokens)

    def compute(self, query: str) -> dict:
        terms = self.extract_terms(query)
        return {
            "ontology_entropy": self.ontology.entropy(terms),
            "acronym_density": self.acronym_density(query),
            "term_count": len(terms)
        }