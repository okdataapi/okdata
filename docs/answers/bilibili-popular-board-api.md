Canonical page: https://okdata.online/answers/bilibili-popular-board-api/

# Is there an API for Bilibili's popular (热门) board?

> Get Bilibili's current popular videos (综合热门) through an API: title, uploader, views, likes, coins and why each is recommended, the cost per snapshot, and how to keep a history.

**Short answer: **Yes. Bilibili popular videos on okdata returns the 综合热门 videos Bilibili is promoting right now, 20 a page with title, uploader, views, likes, coins, saves, danmaku, section and the reason Bilibili gives for recommending each, for $0.0025 a call. Three snapshots a day for a month cost $0.225. It needs no parameters, no login and no cookie.

A content team that checks Bilibili's popular board every morning learns fast which formats are breaking out this week: a new meme, a game patch, a kind of explainer everyone suddenly copies. Doing that by scrolling the site works until you want it in a spreadsheet, compared week over week, or summarised by a model before the stand-up. Then you want the board as data.

## The endpoint

[Bilibili popular videos](/apis/bilibili/videos/trending/) takes no parameters and returns 20 videos a page, in the board's order. Each has:

- `id`, the BV ID, and `url`, the video link
- `title` and `text`, the title and description
- `author`, the uploader's ID and name
- `published_at`, when it went up
- `metrics`: views, likes, comments, shares and saves
- with `view=full`, `ext`: coins, danmaku, length, section, IP location and the reason Bilibili gives for recommending it (such as 8万点赞, "80,000 likes")

The board is longer than one page. Pass `page.next_cursor` back as `cursor` to go further down; each page is a separate call.

To read what viewers say under one, hand its BV ID to [Bilibili video comments](/apis/bilibili/videos/comments/list/), $0.0025 a page.

Don't confuse it with [Bilibili hot searches](/apis/bilibili/trends/list/): each row there is a search term, up to 50, `heat` is Bilibili's own heat value, and the link opens Bilibili search, not a video. We keep both boards: [Bilibili hot searches](/tools/hot-search/bilibili/) every 4 hours and [Bilibili popular videos](/tools/hot-search/bilibili/videos/) once a day.

## Cost

| Routine | Calls | Cost |
|---|---|---|
| One snapshot, first page | 1 | $0.0025 |
| Three snapshots a day for 30 days | 90 | $0.225 |
| Same, three pages deep each time | 270 | $0.675 |
| Daily snapshot plus the first page of top comments on the top 10 | 30 + 300 | $0.825 |

## Morning snapshot in Python

```python
import json, os, datetime, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

body = requests.get(API + "/v1/bilibili/trending/videos", headers=H,
                    params={"view": "full"}, timeout=60).json()
if body["code"] != "ok":
    raise SystemExit(f"{body['code']}: {body['message']}")

top = []
for i, v in enumerate(body["data"]["items"][:10], 1):
    m, ext = v["metrics"], v.get("ext") or {}
    top.append({"rank": i, "title": v["title"], "up": v["author"]["name"],
                "views": m["views"], "likes": m["likes"], "coins": ext.get("coins"),
                "section": ext.get("category"), "why": ext.get("recommend_reason"), "url": v["url"]})

stamp = datetime.date.today().isoformat()
json.dump(top, open(f"bili-popular-{stamp}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
```

Run it once a day and keep one file per date; a month later you have your own archive of the board.

## What the board does not include

- There is no heat score, and the board is not sorted by views. On the first page we read at 17:23 on 18 December (Beijing time), the first video had 1.10 million views and the most viewed, with 4.63 million, sat 15th. Sort by `metrics.views` yourself if you want views order.
- Only the current 综合热门 board is available. Section rankings, the weekly 每周必看 list and the 入站必刷 collection are not in the catalog.
- There is no history endpoint. If you want last month's boards, start saving snapshots now; a file per day, as above, is enough.

## Other ways

Open-source projects such as DailyHotApi and RSSHub include a Bilibili popular route you can host yourself for free, and they are a good fit if you already run one of them. For a quick look, the 热门 tab on bilibili.com is the source itself. The [trend research guide](/solutions/trend-research/) shows how to put this board next to Weibo and Douyin hot lists.

## Endpoints used

- [Bilibili popular videos](https://okdata.online/apis/bilibili/videos/trending/) `bilibili.videos.trending`: $0.0025 per call · about 20 videos per page
- [Bilibili video comments](https://okdata.online/apis/bilibili/videos/comments/list/) `bilibili.videos.comments.list`: $0.0025 per call · about 20 comments per page
- [Bilibili hot searches](https://okdata.online/apis/bilibili/trends/list/) `bilibili.trends.list`: $0.0025 per call · about 50 board entries per page

## More about Bilibili

- [Bilibili API](https://okdata.online/apis/bilibili/)
- [Bilibili API in Python: videos, comments, popular board (2026)](https://okdata.online/guides/bilibili-api-python/)
- [How can a team outside China get Bilibili data in English?](https://okdata.online/answers/bilibili-data-outside-china-english/)
- [How can I track Weibo and Bilibili trends in English?](https://okdata.online/answers/track-weibo-bilibili-trends-in-english/)
- [How do I build a bot that posts an AI summary of China's hot search lists every morning?](https://okdata.online/answers/ai-hot-search-digest-bot/)
- [Is there one API for Chinese hot lists: Weibo, Bilibili, Douyin and Xiaohongshu?](https://okdata.online/answers/china-hot-lists-one-api/)
- [How do I let DeepSeek read today's Weibo and Douyin hot search?](https://okdata.online/answers/deepseek-weibo-douyin-hot-search/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Comments API](https://okdata.online/roles/posts-comments-list/)
- [Trending topics API](https://okdata.online/roles/trends-list/)
- [Trending posts API](https://okdata.online/roles/posts-trending/)
- [Bilibili hot searches: today’s list](https://okdata.online/tools/hot-search/bilibili/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/imsyy/DailyHotApi/issues/48
- https://github.com/SocialSisterYi/bilibili-API-collect/pull/465

Updated 2026-12-18
