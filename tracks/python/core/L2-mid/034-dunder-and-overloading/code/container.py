class Playlist:
    def __init__(self, *songs):
        self._songs = list(songs)

    def __len__(self):
        return len(self._songs)

    def __getitem__(self, position):
        return self._songs[position]

    def __contains__(self, song):
        return song.lower() in (saved.lower() for saved in self._songs)


playlist = Playlist("Mưa", "Nắng", "Gió")
print(len(playlist), playlist[0], playlist[-1], playlist[:2])
print("nắng" in playlist, [song for song in playlist])
print("empty is falsy:", bool(Playlist()))
