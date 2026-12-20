import json
import os
import sys
import tracemalloc
from file_handling import DATA
from albums import list_albums
from artists import load_all_files

folder = DATA / "artists"
if not folder.is_dir():
    sys.exit("Falta data/artists/. Descarga la carpeta completa del episodio.")
args = [a for a in sys.argv[1:] if a != "--albums"]
name = args[0] if args else "Coldplay"
tracemalloc.start()
artists = load_all_files(folder)
current, peak = tracemalloc.get_traced_memory()
if name == "--json":
    print(json.dumps(dict(pid=os.getpid(), current=current,
                          peak=peak, count=len(artists))))
    sys.exit()
print(f"PID {os.getpid()} | Eager | {len(artists)} artistas")
print(f"Retenida: {current / 2**20:.2f} MiB | Pico: {peak / 2**20:.2f} MiB")
match = next((a for a in artists if a["name"] == name), None)
print(f'{name} -> {match["id"]}' if match else "Sin resultados")

if "--albums" in sys.argv and match:
    list_albums(match["id"])
