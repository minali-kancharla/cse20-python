class AudioEntity:
    def __init__(self, creator, duration):
        self.creator = creator
        self.duration = duration
    
    def describe(self):
        return f"Creator: {self.creator}, Duration: {self.duration}s"

class Music(AudioEntity):
    def __init__(self, creator, duration, name):
        super().__init__(creator, duration)
        self.name = name
    
    def describe(self):
        base_info = super().describe()
        return f"{base_info}, Track: {self.name}"

class Podcast(AudioEntity):
    def __init__(self, creator, duration, guest):
        super().__init__(creator, duration)
        self.guest = guest

    def describe(self):
        base_info = super().describe()
        return f"{base_info}, Guest: {self.guest}"

track = Music("Taylor Swift", 178, "Cruel Summer")
episode = Podcast("Lex Fridman", 7200, "Andrej Karpathy")

print(track.describe())
print(episode.describe())