def search(store, name):
    artist = store.find(name.strip())
    if not artist:
        return None, []
    title, artist_id = artist
    return title, store.albums(artist_id)
