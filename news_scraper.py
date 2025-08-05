import requests

# Put your NewsAPI key here (replace the string below)
API_KEY = 'e6399ced14ac4658884f1a4e5a86b217'

def fetch_headlines():
    url = f'https://newsapi.org/v2/top-headlines?country=us&apiKey={API_KEY}'
    response = requests.get(url)

    if response.status_code != 200:
        print(f"Failed to fetch news: HTTP {response.status_code}")
        print(response.text)
        return

    data = response.json()

    if data.get('status') != 'ok':
        print(f"API error: {data.get('message')}")
        return

    articles = data.get('articles', [])

    if not articles:
        print("No articles found.")
        return

    with open('headlines.txt', 'w', encoding='utf-8') as file:
        for idx, article in enumerate(articles[:10], start=1):  # Top 10 headlines
            title = article.get('title', 'No Title')
            file.write(f"{idx}. {title}\n")

    print("Headlines saved to headlines.txt")

if __name__ == '__main__':
    fetch_headlines()
