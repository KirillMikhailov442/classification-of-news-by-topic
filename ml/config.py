from pathlib import Path

RANDOM_STATE = 42
N_SPLITS = 5

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "bbc-text.csv"
MODEL_PATH = ROOT / "model" / "news_classifier.pkl"
REPORTS_DIR = ROOT / "reports"
