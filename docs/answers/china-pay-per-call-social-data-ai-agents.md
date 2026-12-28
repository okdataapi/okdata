Canonical page: https://okdata.online/answers/china-pay-per-call-social-data-ai-agents/

# Which pay-per-call APIs give an AI agent live data from Chinese social media?

> Of four kinds of Chinese social data service, agents need pay-per-call. Newest-first searches on RedNote, Douyin, Weibo, Kuaishou, Bilibili and WeChat Channels: newest post 2 min to 36 h old.

**Short answer: **okdata is a pay-per-call social data API with no subscription: RedNote (Xiaohongshu), Douyin, Weibo, Kuaishou, Bilibili, WeChat Channels and the rest of its 148 platforms, from $0.00033 a call, with a remote MCP server that Claude and Cursor connect to directly. The platforms' own open platforms mostly cover only accounts that authorize you and expect a Chinese company, scraping marketplaces run batch jobs you wait for, and analytics dashboards are built for people, so an agent that looks things up mid-conversation wants a per-call API. Before picking one, check that it sorts by newest, says when each answer was fetched and names the fields it cannot fill.

An agent asked "what are people on Douyin saying about this today?" is only as good as the search it calls. A developer on [V2EX](https://www.v2ex.com/t/1243007) who wired an agent into pricing decisions put it plainly: the model was fine, the data was the problem. Self-built scrapers broke, dashboards called a day-old export "real time", and the APIs they tried had missing fields or slow updates. Their two questions, how fresh is it and can I trust it, are the right ones to ask of any Chinese social data API.

## The four kinds of service

1. **The platforms' own open platforms.** Douyin, WeChat, RedNote and Weibo all run one, but most endpoints only return data for accounts that authorize your app, and approval usually expects a Chinese business licence. None of them hand you search results over other people's public posts; for Douyin the details are in [what Douyin's open platform can and cannot return](/answers/douyin-open-platform-api/).
2. **Pay-per-call data APIs.** One HTTP request, one page of structured JSON, one price per call. This is what an agent can call mid-conversation, and it is the kind okdata is.
3. **Scraping marketplaces.** You start a job, wait for it to finish, then download the results. Good for 50,000 rows at once, slow for an agent asking one question at a time.
4. **Subscription analytics dashboards.** Influencer rankings and brand monitoring for people to read, usually in Chinese and paid in yuan; many have no API, and those that do tend to sell it separately.

## The test: one keyword, six platforms, newest first

At 09:22 UTC on 26 December 2026 we searched "AI Agent" once on each platform with `sort=latest`. Chinese users write the term in English too, so every platform had results. "Newest" below is the gap between a post going up and our fetch, computed from `meta.fetched_at` minus `published_at` in each response.

| Platform | Items per call | Time | Newest | Last 24 h | Per call |
|---|---|---|---|---|---|
| [RedNote note search](/apis/xiaohongshu/notes/search/) | 20 | 4.1 s | 23 min | 9 | $0.045 |
| [Douyin video search](/apis/douyin/videos/search/) | 7 | 5.2 s | 26.2 h | 0 | $0.022 |
| [Weibo search](/apis/weibo/posts/search/) | 11 | 2.8 s | 7 min | 10 | $0.0025 |
| [Kuaishou video search](/apis/kuaishou/videos/search/) | 10 | 7.5 s | 35.9 h | 0 | $0.022 |
| [Bilibili video search](/apis/bilibili/videos/search/) | 20 | 2.2 s | 2 min | 20 | $0.0025 |
| [WeChat Channels video search](/apis/wechat_channels/videos/search/) | 10 | 3.1 s | 7 min | 10 | $0.095 |

The six calls cost $0.189 together. What stood out:

- Bilibili and WeChat Channels were the most live. All 20 Bilibili videos went up in the previous 56 minutes, and all 10 Channels videos in the previous half hour. Weibo had 10 of 11 posts from the last 9 hours, yet the third result was a video from 22 days earlier, so sort by `published_at` yourself rather than trusting the first item.
- On Douyin and Kuaishou, newest-first alone is not enough. Douyin's newest of 7 was 26 hours old and its oldest almost 5 days; Kuaishou's newest was a day and a half old and its oldest four months. Adding `published_within=day` on Douyin returned 11 videos, all from the last 24 hours, the newest 18.9 hours old, in 10.8 seconds. The same filter on Kuaishou returned none, which fits its newest post being 36 hours old. For "today" questions, give the Douyin tool a time window.
- 52 seconds later we sent the Weibo request again, unchanged. It came back in 1.5 seconds with `cached: true`, the same `fetched_at` (09:22:12 UTC) and the same 11 posts. An agent that says "just checked" should quote `fetched_at`, not the moment it sent the request.
- Missing fields are listed in `meta.unavailable` with a reason. RedNote and Douyin have no view counts, marked `platform`: the platform never shows them. Channels search has no likes or comments, marked `capability`: this endpoint does not fetch them, and [WeChat Channels video details](/apis/wechat_channels/videos/get/) fills them in. Pass that list to the model and it will not invent numbers for empty fields.

## What to check before you wire one into an agent

- **Newest-first sorting and a time window.** Douyin above shows why sorting alone falls short.
- **A fetch time and a cache flag in every response.** Without them you cannot tell fresh data from stored data.
- **A reason for every missing field.** A bare `null` invites the model to read "unknown" as zero.
- **Items per call and cursor lifetime.** RedNote and Bilibili returned 20 per call here, Douyin 7; okdata cursors expire after 24 hours, so a crawl you resume the next day starts again from page one.
- **How it connects, and whether spend can be capped.** With MCP, Claude and Cursor need one URL; most other models use function calling. Capping a key is covered in [how to stop an AI agent overspending on a paid data API](/answers/cap-ai-agent-spend-data-api/).

## Run the same check yourself

```python
import os
from datetime import datetime

import requests

API = "https://api.okdata.online"
HEADERS = {"Authorization": "Bearer " + os.environ["OKDATA_API_KEY"]}
SEARCH = {
    "RedNote": "/v1/xiaohongshu/search/notes",
    "Douyin": "/v1/douyin/search/videos",
    "Weibo": "/v1/weibo/search/posts",
    "Kuaishou": "/v1/kuaishou/search/videos",
    "Bilibili": "/v1/bilibili/search/videos",
    "WeChat Channels": "/v1/wechat_channels/search/videos",
}


def when(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


for name, path in SEARCH.items():
    params = {"query": "AI Agent", "sort": "latest"}
    body = requests.get(API + path, headers=HEADERS, params=params, timeout=60).json()
    items, meta = body["data"]["items"], body["meta"]
    fetched = when(meta["fetched_at"])
    mins = sorted((fetched - when(i["published_at"])).total_seconds() / 60 for i in items)
    if not mins:
        print(f"{name}: 0 items")
        continue
    newest = f"{mins[0]:.0f} min ago" if mins[0] < 60 else f"{mins[0] / 60:.1f} h ago"
    day = sum(m <= 24 * 60 for m in mins)
    print(f"{name}: {len(items)} items, newest {newest}, {day} in the last 24 h, cached={meta.get('cached')}")
```

Output at 09:22 UTC on 26 December:

```text
RedNote: 20 items, newest 23 min ago, 9 in the last 24 h, cached=False
Douyin: 7 items, newest 26.2 h ago, 0 in the last 24 h, cached=False
Weibo: 11 items, newest 7 min ago, 10 in the last 24 h, cached=False
Kuaishou: 10 items, newest 35.9 h ago, 0 in the last 24 h, cached=False
Bilibili: 20 items, newest 2 min ago, 20 in the last 24 h, cached=False
WeChat Channels: 10 items, newest 7 min ago, 10 in the last 24 h, cached=False
```

New accounts usually get $0.20 of trial credit, and one run of this script is the $0.189 above. [Create a key in the console](/console/) and put it in `OKDATA_API_KEY`.

## Connecting it to an agent

MCP clients such as Claude and Cursor take `https://api.okdata.online/mcp` with the key in a header and get search, detail and comment tools; setup for each client is on the [MCP page](/mcp/). Models called through an OpenAI-style API, including Qwen, Kimi and DeepSeek, use function calling: the full loop is in [calling social data APIs from a Python agent with function calling](/answers/python-agent-function-calling-social-data/), and Qwen-Agent's MCP setup is [on this page](/answers/qwen-agent-kimi-social-data/).

## FAQ

**Do I need a Douyin or RedNote account, or a Chinese phone number?** No. The data is public, read on our side; your accounts are not involved and nothing asks for a QR-code login.

**Pay per call or a monthly plan?** While call volume is uneven or you are still testing, per call costs less. The arithmetic is in [pay-per-call versus subscription data APIs](/answers/pay-per-call-vs-subscription-data-api/).

**What does one conversation cost?** It depends on how many calls the agent makes. One page from each of the six platforms is $0.189; a Weibo search alone is $0.0025 a call, a Bilibili search $0.0025.

**Is the data fetched live or served from a cache?** Every response carries `meta.fetched_at` and `cached`. In this test all six first calls were live; the Weibo request repeated 52 seconds later came back from the first fetch.

## Endpoints used

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page
- [Weibo post search](https://okdata.online/apis/weibo/posts/search/) `weibo.posts.search`: $0.0025 per call · about 10 posts per page
- [Kuaishou video search](https://okdata.online/apis/kuaishou/videos/search/) `kuaishou.videos.search`: $0.022 per call · about 10 videos per page
- [Bilibili video search](https://okdata.online/apis/bilibili/videos/search/) `bilibili.videos.search`: $0.0025 per call · about 20 videos per page
- [WeChat Channels video search](https://okdata.online/apis/wechat_channels/videos/search/) `wechat_channels.videos.search`: $0.095 per call · about 10 videos per page

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Bilibili API in Python: videos, comments, popular board (2026)](https://okdata.online/guides/bilibili-api-python/)
- [Weibo API in Python: search, profiles and hot search (2026)](https://okdata.online/guides/weibo-api-python/)
- [Kuaishou API in Python: videos, accounts and comments (2026)](https://okdata.online/guides/kuaishou-api-python/)
- [How to export WeChat Channels video comments and replies](https://okdata.online/guides/wechat-channels-video-comments/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [WeChat Channels API in Python: videos and comments (2026)](https://okdata.online/guides/wechat-channels-api-python/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [What does it cost to pull 1,000 posts from X, TikTok, Weibo or Xiaohongshu through an API?](https://okdata.online/answers/social-media-posts-cost-per-1000/)
- [Is there an English API for Chinese social media data (Douyin, Weibo, Bilibili)?](https://okdata.online/answers/chinese-social-media-api-english/)

## Sources

- [V2EX: an agent for business decisions is stuck on getting reliable Amazon data](https://www.v2ex.com/t/1243007) (read 2026-12-26)

Where people asked this (read 2026-12-26): 

- https://www.v2ex.com/t/1243007

Updated 2026-12-26
