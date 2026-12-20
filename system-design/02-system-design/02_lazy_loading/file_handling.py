from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"


def json_path(folder, artist_id):
    return DATA / folder / f"{artist_id}.json"
