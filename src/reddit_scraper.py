import praw
import time
from datetime import datetime, timezone
import os
from dotenv import load_dotenv

load_dotenv()

reddit = praw.Reddit(
    user_agent="Comment Extraction (by u/YourName)",
    client_id=os.getenv("REDDIT_CLIENT_ID"),
    client_secret=os.getenv("REDDIT_CLIENT_SECRET")
)

def fetch_reddit_posts(query):
    from googlesearch import search

    user_query = f"{query} site:reddit.com"
    urls = list(search(user_query, num_results=5))
    
    posts_data = []
    for url in urls:
        try:
            submission = reddit.submission(url=url)
            submission.comments.replace_more(limit=0)
            reviews = []
            for comment in submission.comments:
                reviews.append({
                    "author": str(comment.author),
                    "text": comment.body,
                    "score": comment.score,
                    "timestamp": datetime.fromtimestamp(comment.created_utc, tz=timezone.utc).strftime('%Y-%m-%d %H:%M:%S')
                })
            posts_data.append({
                "post_title": submission.title,
                "post_url": url,
                "reviews": reviews
            })
            time.sleep(1)
        except Exception as e:
            print(f"Error processing {url}: {e}")
    return posts_data
