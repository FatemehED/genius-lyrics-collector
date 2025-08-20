import requests
import re

album_url = "https://genius.com/albums/---------"
page = requests.get(album_url).text

song_links = re.findall(r' your genius link here -[\w\-]+-lyrics', page)
song_links = list(dict.fromkeys(song_links))

print(f"✅ number of the songs: {len(song_links)}")
for idx, link in enumerate(song_links, start=1):
    print(f"{idx}. {link}")
