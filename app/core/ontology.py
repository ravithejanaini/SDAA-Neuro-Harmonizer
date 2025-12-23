import json
from collections import defaultdict
from math import log2

class Ontology:
    def __init__(self, path: str):
        self.index = defaultdict(list)
        try:
            with open(path, 'r') as f:
                self.raw = json.load(f)
            self._build_index(self.raw)
        except FileNotFoundError:
            print(f"⚠️ WARNING: Ontology file not found at {path}")
            self.raw = {}

    def _build_index(self, data, parent="Brain"):
        """Recursively flattens the ontology into a lookup map."""
        if isinstance(data, dict):
            for k, v in data.items():
                self.index[k.lower()].append(f"{parent} > {k}")
                self._build_index(v, f"{parent} > {k}")
        elif isinstance(data, list):
            for syn in data:
                self.index[syn.lower()].append(parent)

    def lookup(self, term: str) -> list:
        return self.index.get(term.lower(), [])

    def contains(self, term: str) -> bool:
        return term.lower() in self.index

    def entropy(self, terms: list) -> float:
        """Calculates Information Entropy based on ambiguity of terms."""
        entropies = []
        for t in terms:
            matches = self.lookup(t)
            if not matches:
                entropies.append(1.0) # Maximum ambiguity
                continue
            
            unique_paths = len(set(matches))
            if unique_paths == 1:
                entropies.append(0.0) # Zero ambiguity
            else:
                p = 1 / unique_paths
                entropies.append(-unique_paths * p * log2(p))
        
        return sum(entropies) / max(len(entropies), 1)