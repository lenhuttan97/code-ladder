class Playlist:
    songs = []

    def add(self, title):
        self.songs.append(title)


focus = Playlist()
relax = Playlist()
focus.add("Mưa")
print(relax.songs)
