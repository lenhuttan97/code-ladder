class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []

    def add(self, title, seconds):
        self.songs.append((title, seconds))

    def total_minutes(self):
        total = 0
        for title, seconds in self.songs:
            total = total + seconds
        return total // 60


focus = Playlist("Tập trung")
relax = Playlist("Thư giãn")
focus.add("Mưa", 200)
focus.add("Suối", 250)
print(focus.name, focus.total_minutes())
print(relax.name, relax.total_minutes())
