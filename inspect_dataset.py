
import json
from pathlib import Path

dataset_dir = Path("dataset")

for file in dataset_dir.rglob("*.json"):
    print(f"\n{'=' * 60}")
    print("FILE:", file.name)

    try:
        with file.open("r", encoding="utf-8") as f:
            data = json.load(f)

        print("TYPE:", type(data).__name__)

        if isinstance(data, list):
            print("RECORD COUNT:", len(data))
            if data:
                print("FIRST RECORD:")
                print(json.dumps(data[0], indent=2, ensure_ascii=False)[:4000])

        elif isinstance(data, dict):
            print("KEYS:", list(data.keys()))
            print("SAMPLE:")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:4000])

    except Exception as e:
        print("ERROR:", str(e))
