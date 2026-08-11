import feedparser
from urllib.parse import quote


def get_news(topic="technology"):

    topic = quote(topic)


    url = (
        "https://news.google.com/rss/search?"
        f"q={topic}"
        "&hl=en-US&gl=US&ceid=US:en"
    )


    feed = feedparser.parse(url)


    if not feed.entries:
        return "No news found."


    news_list = []


    for item in feed.entries[:5]:

        news_list.append(
            item.title
        )


    return "\n".join(news_list)



if __name__ == "__main__":

    print(get_news())