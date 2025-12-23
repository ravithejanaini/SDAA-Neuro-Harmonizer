import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "SDAA v3.2 Neuro-Symbolic Harmonizer"
    VERSION: str = "3.2.0 (Gold Reference)"
    
    # Path setup
    BASE_DIR: str = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ONTOLOGY_PATH: str = os.path.join(BASE_DIR, "app", "data", "ontology.json")
    
    # Research Parameters (Tunable)
    MAX_CANDIDATES: int = 10
    DELIBERATION_THRESHOLD: float = 0.65
    
    # Provenance Tags for Reproducibility
    ONTOLOGY_VERSION: str = "incf_2024_09"
    ALGORITHM_ID: str = "hybrid_depth_reward_v2"

settings = Settings()