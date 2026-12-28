Canonical page: https://okdata.online/answers/douyin-creator-all-videos/

# How do I export every video from a Douyin creator's account?

> No Douyin login: look the account up from its profile link, then page its videos newest first into a CSV with dates, captions, likes, comments, shares and saves. Tested: 323 videos in 17 pages.

**Short answer: **Use the okdata social media data API, with no Douyin account, Chinese phone number or cookies: look the account up once from its profile link to get its sec_uid and video count, then page through the Douyin account videos endpoint, about 20 videos per call at $0.0025, newest first, with publish time, caption, likes, comments, shares and saves. An account with 400 videos costs $0.0525 in all; for just the 20 most liked, add sort=most_liked and fetch one page.

You want a Chinese competitor's entire Douyin catalog in a sheet: every video, when it went up, what it said and how it did, so you can see what they double down on and when they went quiet. Douyin is China's own app, separate from TikTok, and tools that read the profile page often return only the first screen, stop after one page or miss the newest posts. Two calls do it: look the account up once, then page through its video list.

## Two calls

1. **[Account profile](/apis/douyin/users/get/)** with `url=` set to the profile link (`douyin.com/user/...` or a v.douyin.com share link). You get `id`, the account's sec_uid, plus followers, total likes and `posts`, the number of videos.
2. **[Account videos](/apis/douyin/users/videos/list/)** with that `id`. Each page holds about 20 videos with ID, link, caption, publish time, likes, comments, shares, saves and hashtags. The default order is newest first; `sort=most_liked` puts the most liked first. Pass `page.next_cursor` back until `page.has_more` is false.

## Tested on a coffee brand's official account

On December 28 at 09:22 UTC we pulled the full list of a Chinese coffee brand's official account. Its profile said 323 videos. Newest first, pages 1 to 16 held 20 videos each and page 17 held 4: 324 videos in 105 seconds, no duplicates.

- The list ran strictly newest to oldest, from December 23 back to October 2021. The account had no pinned videos.
- 321 were videos and 3 were photo posts; 316 carried hashtags.
- Counting by month shows the rhythm at once: 19 to 25 videos a month from February to July 2026, none in August, then 2 to 5 a month from September. All of 2025 had 41.
- 181 went out exactly on the hour, Beijing time, 88 of them at 8:00 a.m. and 40 at 10:00 a.m.: scheduled posting, most likely.
- The median video had a little over 400 likes and 4 comments. The most liked, with 11,807, dated from 2021.
- One page with `sort=most_liked` returned exactly the top 20 by likes from the full list; 14 of them were from 2026. If you only want the hits, you don't need every page.
- The list has no play counts. We looked up the newest video's [play count](/apis/douyin/videos/metrics/) separately: 2,303 plays and 9 likes after five days.

That run was 1 profile call, 18 list pages (one of them the most-liked page) and 1 play count: $0.05.

## Cost per account

| What you want | Calls | Cost |
|---|---|---|
| Every video of a 100-video account | 1 + 5 | $0.015 |
| 323 videos (the account above) | 1 + 17 | $0.045 |
| 400 videos | 1 + 20 | $0.0525 |
| Only the 20 most liked | 1 + 1 | $0.005 |
| 20 competitors, first page weekly for a year | 1,040 | $2.60 |

## Script: one account to a CSV

```python
import csv, os, time, requests
from datetime import datetime, timedelta, timezone

API, HEAD = "https://api.okdata.online", {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
BEIJING = timezone(timedelta(hours=8))

def get(path, **params):
    for attempt in range(3):
        body = requests.get(API + path, headers=HEAD, params=params, timeout=60).json()
        if body.get("code") == "ok" or body.get("retry") not in ("yes", "once"):
            break
        time.sleep(5 * (attempt + 1))
    if body.get("code") != "ok":
        raise RuntimeError(body.get("message") or body.get("code"))
    return body

def beijing(ts):  # published_at is UTC; Douyin accounts plan around Beijing time
    return datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(BEIJING).strftime("%Y-%m-%d %H:%M")

prof = get("/v1/douyin/get/user", url="https://www.douyin.com/user/MS4wLjABAAAA...")["data"]["item"]
videos, params = [], {"id": prof["id"], "view": "full"}
while True:
    body = get("/v1/douyin/list/user_videos", **params)
    videos += body["data"]["items"]
    if not body["page"]["has_more"]:
        break
    params["cursor"] = body["page"]["next_cursor"]

with open("douyin_videos.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["published (Beijing)", "type", "caption", "likes", "comments", "shares", "saves", "pinned", "url"])
    for v in videos:
        m = v["metrics"]
        w.writerow([beijing(v["published_at"]), v["type"], v["text"], m["likes"], m["comments"],
                    m["shares"], m["favorites"], v["ext"].get("is_pinned", False), v["url"]])
print(prof["name"], len(videos), "videos; the profile says", prof["posts"])
```

New accounts usually get $0.20 of trial credit when they first sign in, enough to page through an account like the one above several times over. [Create a key in the console](/console/), put it in `OKDATA_API_KEY` and run the script.

## Gotchas

- The video list needs the sec_uid (`MS4wLjABAAAA...`), not the short Douyin number shown in the app. The profile call converts a link into it.
- Treat video counts as a guide. In our run the search result card said 338, the profile said 323 and the full list came to 324. Private, friends-only and deleted videos are left out, so the list can also end below `posts`; trust what you paged.
- Newest first, page one starts with the account's pinned videos (up to three), out of date order. With `view=full` they carry `ext.is_pinned`; set them aside before you measure posting rhythm.
- `published_at` is UTC. Convert to Beijing time (UTC+8) before counting by day, or a video posted before 8 a.m. in China lands on the previous day.
- The play count endpoint's `published_at` is the upload time read from the video ID. For scheduled posts it is earlier than the publish time in the list, almost 22 hours earlier for the newest video above. When you join the two, keep the list's publish time.

## FAQ

**Do I need a Douyin account or a Chinese phone number?**

No. You call the API with your okdata key; no Douyin login, phone number or cookie is involved, so there is no account of yours to get banned.

**Will the captions be in English?**

No, they come as written, almost always in Chinese. Filter first, by likes or by date, then translate the rows you keep.

**How long does a whole account take?**

17 pages took 105 seconds in our run, about 6 seconds a page, so time grows with the number of pages.

**Can I get play counts for every video?**

Not from the list. Call [Douyin video play count](/apis/douyin/videos/metrics/) for each video you care about, by ID or link, at $0.0025 a video.

**How do I catch new videos as they go up?**

Fetch the first page (newest first) once a day and compare video IDs with what you stored last time. Twenty competitors checked weekly cost $2.60 a year. For watching several accounts on a schedule, see [competitor monitoring](/solutions/competitor-monitoring/).

**Is this the same as TikTok?**

No. Douyin and TikTok are separate apps with separate accounts and videos. For a TikTok creator, use [TikTok account videos](/apis/tiktok/users/videos/list/) the same way.

## Alternatives

TikTokDownloader and Douyin_TikTok_Download_API download the video files of an account with your own cookie and suit archiving. Douyin's open platform returns videos only for accounts that authorize your app, which works for your own accounts or clients.

## Endpoints used

- [Douyin account videos](https://okdata.online/apis/douyin/users/videos/list/) `douyin.users.videos.list`: $0.0025 per call · about 20 videos per page
- [Douyin account profile](https://okdata.online/apis/douyin/users/get/) `douyin.users.get`: $0.0025 per call
- [Douyin video play count](https://okdata.online/apis/douyin/videos/metrics/) `douyin.videos.metrics`: $0.0025 per call
- [Douyin video detail](https://okdata.online/apis/douyin/videos/get/) `douyin.videos.get`: $0.0025 per call

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [How do I get a Douyin user's sec_uid from a profile link?](https://okdata.online/answers/douyin-sec-uid/)
- [My Douyin tool keeps saying the cookie is invalid. How do I stop depending on cookies?](https://okdata.online/answers/douyin-cookie-expired/)
- [Can I get the play count of Douyin videos through an API?](https://okdata.online/answers/douyin-video-play-count/)
- [How do I get Douyin and Xiaohongshu data into a Coze or Dify workflow without cookies?](https://okdata.online/answers/coze-dify-douyin-xiaohongshu-data/)
- [Can Douyin's official open platform API get other people's videos and comments?](https://okdata.online/answers/douyin-open-platform-api/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)

## Sources

Where people asked this (read 2026-12-28): 

- https://github.com/jiji262/douyin-downloader/issues/155
- https://github.com/yt-dlp/yt-dlp/issues/2120

Updated 2026-12-28
