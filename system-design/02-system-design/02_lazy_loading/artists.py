import json
import os


def get_artist_index(artists_folder):
    index = {}
    for filename in os.listdir(artists_folder):
        if filename.endswith(".json"):
            path = os.path.join(artists_folder, filename)
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
                index[data["name"]] = data["id"]
    return index


def get_artist_by_id(artists_folder, artist_id):
    path = os.path.join(artists_folder, f"{artist_id}.json")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)
