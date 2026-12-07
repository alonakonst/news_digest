from news_fetch import get_yesterday_news, published_local
from emailer import send_email


def format_digest(articles):
    lines = ["These are recent news:", ""]

    for entry in articles:
        lines.append(entry.get("title", "no title"))
        lines.append(entry.get("summary", ""))
        lines.append("")   

    return "\n".join(lines)
    

def main():
    articles = get_yesterday_news()
    body = format_digest(articles)
    send_email("Yesterday's news", body)
    #print(f"Sent digest with {len(articles)} articles")


if __name__ == "__main__":
    main()