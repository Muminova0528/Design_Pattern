from song import Song
from playlist import Playlist


class PlaylistRunner:

    @staticmethod
    def main():

        playlist = Playlist()

        playlist.addSong(Song("Perfect", "Ed Sheeran", "4:23"))
        playlist.addSong(Song("Photograph", "Ed Sheeran", "4:18"))
        playlist.addSong(Song("Someone Like You", "Adele", "4:45"))
        playlist.addSong(Song("Let Her Go", "Passenger", "4:12"))
        playlist.addSong(Song("Until I Found You", "Stephen Sanchez", "2:57"))

        iterator = playlist.getIterator()

        print("MUSIC PLAYLIST")
        print("                            ")

        while iterator.hasNext():
            song = iterator.next()
            print(song)


if __name__ == "__main__":
    PlaylistRunner.main()