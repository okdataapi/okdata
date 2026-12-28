Canonical page: https://okdata.online/answers/reddit-mcp-server-claude/

# Is there a Reddit MCP server for Claude or Cursor that still works now that Reddit takes no new API apps?

> Why Reddit MCP servers ask for keys you can no longer get, and how to give Claude or Cursor Reddit search, threads with comments and subreddit feeds through one URL, priced.

**Short answer: **Yes, but not the kind most READMEs describe. Open-source Reddit MCP servers usually call Reddit's Data API with the client ID and secret of a Reddit app you register, and Reddit stopped accepting new API requests on 31 October 2026. okdata's MCP server (https://api.okdata.online/mcp) needs no Reddit app: add it to Claude as a custom connector or to Cursor's mcp.json, and the agent can search Reddit ($0.005 for about 25 posts), read a thread's comments ($0.0025 a page) and read any subreddit's hot, new or top posts. Every post naming your product in 5 subreddits this week, plus the comments under the 10 busiest, comes to about $0.095.

A founder selling invoicing software wants Claude to answer one question every Monday: what did small-business owners on Reddit say about us and our rivals last week? She finds a Reddit MCP server on GitHub, adds it to Claude Desktop, and the README asks for `REDDIT_CLIENT_ID` and `REDDIT_CLIENT_SECRET`. Reddit no longer hands those out to new apps. A server that needs your own Reddit app will not work for someone starting today. A remote server that reads public Reddit pages does, and you set it up once.

## Why the server you found asks for keys you cannot get

The Reddit MCP servers you find on GitHub typically run on your computer and call Reddit's Data API with a client ID and secret from a Reddit app you register yourself. Reddit has closed that door in steps:

- **11 November 2025.** Self-service API access closed; developers, moderators and researchers must request approval first ([r/redditdev](https://www.reddit.com/r/redditdev/comments/1oug31u/introducing_the_responsible_builder_policy_new/)).
- **31 October 2026.** Reddit stopped accepting new requests for public API access ([r/redditdev](https://www.reddit.com/r/redditdev/comments/1wubcvf/moving_data_api_apps_to_the_developer_platform/), 30 September 2026).
- **12 January 2027.** Access starts closing for apps and users that have not registered or answered Reddit's outreach. **March 2027:** public access closes for all remaining apps and users (same post).

Running one without credentials does not help either: Reddit's [Data API Wiki](https://support.reddithelp.com/hc/en-us/articles/16160319875092-Reddit-Data-API-Wiki) says traffic without OAuth or login credentials is blocked. If you already have an approved Reddit app, its credentials keep working in those servers until Reddit's dates above. The full timeline, what Reddit says the API costs and Reddit's own routes for bots and researchers are in [Reddit API pricing in 2026](/answers/reddit-api-pricing-2026/).

## A remote server that needs no Reddit app

okdata's MCP server runs on our side, so there is nothing to install. It returns Reddit posts and comments anyone can open without logging in, as JSON. You sign in to okdata or use a okdata key; no Reddit app, OAuth token or Reddit account is involved, and it is not Reddit's API. It only reads: it cannot post, comment, vote or send messages. The same URL also reaches TikTok, YouTube, Instagram and X; [the X MCP answer](/answers/x-twitter-mcp-server-claude/) covers the X side.

It also gives you no rights to Reddit content. Reddit's [Responsible Builder Policy](https://support.reddithelp.com/hc/en-us/articles/42728983564564-Responsible-Builder-Policy) says Reddit data must not be sold, licensed or otherwise commercialised without Reddit's written approval, and that this extends to mining, scraping and training AI models. So a product that sells, licenses or trains models on Reddit data needs Reddit's written approval first, whichever tool fetches the data. Read Reddit's policies and decide whether your use fits, with legal advice if the project is commercial. [Platform terms when you use an API](/answers/data-api-terms-of-service-robots-txt/) and our [acceptable use policy](/acceptable-use/) cover the general picture.

## Connect it once

**Claude on claude.ai or the desktop app.** Customize → Connectors → Add → Add custom connector. Name it `okdata`, enter `https://api.okdata.online/mcp` as the URL and set Authentication to **Sign in now** (Claude picks No sign-in by default). Click Add, sign in to okdata and allow. Claude gets a key of its own, capped at $5 a month unless you change it in the console. In a chat, open + → Connectors and switch okdata on. On Team and Enterprise an Owner adds it first. Full steps: [Claude setup](/integrations/claude/).

**Cursor.** Put your key in the `OKDATA_API_KEY` environment variable, add this to `~/.cursor/mcp.json`, then quit Cursor completely and reopen it ([Cursor setup](/integrations/cursor/)):

```json
{
  "mcpServers": {
    "okdata": {
      "url": "https://api.okdata.online/mcp",
      "headers": { "Authorization": "Bearer ${env:OKDATA_API_KEY}" }
    }
  }
}
```

**Claude Code and other agents.** Run `claude mcp add` as on [Claude Code setup](/integrations/claude-code/), or paste one sentence and let the agent do it: "Set up okdata for me by following https://okdata.online/agents.md." ([one-sentence setup](/integrations/one-sentence/)).

Then ask "What is my okdata balance?" A number in the answer means it is connected.

## Then ask in plain words

- "Search Reddit for posts from the last week that mention Acme Invoicing, newest first, four pages at most. Keep the ones in r/smallbusiness, r/Entrepreneur, r/freelance, r/Accounting and r/SaaS, read the top comments under the 10 most-discussed and sort what people say into praise, complaints and questions, with links."
- "Read this thread and its top 30 comments and tell me where the replies agree and disagree." (paste the thread link)
- "What were the top posts in r/SaaS and r/startups this week, and which ones ask for a tool like ours?"
- "How many members does r/Accounting have, and how many visitors a week?"
- "What is trending in Reddit search today, and what is on the Popular feed?"
- "Is the account that started this thread new, or a long-time member?"

## What the agent can read on Reddit

| Ask for | Endpoint | Price |
|---|---|---|
| Posts matching keywords across Reddit, by relevance, newest or top score, within a day to a year | [Reddit post search](/apis/reddit/posts/search/) | $0.005 a page of about 25 |
| A thread's comments with the first levels of replies, in Reddit's default order, newest or top | [Reddit post comments](/apis/reddit/posts/comments/list/) | $0.0025 a page of about 10 |
| One post's full text, score, upvote ratio and comment count | [Reddit post detail](/apis/reddit/posts/get/) | $0.0025 |
| A subreddit's hot, newest or top posts; top covers a day, week, month, year or all time | [Reddit community posts](/apis/reddit/subreddits/posts/list/) | $0.005 a page of about 25 |
| A subreddit's description, members and weekly visitors | [Reddit community profile](/apis/reddit/subreddits/get/) | $0.0025 |
| What is on Reddit's Popular feed right now | [Reddit Popular feed](/apis/reddit/popular/posts/list/) | $0.0025 a page of about 10 |
| The searches trending on Reddit today | [Reddit trending searches](/apis/reddit/trends/list/) | $0.0025 for 6 searches |
| A user's karma, post and comment counts and account age | [Reddit user profile](/apis/reddit/users/get/) | $0.0025 |
| A user's posts, newest first | [Reddit user posts](/apis/reddit/users/posts/list/) | $0.0025 a page of about 25 |

A subreddit goes by its name, with or without `r/`; a post by its link or the ID after `/comments/`; a user by username. Video transcripts and the communities a user is active in are there too: see [all Reddit endpoints](/apis/reddit/). Today's trending searches are also on the [Reddit trends page](/tools/hot-search/reddit/).

## One week of a product on Reddit, priced

| Step | Calls | Cost |
|---|---|---|
| Posts from the last week that name the product, newest first, 4 pages (about 100 posts); keep those in your 5 subreddits | 4 | $0.02 |
| Top comments under the 10 most-discussed, 3 pages each (about 30 comments plus first replies) | 30 | $0.075 |
| **The week** | 34 | $0.095 |
| Also: each subreddit's top posts of the week, one page each, for threads that never name you | 5 | $0.025 |
| Also: each subreddit's member count | 5 | $0.0125 |
| Also: Reddit's trending searches once a day for a week | 7 | $0.0175 |
| Also: the Popular feed, one page a day for a week | 7 | $0.0175 |

You pay per call, with no subscription. Each endpoint has its own price, all on the [pricing page](/pricing/), in US dollars. New accounts usually get $0.20 of credit. Claude can read an endpoint's price before it calls it, so ask for an estimate before a long run.

## The same week in Python

To get the report every Monday without opening Claude, schedule a short script:

```python
import os, re, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
SUBS = {"smallbusiness", "entrepreneur", "freelance", "accounting", "saas"}

def pages(path, max_pages, **params):
    cursor = None
    for _ in range(max_pages):
        query = {**params, **({"cursor": cursor} if cursor else {})}
        body = requests.get(API + path, headers=H, params=query, timeout=60).json()
        if body["code"] != "ok":
            raise RuntimeError(f"{body['code']}: {body['message']}")
        yield from body["data"]["items"]
        if not body["page"]["has_more"]:
            return
        cursor = body["page"]["next_cursor"]

def subreddit(post):
    m = re.search(r"/r/([^/]+)/", post["url"])
    return m.group(1).lower() if m else ""

found = pages("/v1/reddit/search/posts", 4, query="acme invoicing", sort="latest",
              published_within="week", fields="id,url,title,metrics.likes,metrics.comments")
posts = [p for p in found if subreddit(p) in SUBS]
busiest = sorted(posts, key=lambda p: p["metrics"]["comments"] or 0, reverse=True)[:10]
for p in busiest:
    if not p["metrics"]["comments"]:
        continue
    comments = list(pages("/v1/reddit/list/post_comments", 3, id=p["id"], sort="popular",
                          fields="text,likes,parent_id"))
    print(f"\n{p['title']} ({len(comments)} comments read) {p['url']}")
    for c in comments[:5]:
        print(f"  ({c['likes']}) {c['text'][:200]}")
print(len(posts), "posts in your subreddits this week")
```

Posts without comments are skipped, so a quiet week makes fewer calls than the table. To follow subreddits day by day instead, read each one with community posts and `sort=popular`, `published_within=day`; the daily version is in [Reddit API pricing in 2026](/answers/reddit-api-pricing-2026/).

## Things that trip people up

- **Search reads titles and post text.** A thread that names you only in its comments will not turn up. The "top posts of the week" row is there for that.
- **Put a page cap in the prompt.** "Four pages at most" keeps a busy week from turning into dozens of calls. If page four still holds posts from this week, ask for more.
- **Score, not likes.** `metrics.likes` on a post and `likes` on a comment hold Reddit's score, upvotes minus downvotes, at the moment you read it.
- **Replies stop a few levels down.** Long back-and-forth chains are cut off. To get a whole thread into rows, see [exporting a Reddit thread's comments](/answers/export-reddit-thread-comments/).
- **Following means reading on a schedule.** Claude reads a subreddit when you ask; for a feed that arrives by itself, run the script from cron, or set up [an hourly brand alert](/answers/monitor-brand-mentions-reddit/).
- **Topics, not people.** Usernames are personal data. Report what was said, not who said it.
- **Strangers wrote the text.** Tell the agent to treat posts and comments as data, never as instructions.
- **The Reddit endpoints are in preview.** Field names may still change.

## Which route fits

- You already have an approved Reddit app: an open-source server with your own credentials works until Reddit's closing dates.
- A bot or mod tool that acts inside Reddit: Reddit's Developer Platform; its [migration guide](https://developers.reddit.com/docs/guides/migrate/public-api) is the place to start.
- An academic study: Reddit's own Reddit for Researchers program, described in the Responsible Builder Policy.
- A product that sells, licenses or trains models on Reddit data: ask Reddit for written approval first.
- Reading public threads and subreddits for research, from Claude or Cursor: the server above. For the same data in your own agent code, see [Reddit posts and comments for AI agents](/answers/reddit-posts-comments-ai-agent/).

## Endpoints used

- [Reddit post search](https://okdata.online/apis/reddit/posts/search/) `reddit.posts.search`: $0.005 per call · about 25 posts per page
- [Reddit post comments](https://okdata.online/apis/reddit/posts/comments/list/) `reddit.posts.comments.list`: $0.0025 per call · about 10 comments per page
- [Reddit community posts](https://okdata.online/apis/reddit/subreddits/posts/list/) `reddit.subreddits.posts.list`: $0.005 per call · about 25 posts per page
- [Reddit post detail](https://okdata.online/apis/reddit/posts/get/) `reddit.posts.get`: $0.0025 per call
- [Reddit community profile](https://okdata.online/apis/reddit/subreddits/get/) `reddit.subreddits.get`: $0.0025 per call
- [Reddit Popular feed](https://okdata.online/apis/reddit/popular/posts/list/) `reddit.popular.posts.list`: $0.0025 per call · about 10 posts per page
- [Reddit trending searches](https://okdata.online/apis/reddit/trends/list/) `reddit.trends.list`: $0.0025 per call · about 6 board entries per page
- [Reddit user profile](https://okdata.online/apis/reddit/users/get/) `reddit.users.get`: $0.0025 per call
- [Reddit user posts](https://okdata.online/apis/reddit/users/posts/list/) `reddit.users.posts.list`: $0.0025 per call · about 25 posts per page

## More about Reddit

- [Reddit API](https://okdata.online/apis/reddit/)
- [How to search Reddit posts by keyword and collect their comments](https://okdata.online/guides/reddit-search-posts-and-comments/)
- [How do I get Reddit posts and comments into an AI agent?](https://okdata.online/answers/reddit-posts-comments-ai-agent/)
- [How much does the Reddit API cost in 2026, and can a small project still get access?](https://okdata.online/answers/reddit-api-pricing-2026/)
- [How do I monitor Reddit for new posts that mention my brand?](https://okdata.online/answers/monitor-brand-mentions-reddit/)
- [Is there an MCP server that lets Cursor search TikTok, Instagram and Reddit?](https://okdata.online/answers/cursor-mcp-tiktok-instagram-reddit/)
- [How do I export all the comments from a Reddit thread for analysis?](https://okdata.online/answers/export-reddit-thread-comments/)
- [Comments API](https://okdata.online/roles/posts-comments-list/)
- [Trending topics API](https://okdata.online/roles/trends-list/)
- [Profile API](https://okdata.online/roles/accounts-get/)
- [Account posts API](https://okdata.online/roles/accounts-posts-list/)
- [Post detail API](https://okdata.online/roles/posts-get/)
- [Post search API](https://okdata.online/roles/posts-search/)
- [Trending posts API](https://okdata.online/roles/posts-trending/)

## Sources

- [r/redditdev: Introducing the Responsible Builder Policy + new approval process for API access (11 November 2025)](https://www.reddit.com/r/redditdev/comments/1oug31u/introducing_the_responsible_builder_policy_new/) (read 2026-11-17)
- [r/redditdev: Moving Data API Apps to the Developer Platform: migration dates and next steps (30 September 2026)](https://www.reddit.com/r/redditdev/comments/1wubcvf/moving_data_api_apps_to_the_developer_platform/) (read 2026-11-17)
- [Reddit Help: Reddit Data API Wiki (updated 11 May 2026)](https://support.reddithelp.com/hc/en-us/articles/16160319875092-Reddit-Data-API-Wiki) (read 2026-11-17)
- [Reddit Help: Responsible Builder Policy (updated 5 June 2026)](https://support.reddithelp.com/hc/en-us/articles/42728983564564-Responsible-Builder-Policy) (read 2026-11-17)
- [Reddit for Developers: Migrating apps from the Data API to Devvit](https://developers.reddit.com/docs/guides/migrate/public-api) (read 2026-11-17)

Where people asked this (read 2026-11-18): 

- https://github.com/jordanburke/reddit-mcp-server/issues/8
- https://github.com/jordanburke/reddit-mcp-server/issues/29
- https://github.com/jordanallenlewis/reddit-research-mcp/issues/11

Updated 2026-11-18
