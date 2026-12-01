import json
from pathlib import Path

DATA_FILE = Path(__file__).parent.parent / "data" / "courses.json"

def load_courses():
    if not DATA_FILE.exists():
        return []

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)

def save_courses(courses):
    DATA_FILE.parent.mkdir(exist_ok=True)

    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(courses, file, indent=2)