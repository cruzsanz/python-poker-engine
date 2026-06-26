from pathlib import Path
import json

BASE_DIR = Path(__file__).resolve().parent.parent
RANGES_FILE = BASE_DIR / "data" / "ranges" / "opens.json"
def load_ranges():
    with RANGES_FILE.open() as f:
        return json.load(f)

RANGES = load_ranges()

