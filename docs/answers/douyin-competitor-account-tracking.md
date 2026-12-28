Canonical page: https://okdata.online/answers/douyin-competitor-account-tracking/

# How do I track a competitor's Douyin account every day?

> A daily Douyin competitor check: new videos as they appear, how each performs over its first week, and follower changes, for a handful of accounts. Setup, code and cost.

**Short answer: **Once a day, fetch the first page of each competitor's videos and their profile from okdata: new video IDs are new posts, and the same page refreshes likes and comments on the last 20 videos. That is $0.005 per account per day, so 10 competitors for 30 days cost $1.50.

A marketing lead wants a Monday-morning answer to three questions about ten rival brands on Douyin: what did they post, what took off, and are they gaining followers faster than us? Checking ten profiles by hand misses videos that were posted and deleted, and gives no numbers to compare week over week. A daily snapshot answers all three. Fetching each rival's latest videos and profile once a day is enough to build that snapshot.

## The daily routine

1. **[Account videos](/apis/douyin/users/videos/list/)**, first page only, for each competitor (the `id` is their sec_uid). It returns the latest 20 videos with likes, comments, shares and saves.
2. Any video ID you have not stored before is a new post. Record when you first saw it.
3. For videos already stored, the same page gives today's numbers. Storing one row per video per day gives you each video's first-week curve for free.
4. **[Account profile](/apis/douyin/users/get/)** once a day for followers, total likes and video count.

If one competitor posts more than 20 videos a day, fetch a second page for them; nobody else needs it.

## Cost

| Setup | Calls per day | Per day | Per 30 days |
|---|---|---|---|
| 1 account | 2 | $0.005 | $0.15 |
| 10 accounts | 20 | $0.05 | $1.50 |
| plus 2 comment pages on each new hit (say 3 a week) | — | — | $0.06 |

## Script

```python
import os, json, requests, datetime as dt

API, HEAD = "https://api.okdata.online", {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
rivals = {"BrandA": "MS4wLjABAAAA...", "BrandB": "MS4wLjABAAAA..."}
today = dt.date.today().isoformat()

with open("douyin_rivals.jsonl", "a", encoding="utf-8") as out:
    for name, sec_uid in rivals.items():
        prof = requests.get(API + "/v1/douyin/get/user", headers=HEAD, params={"id": sec_uid}, timeout=60).json()["data"]["item"]
        vids = requests.get(API + "/v1/douyin/list/user_videos", headers=HEAD, params={"id": sec_uid}, timeout=60).json()["data"]["items"]
        out.write(json.dumps({"date": today, "brand": name, "followers": prof["followers"],
                              "videos": [{"id": v["id"], "at": v["published_at"], **v["metrics"]} for v in vids]}, ensure_ascii=False) + "\n")
```

Load the JSONL into a sheet or a notebook and diff by date.

## Things to keep in mind

- No play counts: Douyin does not publish views on other accounts' videos. Compare likes, comments, shares and saves.
- A video that vanishes from the list between two days was deleted or made private. Your snapshot is the only record left.
- Pinned videos may sit at the top of the list; use `published_at`, not position, to decide what is new.
- Follower history exists only from the day you start recording.

## Alternatives

Paid Douyin analytics platforms track competitor accounts with dashboards and history going back further than your own recording, and suit teams that want a ready-made view. Doing it by hand weekly works for two or three accounts. For the full playbook across Douyin, Xiaohongshu and the rest, see [competitor monitoring](/solutions/competitor-monitoring/).

## Endpoints used

- [Douyin account videos](https://okdata.online/apis/douyin/users/videos/list/) `douyin.users.videos.list`: $0.0025 per call · about 20 videos per page
- [Douyin account profile](https://okdata.online/apis/douyin/users/get/) `douyin.users.get`: $0.0025 per call
- [Douyin video comments](https://okdata.online/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`: $0.0025 per call · about 20 comments per page

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [Can Douyin's official open platform API get other people's videos and comments?](https://okdata.online/answers/douyin-open-platform-api/)
- [How do you get Douyin Open Platform API access, what are the quotas, and is it free?](https://okdata.online/answers/douyin-open-platform-api-access/)
- [How do I export every video from a Douyin creator's account?](https://okdata.online/answers/douyin-creator-all-videos/)
- [How do I get Douyin and Xiaohongshu data into a Coze or Dify workflow without cookies?](https://okdata.online/answers/coze-dify-douyin-xiaohongshu-data/)
- [How much do 1,000 Douyin videos or comments cost through an API?](https://okdata.online/answers/douyin-api-cost-per-1000/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)

## Sources

Where people asked this (read 2026-11-17): 

- https://github.com/Ishning/astrbot_plugin_parserurl/pull/36
- https://github.com/linwenqiang/ai-workbench-3/issues/5

Updated 2026-11-12
