from artists import find_artist, get_artist_index
from albums import list_albums

index = get_artist_index()
while True:
    name = input("Artista (Enter para salir): ").strip()
    if not name:
        break
    artist_id = find_artist(name, index)
    if artist_id:
        list_albums(artist_id)
