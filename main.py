import requests
from bs4 import BeautifulSoup
import feedparser
import re

def html_to_markdown(html: str, site_url: str) -> str:
    text = html

    text = re.sub(r'\n', ' ', text)

    text = re.sub(r'<script.*?>.*?</script>', '', text, flags=re.DOTALL | re.IGNORECASE)
    text = re.sub(r'<style.*?>.*?</style>', '', text, flags=re.DOTALL | re.IGNORECASE)

    # Headings <h1> to <h6>
    for i in range(6, 0, -1):
        text = re.sub(
            rf'<h{i}.*?>(.*?)</h{i}>', 
            lambda m: f"{'#' * i} {m.group(1).strip()}\n\n", 
            text, flags=re.IGNORECASE
        )

    def replace_img_tag(match: re.Match) -> str:
        src = match.group(1)
        if src.startswith('/'):
            base_url = re.sub(r'(\/[^\/]*(\.xml|\.rss))$', '', site_url)
            src = base_url + src
        return f'![Image]({src})'

    text = re.sub(r'<b>(.*?)</b>', r'**\1**', text, flags=re.IGNORECASE)
    text = re.sub(r'<strong>(.*?)</strong>', r'**\1**', text, flags=re.IGNORECASE)
    text = re.sub(r'<i>(.*?)</i>', r'*\1*', text, flags=re.IGNORECASE)
    text = re.sub(r'<em>(.*?)</em>', r'*\1*', text, flags=re.IGNORECASE)

    text = re.sub(r'<pre.*?>(.*?)</pre>', lambda m: f"\n```\n{m.group(1).strip()}\n```\n", text, flags=re.DOTALL | re.IGNORECASE)

    text = re.sub(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', r'[\2](\1)', text, flags=re.IGNORECASE)
    text = re.sub(r'<img [^>]*src="([^"]+)"[^>]*>', replace_img_tag, text, flags=re.IGNORECASE)
    text = re.sub(r'<p.*?>(.*?)</p>', r'\1\n\n', text, flags=re.IGNORECASE)
    text = re.sub(r'<[^>]+>', '', text)
    text = text.replace('&nbsp;', ' ').replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>')
    # text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip()


def fetch_article_text(url: str, site_url: str) -> str:
    resp = requests.get(url)
    soup = BeautifulSoup(resp.text, "lxml")

    return html_to_markdown(str(soup), site_url)

def fetch_rss(url: str):
    feed = feedparser.parse(url)
    for entry in feed.entries[:3]:
        print(f"Title: {entry.title}")
        print(f"Link: {entry.link}")
        try:
            text = fetch_article_text(entry.link, url)
            print("Full text:\n", text[:500], "...\n")
            safe_title = str(entry.title)[:30].replace(' ', '_').replace('/', '_')
            with open(f"{safe_title}.md", "w", encoding="utf-8") as f:
                f.write(text)
        except Exception as e:
            print("Error fetching:", e)
        print("-" * 80)

if __name__ == "__main__":
    rss_url = "http://tamerlan.dev/rss"
    # rss_url = "https://danluu.com/atom.xml"
    fetch_rss(rss_url)



