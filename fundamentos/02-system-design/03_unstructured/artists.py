import json
from file_handling import DATA, json_path


def find_artist(name, index):
    artist_id = index.get(name.casefold())
    if artist_id:
        path = json_path("artists", artist_id)
        with open(path, encoding="utf-8") as f:
            artist = json.load(f)
        print(artist["name"])
        return artist_id
    print("Sin resultados")
    return None


def get_artist_index():
    index = {}
    for path in (DATA / "artists").glob("*.json"):
        with open(path, encoding="utf-8") as f:
            artist = json.load(f)
        index[artist["name"].casefold()] = artist["id"]
    return index
