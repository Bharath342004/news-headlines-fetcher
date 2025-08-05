# News Headlines Web Scraper

## 📌 What I Built
A simple web scraper using Python to collect top news headlines from BBC News.

## 💡 Why I Built It
To automate the process of fetching current news and practice web scraping using `requests` and `BeautifulSoup`.

## ⚙️ How It Works
- Sends a GET request to the BBC News homepage.
- Parses the HTML to extract `<h3>` tags which contain headlines.
- Saves the cleaned headlines to a `headlines.txt` file.