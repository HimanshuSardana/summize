import feedparser

def fetch_rss(url):
    feed = feedparser.parse(url)
    print(f"Feed title: {feed.feed.get('title', 'No title')}\n")

    for entry in feed.entries[:5]:  # Show first 5 entries
        print(f"Title: {entry.title}")
        print(f"Link: {entry.link}")
        print(f"Published: {entry.get('published', 'N/A')}")
        print()
        
if __name__ == "__main__":
    rss_url = "http://tamerlan.dev/rss"
    fetch_rss(rss_url)

