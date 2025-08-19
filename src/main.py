from reddit_scraper import fetch_reddit_posts
from embeddings import get_relevant_reviews
from vibe_generator import generate_vibes

if __name__ == "__main__":
    query = input("Hey! What are you looking for? ")

    posts = fetch_reddit_posts(query)              # Step 1: get reddit posts
    reviews = get_relevant_reviews(query, posts)  # Step 2: find best reviews
    vibes = generate_vibes(query, reviews)        # Step 3: generate vibe cards

    print(vibes)
