class Artist:
    def __init__(self, name):
        self.name = name


class Song:
    def __init__(self, title, artist):
        self.title = title
        self.artist = artist


artist = Artist("Taylor Swift")
song = Song("Cruel Summer", artist)

print(song.artist.name)