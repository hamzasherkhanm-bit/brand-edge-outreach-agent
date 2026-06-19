import praw

reddit = praw.Reddit(
    client_id="YOUR_CLIENT_ID",
    client_secret="YOUR_CLIENT_SECRET",
    user_agent="BrandEdgeOutreachAgent"
)

def get_posts():
    results = []

    subreddits = [
        "jobs",
        "careerguidance",
        "cscareerquestions",
        "layoffs",
        "Entrepreneur",
        "smallbusiness"
    ]

    keywords = [
        "looking for",
        "need help",
        "recommend",
        "struggling",
        "problem",
        "frustrated"
    ]

    for subreddit in subreddits:
        for post in reddit.subreddit(subreddit).hot(limit=50):

            title = post.title.lower()

            if any(keyword in title for keyword in keywords):
                results.append({
                    "title": post.title,
                    "subreddit": subreddit,
                    "url": "https://reddit.com" + post.permalink
                })

    return results