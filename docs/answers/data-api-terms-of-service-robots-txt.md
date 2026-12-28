Canonical page: https://okdata.online/answers/data-api-terms-of-service-robots-txt/

# If I get social data through an API, do the platform's terms and robots.txt still matter?

> General information, not legal advice: what getting Douyin or Weibo data through a third-party API changes about platform terms, robots.txt and your compliance.

**Short answer: **Yes, they still matter, in a different way. With an API such as okdata you do not log in, accept a platform's user agreement or crawl its pages yourself, so account bans and crawler rules stop being your daily problem (Douyin search is $0.022 a call). What does not change: privacy and copyright law apply to whatever you keep and publish, and platforms can object to uses that harm them. This is general information, not legal advice.

People often assume a data API launders the question away: the vendor collected it, so it is the vendor's problem. That is too simple. An API changes who does the collecting. It does not change what the data is, or what you are allowed to do with it. This page is general information, not legal advice.

## What changes when you use an API

- **No account, no click-through.** You never sign up on Douyin or Weibo for the job, never accept their user agreement for it, and never send requests to their sites. The questions of bot detection and account bans move to the vendor.
- **robots.txt is not addressed to you.** The [Robots Exclusion Protocol](https://www.rfc-editor.org/rfc/rfc9309.html) tells crawlers which paths a site prefers they skip. You are not crawling, but the site's stated preference is still useful context when you judge how a use will look.

## What does not change

- **Personal data law.** Once you store posts and usernames, you are the one handling personal information under PIPL, GDPR or local law.
- **Copyright.** Post text, images and video belong to their authors. Analysis is one thing; republishing is another.
- **The platform's interests.** Chinese courts have heard unfair-competition cases brought by platforms over third parties' use of their data, such as [Weibo against Maimai](https://www.tmtpost.com/2557736.html). Uses that substitute for the platform, or harm it, invite that kind of dispute.
- **The vendor's terms.** okdata's [terms](/terms/) and [acceptable use policy](/acceptable-use/) are public: public data only, no use that breaks the law where you operate or the rights of the people in the data, no profiling of individuals, and no reselling the raw feed as a competing API.

## Keep less than you collect

Many questions are answered by aggregates, which hold no personal data at all. Counting how many Weibo posts mention a product each day needs only IDs and timestamps:

```python
import collections, os, requests

URL = "https://api.okdata.online/v1/weibo/search/posts"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

per_day, cursor = collections.Counter(), None
for _ in range(10):
    params = {"query": "新品发布", "sort": "latest", "fields": "id,published_at",
              **({"cursor": cursor} if cursor else {})}
    body = requests.get(URL, headers=H, params=params, timeout=60).json()
    per_day.update(p["published_at"][:10] for p in body["data"]["items"])
    if not body["page"]["has_more"]:
        break
    cursor = body["page"]["next_cursor"]
print(sorted(per_day.items()))
```

## Questions to ask any data vendor

1. Do you collect public data only, without logged-in sessions?
2. Do you store what I fetch, and for how long?
3. Where is the data processed?

[Douyin video search](/apis/douyin/videos/search/) and [Weibo post search](/apis/weibo/posts/search/) here return public data only, read from the platform when you call; a response served from a short-lived cache says so in `meta.cached`. For a broader view of the legal picture, see [is it legal to scrape public social media data?](/answers/is-scraping-public-social-media-data-legal/), and for aggregate-first analysis, [trend research](/solutions/trend-research/).

## Endpoints used

- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page
- [Weibo post search](https://okdata.online/apis/weibo/posts/search/) `weibo.posts.search`: $0.0025 per call · about 10 posts per page

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Weibo API in Python: search, profiles and hot search (2026)](https://okdata.online/guides/weibo-api-python/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [Which pay-per-call APIs give an AI agent live data from Chinese social media?](https://okdata.online/answers/china-pay-per-call-social-data-ai-agents/)
- [What does it cost to pull 1,000 posts from X, TikTok, Weibo or Xiaohongshu through an API?](https://okdata.online/answers/social-media-posts-cost-per-1000/)
- [Is there an English API for Chinese social media data (Douyin, Weibo, Bilibili)?](https://okdata.online/answers/chinese-social-media-api-english/)
- [Is there an MCP or API version of MediaCrawler for AI agents?](https://okdata.online/answers/mediacrawler-mcp-for-ai-agents/)
- [What should a social media monitoring job cost per month?](https://okdata.online/answers/social-listening-monthly-budget/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://www.v2ex.com/t/603750

Updated 2026-11-12
