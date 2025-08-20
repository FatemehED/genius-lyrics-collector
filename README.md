# Genius Lyrics Collector

![Python](https://img.shields.io/badge/Python-3.6%2B-blue)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup-4.12.2-orange)
![Requests](https://img.shields.io/badge/Requests-2.31.0-green)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

A Python-based web scraping tool to automatically extract lyrics from Genius.com for all songs in an album. Quickly collect and save all lyrics without manual copying.

## 🚀 Features
- **Dual Script System**: Two complementary scripts for comprehensive lyrics extraction.
- **Automated Link Collection**: Gather all song URLs from any Genius album page.
- **Bulk Lyrics Extraction**: Download all lyrics at once to save time.
- **Clean Text Output**: Well-formatted lyrics stored in a single text file.

## 🛠️ Requirements
beautifulsoup4==4.12.2
requests==2.31.0
lxml==4.9.3

Install dependencies:
pip install -r requirements.txt

## 🏃 Usage

### 1. Collect Song Links
Run `link_collector.py` first to extract all song URLs from a Genius album page:

python link_collector.py

Modify the script with:
- The actual Genius album URL
- The appropriate regex pattern to match song links

### 2. Extract Lyrics
After collecting song URLs, run `genius_lyrics.py`:

python genius_lyrics.py

The script will:
- Process each song URL
- Extract and clean the lyrics
- Save them to `album_lyrics.txt` with proper formatting
- Display progress in the terminal

## ⚠️ Important Notes
- For **personal/educational use only**.
- Follow **Genius.com Terms of Service**.
- Website changes may require script updates.
- Always **respect artists' copyrights**.

## 📄 License
This project is licensed under the MIT License – see the `LICENSE` file for details.

## 🤝 Contributing
Contributions, issues, and feature requests are welcome! Feel free to check the issues page.
