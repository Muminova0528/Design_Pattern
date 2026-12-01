from iterator import Iterator


class SongIterator(Iterator):

    def __init__(self, songs):
        self.songs = songs
        self.index = 0

    def hasNext(self):
        return self.index < len(self.songs)

    def next(self):
        if self.hasNext():
            song = self.songs[self.index]
            self.index += 1
            return song

        return None