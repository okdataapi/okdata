Canonical page: https://okdata.online/answers/social-listening-monthly-budget/

# What should a social media monitoring job cost per month?

> A worked monthly budget for keyword monitoring on Weibo, Xiaohongshu, Douyin and X: calls per day, cost per month, and the settings that move the number most.

**Short answer: **A typical brand watch on okdata, 10 keywords checked twice a day with one page each on Weibo, Xiaohongshu, Douyin and X, is 2,400 calls a month and costs $45.30. Adding the Weibo hot search list every hour costs another $1.80. There is no monthly fee: the bill is the number of calls times each endpoint's price.

Picture a consumer brand that wants to know, by lunchtime, what people said overnight about its name, two product lines and seven competitor terms. That is 10 keywords, checked morning and evening, on four platforms. Here is what a month of it costs and which dials change the total.

## The base plan

10 keywords × 2 checks a day × 30 days = 600 calls per platform, one page per check.

| Platform | Endpoint | Per call | Calls a month | Month |
|---|---|---|---|---|
| Weibo | [Weibo post search](/apis/weibo/posts/search/) | $0.0025 | 600 | $1.50 |
| Xiaohongshu | [Xiaohongshu note search](/apis/xiaohongshu/notes/search/) | $0.045 | 600 | $27.00 |
| Douyin | [Douyin video search](/apis/douyin/videos/search/) | $0.022 | 600 | $13.20 |
| X | [X post search](/apis/x/posts/search/) | $0.006 | 600 | $3.60 |
| Weibo hot search, hourly | [Weibo hot search](/apis/weibo/trends/list/) | $0.0025 | 720 | $1.80 |

A leaner start, five keywords once a day on Weibo and Xiaohongshu only, is $7.125 a month.

## The dials, in order of effect

1. **Platforms.** Prices per call differ by platform, so dropping or adding one changes the total more than anything else.
2. **Frequency.** Twice a day to hourly multiplies calls by 12. Most brands only need hourly checks during a launch or a crisis.
3. **Pages per check.** A quiet keyword fits in one page. A busy one can produce more posts between checks than one page holds, and those are missed unless you page further.
4. **Keywords.** Linear: 20 keywords cost twice what 10 do.

## Stop paging at what you have seen

```python
import os, requests

URL = "https://api.okdata.online/v1/weibo/search/posts"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def new_posts(keyword, seen_ids, max_pages=3):
    fresh, cursor = [], None
    for _ in range(max_pages):
        params = {"query": keyword, "sort": "latest", **({"cursor": cursor} if cursor else {})}
        body = requests.get(URL, headers=H, params=params, timeout=60).json()
        if body["code"] != "ok":
            raise RuntimeError(f"{body['code']}: {body['message']}")
        items = body["data"]["items"]
        fresh += [p for p in items if p["id"] not in seen_ids]
        if any(p["id"] in seen_ids for p in items) or not body["page"]["has_more"]:
            break                            # reached last check's posts: stop paying
        cursor = body["page"]["next_cursor"]
    return fresh
```

## Compared with the alternatives

Subscription listening tools bundle dashboards, alerts and sentiment, and they are the better buy when nobody on the team will write a script. Self-hosting with open-source scrapers costs little in fees, but a thread on [monitoring 1,400 X accounts with twscrape](https://github.com/vladkens/twscrape/issues/268) shows how much account and rate-limit juggling that takes. For turning the posts into a weekly read, see [word-of-mouth research](/solutions/word-of-mouth/); current prices are on the [pricing page](/pricing/).

## Endpoints used

- [Weibo post search](https://okdata.online/apis/weibo/posts/search/) `weibo.posts.search`: $0.0025 per call · about 10 posts per page
- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page
- [X post search](https://okdata.online/apis/x/posts/search/) `x.posts.search`: $0.006 per call · about 20 posts per page
- [Weibo hot search](https://okdata.online/apis/weibo/trends/list/) `weibo.trends.list`: $0.0025 per call · about 50 board entries per page

## More about Weibo

- [Weibo API](https://okdata.online/apis/weibo/)
- [Weibo API in Python: search, profiles and hot search (2026)](https://okdata.online/guides/weibo-api-python/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to search X (Twitter) posts by keyword and export them](https://okdata.online/guides/x-search-posts-by-keyword/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [What does it cost to pull 1,000 posts from X, TikTok, Weibo or Xiaohongshu through an API?](https://okdata.online/answers/social-media-posts-cost-per-1000/)
- [Which pay-per-call APIs give an AI agent live data from Chinese social media?](https://okdata.online/answers/china-pay-per-call-social-data-ai-agents/)
- [Can I connect ChatGPT to Douyin or Xiaohongshu data?](https://okdata.online/answers/chatgpt-douyin-xiaohongshu-data/)
- [How do I give a LangChain or LangGraph agent social media data tools?](https://okdata.online/answers/langchain-mcp-social-data-tools/)
- [Is there an MCP or API version of MediaCrawler for AI agents?](https://okdata.online/answers/mediacrawler-mcp-for-ai-agents/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/vladkens/twscrape/issues/268
- https://www.v2ex.com/t/670942

Updated 2026-11-12
