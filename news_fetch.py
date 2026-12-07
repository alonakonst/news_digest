import feedparser
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

CPH = ZoneInfo("Europe/Copenhagen")
FEED_URL = "https://ing.dk/rss"


def published_local(entry):
    """Convert the article's UTC date to Danish time."""
    utc_time = datetime(*entry.published_parsed[:6], tzinfo=timezone.utc)
    return utc_time.astimezone(CPH)


def get_yesterday_news():
    """Fetch the feed and return only yesterday's articles."""
    feed = feedparser.parse(FEED_URL)

    today_start = datetime.now(CPH).replace(hour=0, minute=0, second=0, microsecond=0)
    yesterday_start = today_start - timedelta(days=1)

    return [
        entry
        for entry in feed.entries
        if entry.get("published_parsed")
        and yesterday_start <= published_local(entry) < today_start
    ]


if __name__ == "__main__":
    news = get_yesterday_news()
    print("Articles from yesterday:", len(news))
    for entry in news:
        print(entry.get("title", "no title"))