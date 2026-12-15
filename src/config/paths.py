
from pathlib import Path

# Racine du projet
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Dossier des données brutes
RAW_DATA_DIR = (
    PROJECT_ROOT
    / "data"
    / "raw"

)

# Fichier principal
RAW_DATA_FILE = (
    RAW_DATA_DIR
    / "housing.csv"
)

CLEAN_DATA_DIR = (
    PROJECT_ROOT
    / "data"
    / "processed"
)
CLEAN_DATA_FILE = (
    CLEAN_DATA_DIR
    / "housing_analysis_without_cap.csv"
)
