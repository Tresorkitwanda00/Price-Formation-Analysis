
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

