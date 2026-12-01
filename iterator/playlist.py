from collection import Collection
from song_iterator import SongIterator


class Playlist(Collection):

    def __init__(self):
        self.__songs = []

    def addSong(self, song):
        self.__songs.append(song)

    def getIterator(self):
        return SongIterator(self.__songs)