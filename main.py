import requests
from bs4 import BeautifulSoup
import feedparser

def fetch_article_text(url):
    resp = requests.get(url)
    soup = BeautifulSoup(resp.text, "lxml")

    print(soup)
    
    # paragraphs = [p.get_text() for p in soup.find_all("p")]
    # return "\n".join(paragraphs)

def fetch_rss(url):
    feed = feedparser.parse(url)
    for entry in feed.entries[:3]:
        print(f"Title: {entry.title}")
        print(f"Link: {entry.link}")
        try:
            text = fetch_article_text(entry.link)
            print("Full text:\n", text[:500], "...\n")
            with open(f"{entry.title[:30].replace(' ', '_')}.txt", "w", encoding="utf-8") as f:
                f.write(text)
        except Exception as e:
            print("Error fetching:", e)
        print("-" * 80)

if __name__ == "__main__":
    rss_url = "http://tamerlan.dev/rss"
    fetch_rss(rss_url)



