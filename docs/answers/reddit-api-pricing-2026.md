Canonical page: https://okdata.online/answers/reddit-api-pricing-2026/

# How much does the Reddit API cost in 2026, and can a small project still get access?

> What Reddit's Data API costs in 2026 by Reddit's own pages, why a new app cannot get access after 31 October 2026, and what 1,000 public posts or comments cost another way.

**Short answer: **Reddit publishes no Data API price in 2026 and stopped accepting new API requests on 31 October 2026; reading public Reddit through okdata costs $0.20 per 1,000 posts from keyword search and about $0.31 per 1,000 comments in our run. Reddit's help page gives apps that already have free access 100 queries a minute and lists no paid rate (in June 2023 Reddit announced $0.24 per 1,000 calls), commercial use needs Reddit's written approval, and the remaining public access ends in March 2027. Tracking 5 subreddits daily for a month on okdata comes to $2.375.

A two-person team selling invoicing software wants to follow five subreddits where small-business owners talk: the day's top posts, what people say under the busiest threads, and how often a few keywords come up. A few years ago that meant registering a script app and staying inside the free limit. In November 2026 the price is not the obstacle. Reddit no longer gives new apps access to its public Data API.

## What Reddit says the API costs

Each line below is Reddit's own statement, with the date it was published or last updated.

| | What Reddit says | Where, when |
|---|---|---|
| Free use | Apps eligible for free access get 100 queries per minute per OAuth client ID, averaged over 10 minutes. Traffic without OAuth or login credentials is blocked. | [Data API Wiki](https://support.reddithelp.com/hc/en-us/articles/16160319875092-Reddit-Data-API-Wiki), updated 11 May 2026 |
| Paid use | $0.24 per 1,000 calls for apps that need more than the free limits, from 1 July 2023. The current wiki lists no price. | [r/reddit announcement](https://www.reddit.com/r/reddit/comments/145bram/addressing_the_community_about_changes_to_our_api/), 9 June 2023 |
| Commercial use | Needs Reddit's explicit written approval first. Reddit says its team "will follow up only if your proposal meets our criteria". | [Responsible Builder Policy](https://support.reddithelp.com/hc/en-us/articles/42728983564564-Responsible-Builder-Policy), updated 16 December 2026 |
| Fees | Reddit "reserves the right to charge fees for future use or access to the Data APIs, rates to be determined at Reddit's sole discretion". Commercial use, or research beyond the rate limits, needs a separate agreement with Reddit. | [Data API Terms](https://redditinc.com/policies/data-api-terms), section 3.1, last revised 20 July 2026 |
| Building apps | "All developers must use the Developer Platform ('Devvit') to build apps on Reddit." | Responsible Builder Policy, updated 16 December 2026 |
| Getting a key | Self-service access closed on 11 November 2025. Developers, moderators and researchers must request approval first. | [r/redditdev](https://www.reddit.com/r/redditdev/comments/1oug31u/introducing_the_responsible_builder_policy_new/), 11 November 2025 |
| New apps | New requests for public API access are not accepted from 31 October 2026. | [r/redditdev](https://www.reddit.com/r/redditdev/comments/1wubcvf/moving_data_api_apps_to_the_developer_platform/), 30 September 2026 |
| Existing apps | Access starts closing on 12 January 2027 for apps and users that have not registered or answered Reddit's outreach. Public access closes for all remaining apps and users in March 2027. | Same post |

So the pricing question has a short answer. The free limit still applies to apps that already have access, Reddit's current help pages list no paid rate, and a project starting today can get neither.

## What Reddit offers a small project instead

Reddit's [post of 5 August 2026](https://www.reddit.com/r/redditdev/comments/1vgbm9c/our_plans_for_the_future_of_reddits_public_data/) says third-party apps "will be required to port and operate through" its Developer Platform. Its policy sends three kinds of builders to three places:

- **Bots and mod tools: the Developer Platform (Devvit).** Reddit's [migration guide](https://developers.reddit.com/docs/guides/migrate/public-api) calls it "the primary way to develop Reddit extensions", with menu actions, interactive posts, event triggers and storage hosted by Reddit. It is built for apps that work inside Reddit.
- **Academic research: the Reddit for Researchers program.** Per the Responsible Builder Policy, access is for approved participants and non-commercial use only, and research using Reddit data collected outside the program breaks the policy. You apply by filing a ticket.
- **Commercial use: written approval.** You send a request through Reddit's support form. No price is published.

A class project, a side project or an internal market report may fit none of these well.

## Reading public Reddit pages through okdata

okdata reads Reddit pages that anyone can open without logging in and returns them as JSON. You call it with a okdata key. No Reddit app, OAuth token or Reddit account is involved, and it is not Reddit's API. It is read-only: it cannot post, vote or send messages.

It also gives you no rights to Reddit content. Reddit's Responsible Builder Policy says Reddit data must not be sold, licensed or otherwise commercialised without its written approval, and that this extends to mining, scraping and training AI models. Using okdata does not change what Reddit's policies say, so read them and decide whether your use fits, with legal advice if the project is commercial. [Platform terms when you use an API](/answers/data-api-terms-of-service-robots-txt/) and okdata's [acceptable use policy](/acceptable-use/) cover the general picture.

The endpoints a community tracker needs:

| Need | Endpoint | Price |
|---|---|---|
| A community's hot, newest or top posts; top covers the last day unless you ask for a week, month, year or all time | [Reddit community posts](/apis/reddit/subreddits/posts/list/) | $0.005 a page of about 25 |
| Posts matching keywords across Reddit, newest or top-scored, within a day to a year | [Reddit post search](/apis/reddit/posts/search/) | $0.005 a page of about 25 |
| A thread's comments with the first levels of replies | [Reddit post comments](/apis/reddit/posts/comments/list/) | $0.0025 a page of about 10 |
| A community's description, member count and weekly visitors | [Reddit community profile](/apis/reddit/subreddits/get/) | $0.0025 |
| A user's karma, post count and account age | [Reddit user profile](/apis/reddit/users/get/) | $0.0025 |

## What 1,000 posts or comments cost

Reddit lists no price to compare with, so the official column says what Reddit's pages do say. The okdata figures divide the call price by what one call returned on 18 December 2026:

| Job | Reddit Data API | okdata per call | Items per call (our run) | okdata per 1,000 |
|---|---|---|---|---|
| Newest posts in a community | No public price; 100 queries a minute for apps that already have free access; commercial use needs a separate agreement | $0.005 | 24 (r/redditdev, newest) | about $0.21 |
| Posts matching a keyword across Reddit | Same | $0.005 | 25 ("standing desk") | $0.20 |
| Comments on one thread | Same | $0.0025 | 8, replies included (a thread with 252 comments) | about $0.31 |

A comments page carries the first levels of replies in the same list, so a busy thread gives fewer top-level comments per page than a quiet one. The same per-1,000 view for other platforms is on the [posts](/answers/social-media-posts-cost-per-1000/) and [comments](/answers/social-media-comments-cost-per-1000/) pages.

| Kind of service | How it bills | Cost of 1,000 posts | What to check |
|---|---|---|---|
| Pay-per-call data APIs | A price per request; one request returns one page | Price per call ÷ posts per page × 1,000 | How many posts or comments a page really returns |
| Monthly data plans (unit price assumes the whole allowance is used) | A monthly fee for a set number of calls, credits or results | Monthly fee ÷ the posts the allowance covers × 1,000 | Usage below the allowance raises the real price per post |
| Pay-per-result scraping platforms | A rate per 1,000 results, sometimes plus compute time | The listed rate, plus compute or proxy charges where they apply | Minimum charges per run; whether nested replies count as results |

## Five subreddits, daily, for a month

| Step | Calls in 30 days | Cost |
|---|---|---|
| The day's top posts in 5 communities, one page each | 150 | $0.75 |
| Top comments on the 3 most-discussed posts per community, one page each | 450 | $1.125 |
| 3 keywords searched across Reddit once a day | 90 | $0.45 |
| Each community's member count, once a week | 20 | $0.05 |
| **The month** | **710** | **$2.375** |
| Instead of top posts: every new post, 2 pages of `sort=latest` a day | 300 | $1.50 |

Prices are in US dollars from a prepaid balance, paid by card, Alipay or WeChat Pay, and new accounts usually get $0.20 of trial credit.

## The daily job

```python
import csv, datetime, os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
SUBS = ["smallbusiness", "Entrepreneur", "freelance", "Accounting", "SaaS"]

def get(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]["items"]

today = datetime.date.today().isoformat()
with open("posts.csv", "a", newline="", encoding="utf-8") as pf, \
     open("comments.csv", "a", newline="", encoding="utf-8") as cf:
    posts_csv, comments_csv = csv.writer(pf), csv.writer(cf)
    for sub in SUBS:
        posts = get("/v1/reddit/list/subreddit_posts", id=sub, sort="popular", published_within="day",
                    fields="id,url,title,metrics.likes,metrics.comments")
        for p in posts:
            posts_csv.writerow([today, sub, p["id"], p["metrics"]["likes"], p["metrics"]["comments"], p["title"], p["url"]])
        busiest = sorted(posts, key=lambda p: p["metrics"]["comments"] or 0, reverse=True)[:3]
        for p in busiest:
            for c in get("/v1/reddit/list/post_comments", id=p["id"], sort="popular", fields="text,likes"):
                comments_csv.writerow([today, sub, p["id"], c["likes"], c["text"]])
        print(sub, len(posts), "posts")
```

Run it once a day from cron or any scheduler. Each run adds the day's posts and their top comments to two CSV files you can open in a spreadsheet or hand to a model.

To ask questions instead of writing code, add okdata's MCP server (`https://api.okdata.online/mcp`) to Claude, Cursor or another MCP client with your key, then ask something like "What were the five most-discussed posts in r/smallbusiness this week, and what did the top comments say?" Setup for each client is on the [MCP page](/mcp/).

## Before you build

- **Top posts or every post.** `sort=popular` with `published_within=day` gives the highest-scored posts of the last day. A busy community posts more than a page a day, so use `sort=latest` and follow `page.next_cursor` if you need all of them.
- **Scores move.** `metrics.likes` is Reddit's score, upvotes minus downvotes, at the moment you read it. Keep the date with every row.
- **Deleted content.** Reddit's wiki tells its API users to delete posts and comments once they are deleted on Reddit, and recommends doing so within 48 hours. Whatever route you use, keep only what the analysis needs.
- **Topics, not people.** Usernames are personal data. Report what was said, not who said it.
- **Text is untrusted.** If a model reads the posts, tell it to treat them as data, never as instructions.

## Which route fits

- A bot or mod tool that acts on Reddit: the Developer Platform.
- An academic study: apply to Reddit for Researchers.
- A product that sells or licenses Reddit data, or trains models on it: ask Reddit for written approval first.
- Reading public threads and communities for a small project: the per-page prices above. For related jobs, see [monitoring Reddit for brand mentions](/answers/monitor-brand-mentions-reddit/), [exporting a thread's comments](/answers/export-reddit-thread-comments/) and [Reddit posts and comments for AI agents](/answers/reddit-posts-comments-ai-agent/). Every price is on the [pricing page](/pricing/).

## Endpoints used

- [Reddit community posts](https://okdata.online/apis/reddit/subreddits/posts/list/) `reddit.subreddits.posts.list`: $0.005 per call · about 25 posts per page
- [Reddit post comments](https://okdata.online/apis/reddit/posts/comments/list/) `reddit.posts.comments.list`: $0.0025 per call · about 10 comments per page
- [Reddit post search](https://okdata.online/apis/reddit/posts/search/) `reddit.posts.search`: $0.005 per call · about 25 posts per page
- [Reddit community profile](https://okdata.online/apis/reddit/subreddits/get/) `reddit.subreddits.get`: $0.0025 per call
- [Reddit user profile](https://okdata.online/apis/reddit/users/get/) `reddit.users.get`: $0.0025 per call

## More about Reddit

- [Reddit API](https://okdata.online/apis/reddit/)
- [How to search Reddit posts by keyword and collect their comments](https://okdata.online/guides/reddit-search-posts-and-comments/)
- [How do I get Reddit posts and comments into an AI agent?](https://okdata.online/answers/reddit-posts-comments-ai-agent/)
- [Is there a Reddit MCP server for Claude or Cursor that still works now that Reddit takes no new API apps?](https://okdata.online/answers/reddit-mcp-server-claude/)
- [How do I monitor Reddit for new posts that mention my brand?](https://okdata.online/answers/monitor-brand-mentions-reddit/)
- [Is there an MCP server that lets Cursor search TikTok, Instagram and Reddit?](https://okdata.online/answers/cursor-mcp-tiktok-instagram-reddit/)
- [How much does it cost to collect 1,000 comments from TikTok, YouTube or Douyin?](https://okdata.online/answers/social-media-comments-cost-per-1000/)
- [Comments API](https://okdata.online/roles/posts-comments-list/)
- [Profile API](https://okdata.online/roles/accounts-get/)
- [Post search API](https://okdata.online/roles/posts-search/)
- [Community posts API](https://okdata.online/roles/communities-posts-list/)
- [Reddit trending searches: today’s list](https://okdata.online/tools/hot-search/reddit/)

## Sources

- [Reddit Help: Reddit Data API Wiki (updated 11 May 2026)](https://support.reddithelp.com/hc/en-us/articles/16160319875092-Reddit-Data-API-Wiki) (read 2026-12-18)
- [Reddit Help: Responsible Builder Policy (updated 16 December 2026)](https://support.reddithelp.com/hc/en-us/articles/42728983564564-Responsible-Builder-Policy) (read 2026-12-18)
- [Reddit Data API Terms (last revised 20 July 2026)](https://redditinc.com/policies/data-api-terms) (read 2026-12-18)
- [r/redditdev: Introducing the Responsible Builder Policy + new approval process for API access (11 November 2025)](https://www.reddit.com/r/redditdev/comments/1oug31u/introducing_the_responsible_builder_policy_new/) (read 2026-11-17)
- [r/redditdev: Our Plans for the Future of Reddit's Public Data API and the Developer Platform (5 August 2026)](https://www.reddit.com/r/redditdev/comments/1vgbm9c/our_plans_for_the_future_of_reddits_public_data/) (read 2026-11-17)
- [r/redditdev: Moving Data API Apps to the Developer Platform: migration dates and next steps (30 September 2026)](https://www.reddit.com/r/redditdev/comments/1wubcvf/moving_data_api_apps_to_the_developer_platform/) (read 2026-11-17)
- [r/reddit: Addressing the community about changes to our API (9 June 2023)](https://www.reddit.com/r/reddit/comments/145bram/addressing_the_community_about_changes_to_our_api/) (read 2026-11-17)
- [Reddit for Developers: Migrating apps from the Data API to Devvit](https://developers.reddit.com/docs/guides/migrate/public-api) (read 2026-12-18)

Where people asked this (read 2026-11-15): 

- https://www.reddit.com/r/redditdev/comments/1wubcvf/moving_data_api_apps_to_the_developer_platform/
- https://www.reddit.com/r/redditdev/comments/1oug31u/introducing_the_responsible_builder_policy_new/
- https://stackoverflow.com/questions/77067729

Updated 2026-12-18
