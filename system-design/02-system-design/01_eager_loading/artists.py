import json
import os


def load_all_files(folder):
    all_data = []
    for filename in os.listdir(folder):
        if filename.endswith(".json"):
            path = os.path.join(folder, filename)
            with open(path, "r", encoding="utf-8") as f:
                all_data.append(json.load(f))
    return all_data
