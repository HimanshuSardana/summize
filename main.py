from src.reader import Reader

if __name__ == "__main__":
    # rss_url = "http://tamerlan.dev/rss"
    rss_url = "https://danluu.com/atom.xml"
    reader = Reader()
    reader.fetch_rss(rss_url)
