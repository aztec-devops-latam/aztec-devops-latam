import json
from pathlib import Path


class JsonMusicStore:
    def __init__(self):
        self.data = Path(__file__).resolve().parents[1] / "data"
        self.index = {}
        for path in (self.data / "artists").glob("*.json"):
            with open(path, encoding="utf-8") as f:
                artist = json.load(f)
            self.index[artist["name"].casefold()] = (
                artist["name"], artist["id"])

    def find(self, name):
        return self.index.get(name.casefold())

    def albums(self, artist_id):
        path = self.data / "albums" / f"{artist_id}.json"
        with open(path, encoding="utf-8") as f:
            return json.load(f)["items"]
