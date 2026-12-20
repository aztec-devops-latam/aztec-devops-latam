import json
from file_handling import json_path


def list_albums(artist_id):
    with open(json_path("albums", artist_id), encoding="utf-8") as f:
        albums = json.load(f)["items"]
    for album in albums:
        print(album["release_date"], album["name"])
