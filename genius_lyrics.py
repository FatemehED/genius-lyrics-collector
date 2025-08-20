import requests
from bs4 import BeautifulSoup

song_links = [
    "song links from genuis"
]

with open("album_lyrics.txt", "w") as f:
    for idx, link in enumerate(song_links, start=1):
        page = requests.get(link).text
        soup = BeautifulSoup(page, "html.parser")


        lyrics_divs = soup.find_all("div", class_=lambda x: x and "Lyrics__Container" in x)
        lyrics_text = "\n".join(div.get_text(separator="\n").strip() for div in lyrics_divs)


        title = link.split("com/")[1].replace("-", " ").replace("lyrics", "").title()

        f.write(f"{idx}. {title}\n")
        f.write(lyrics_text if lyrics_text else "sorry not found")
        f.write("\n" + "-"*50 + "\n")

        print(f" Added✔: {title}")

print("All the lyrics are in album_lyrics.txt file now!🎉 ")
