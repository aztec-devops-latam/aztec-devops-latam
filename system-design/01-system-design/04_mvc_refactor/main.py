from controller import search
from model import JsonMusicStore

store = JsonMusicStore()
while True:
    name = input("Artista (Enter para salir): ").strip()
    if not name:
        break
    title, albums = search(store, name)
    print(title or "Sin resultados")
    for album in albums:
        print(album["release_date"], album["name"])
