import lyricsgenius
import os

genius = lyricsgenius.Genius("token")

artist = genius.search_artist("Artist", max_songs=50, sort="title")

os.makedirs("Lyrics", exist_ok=True)

for song in artist.songs:
    filename = f"Lyrics/{song.title}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(song.lyrics)
