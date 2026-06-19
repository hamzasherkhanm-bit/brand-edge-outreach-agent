# Brand Edge Outreach Agent

## Overview

This project is being built to automate the process of finding relevant online posts for outreach.

The application searches selected communities, identifies posts that match specific criteria, and prepares them for review instead of requiring manual searching.

The goal is to reduce the time spent looking for outreach opportunities while improving the quality of leads.

---

## Features

- Search selected online communities
- Find posts that match target keywords
- Filter and organize results
- Score posts for relevance
- Save qualified leads
- Generate daily summaries
- Easy to expand with additional platforms

---

## Platforms

- Reddit
- LinkedIn
- X (Twitter)
- TikTok
- Instagram
- YouTube
- Substack

---

## Tech Stack

- Python
- PRAW
- Anthropic API
- Notion API
- Resend API

---

## Project Structure

```
brand-edge-outreach-agent/
│
├── models/
├── services/
├── utils/
├── tests/
├── logs/
│
├── config.py
├── main.py
├── requirements.txt
├── README.md
└── .env.example
```

---

## Setup

1. Clone the repository.
2. Install the required packages.

```
pip install -r requirements.txt
```

3. Create a `.env` file using `.env.example`.

4. Add the required API credentials.

5. Run the application.

```
python main.py
```