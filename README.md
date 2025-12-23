# SDAA Neuro-Symbolic Harmonizer (v3.2)

> **Research-Grade Ontology Harmonization Engine for Neuroscience**
> *Part of the INCF / SDAA 2024-2025 Initiative*

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.11-yellow.svg)
![Status](https://img.shields.io/badge/status-research--grade-success.svg)

## 🧠 Scientific Problem
Neuroscience data is fragmented across conflicting terminologies (e.g., *"V1"* vs. *"Visual Cortex"* vs. *"Brodmann Area 17"*). Standard keyword search fails to capture these relationships, leading to data silos.

## 💡 Solution: SDAA v3.2
This repository hosts the **SDAA v3.2 Reference Architecture**, a neuro-symbolic engine that harmonizes disparate brain terms into a unified ontology. Unlike standard search, it uses a **Hybrid Reasoning Pipeline**:

1.  **System 1 (Perception):** Computes `Ambiguity Vectors` (Entropy, Acronym Density).
2.  **System 2 (Reasoning):** Applies **Depth-Reward Scoring** to favor specific anatomical regions over generic terms.
3.  **Provenance:** Every decision includes a cryptographic-style trace explaining *why* a term was chosen or rejected.

## 🚀 Key Features
* **Context-Aware Disambiguation:** Distinguishes *"IT"* (Inferior Temporal) from *"IT"* (Information Technology) using ontology lookups.
* **Alphanumeric Regex:** Correctly parses complex neuro-notation (e.g., *"5-HT"*, *"V1"*, *"CA1"*).
* **Reproducible Provenance:** Returns a JSON trace of rejected candidates and decision scores for every query.
* **Ablation-Ready:** Modular architecture allows researchers to toggle specific signals (e.g., disable "Depth Reward") to measure impact.

## 🛠️ Architecture
The system follows a strict **Systems Engineering** design:

```text
app/
├── core/
│   ├── brain.py        # Orchestrator (System 2)
│   ├── ontology.py     # Graph Indexer (O(1) Lookup)
│   ├── signals.py      # Vector Mathematics (Entropy)
│   ├── scoring.py      # Evidence Engine (Depth Rewards)
│   └── provenance.py   # Reproducibility Logs
├── data/
│   └── ontology.json   # Hierarchical Knowledge Graph
└── main.py             # Dependency-Injected API