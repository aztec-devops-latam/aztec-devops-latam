import json
import os
import sys
import tracemalloc
from file_handling import DATA
from albums import list_albums
from artists import get_artist_index, get_artist_by_id

folder = DATA / "artists"
if not folder.is_dir():
    sys.exit("Falta data/artists/. Descarga la carpeta completa del episodio.")
args = [a for a in sys.argv[1:] if a != "--albums"]
name = args[0] if args else "Coldplay"
tracemalloc.start()
index = get_artist_index(folder)
current, peak = tracemalloc.get_traced_memory()
if name == "--json":
    print(json.dumps(dict(pid=os.getpid(), current=current,
                          peak=peak, count=len(index))))
    sys.exit()
print(f"PID {os.getpid()} | Lazy | {len(index)} artistas")
print(f"Retenida: {current / 2**20:.2f} MiB | Pico: {peak / 2**20:.2f} MiB")
if name in index:
    artist = get_artist_by_id(folder, index[name])
    print(f'{name} -> {artist["id"]}')
else:
    print("Sin resultados")

if "--albums" in sys.argv and name in index:
    list_albums(artist["id"])
