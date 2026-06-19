posts = [
    {
        "title": "Laid off from Meta after 4 years",
        "community": "r/layoffs"
    },
    {
        "title": "6 months unemployed senior SWE",
        "community": "r/cscareerquestions"
    }
]

print("=== AI Outreach Agent ===\n")

for post in posts:
    print("Found Lead:")
    print("Title:", post["title"])
    print("Community:", post["community"])
    print()