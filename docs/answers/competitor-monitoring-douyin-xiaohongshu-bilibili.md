Canonical page: https://okdata.online/answers/competitor-monitoring-douyin-xiaohongshu-bilibili/

# Is there one API to monitor competitors on Douyin, RedNote and Bilibili?

> Yes. Run on Li Auto, NIO and XPeng on Dec 27: comments are the only count all three post lists share, a RedNote page covers 5 to 9 days, and the same videos got 76 to 211 times the likes on Douyin.

**Short answer: **okdata reads Douyin, RedNote (Xiaohongshu) and Bilibili with one key: search each platform once for a competitor's official account (Douyin $0.0025, Bilibili $0.0025, RedNote $0.035), then pull the first page of its posts every day. All three return the same post object, with the same field names for date, likes and comments. Watching Li Auto, NIO and XPeng on all three platforms costs $0.12 a day. Three things to know: comments are the only count all three lists carry, since Bilibili's list has no likes and Douyin and RedNote publish no views; one RedNote page reached back only 5 to 9 days for these brands; and Douyin and RedNote open page one with pinned posts, so find the newest post by date.

In an [issue on an open-source marketing bot](https://github.com/SmartStudio/baize-bot/issues/55), the request is simple: "watch these three similar RedNote accounts and tell me every week which post took off", without logging in. Another project that tracks benchmark accounts [audited its own setup](https://github.com/yang0/handraw-client/issues/864) and found 5 of its 11 accounts stuck at "needs login / error". Tools that scrape through a logged-in session stop when the session drops. And a Chinese competitor is rarely on one platform only, so we put Douyin, RedNote and Bilibili into one script and ran it on three Chinese EV makers.

## How it works: find the account once, then one page a day

1. Search each platform once by brand name: [Douyin account search](/apis/douyin/users/search/), [RedNote account search](/apis/xiaohongshu/users/search/) and [Bilibili account search](/apis/bilibili/users/search/). Pick the official account and keep its ID; you never search again.
2. Every day, pull page one of each account's posts: [Douyin account videos](/apis/douyin/users/videos/list/), [RedNote account notes](/apis/xiaohongshu/users/notes/list/) and [Bilibili uploads](/apis/bilibili/users/videos/list/). An ID you have not seen before is a new post, and the same page refreshes the counts on the latest 20 to 30 posts.
3. All three platforms return the same post object (`id`, `url`, `published_at`, `metrics.likes`, `metrics.comments`), so the rows go straight into one table. No platform account or login on your side.

## The run: Li Auto, NIO and XPeng, one page on each platform

On December 27 between 17:21 and 17:26 Beijing time we searched each brand once on each platform and pulled one page of posts: 9 searches and 9 lists, $0.24 in all. All nine picks were the official accounts; the three RedNote ones carry the platform's official badge, and NIO's Bilibili account is called 蔚来_NIO. Each cell reads Li Auto / NIO / XPeng:

| | Douyin | RedNote | Bilibili |
|---|---|---|---|
| Followers | 1.25M / 1.88M / 3.14M | 273K / 195K / 271K | 86K / 118K / 202K |
| Posts on page one | 23 / 20 / 23 | 22 / 22 / 22 | 30 / 30 / 30 |
| Pinned posts at the top | 3 each | 2 each | none |
| Days one page reaches back | 23 / 16 / 18 | 9 / 7 / 5 | 31 / 46 / 32 |
| Posts in the last 7 days | 8 / 6 / 9 | 18 / 15 / 20 or more | 8 / 3 / 7 |
| Median per post, last 7 days | likes 6,891 / 200 / 501 | likes 63 / 26 / 24 | views 5,191 / 1,606 / 1,620 |
| Median comments | 560 / 40 / 66 | 24 / 9 / 27 | 5 / 18 / 7 |

- Followers say little about response. XPeng has two and a half times Li Auto's Douyin following, yet its median likes over the last week were under a tenth of Li Auto's (501 against 6,891). Per-post numbers are what tell you how a rival is doing.
- RedNote is where these brands post most: 15 or more notes each in seven days, two to four a day, so a 22-note page covers only 5 to 9 days. One page a day still catches every new post, but a month of history takes 4 to 6 pages per account on RedNote, 2 on Douyin and 1 on Bilibili.
- The first post is not always the newest. Each Douyin account opened with 3 pinned videos (Li Auto's were 5 to 7 months old) and each RedNote account with 2 pinned notes; none of the Bilibili accounts had any. The code below spots them by date: a post at the top that is older than a post after it is pinned. On Douyin, `view=full` also flags them in `ext.is_pinned`.

## Each platform gives different counts

| In the post list | Likes | Comments | Saves | Shares | Views |
|---|---|---|---|---|---|
| Douyin account videos | yes | yes | yes | yes | no, the platform hides them |
| RedNote account notes | yes | yes | yes | yes | no, the platform hides them |
| Bilibili uploads | from the video detail | yes | from the video detail | from the video detail | yes |

Every response lists what is missing in `meta.unavailable`, with a reason. Douyin and RedNote views are marked `platform`: the platform does not publish them. Bilibili's likes, saves and shares are marked `capability`: the list call does not carry them, and [Bilibili video details](/apis/bilibili/videos/get/) fill them in at $0.0025 a video. With `view=full` the detail also has coins (Bilibili's stronger kind of like) and danmaku, the comments that scroll across the video, under `ext`.

So comments are the only count you can line up across all three without extra calls. Compare likes on Douyin and RedNote, views on Bilibili, or spend one detail call per Bilibili video.

## The same video lands very differently

All three brands post the same piece on several platforms at once. Each of the 8 videos Li Auto put on Douyin in the last week also went up on RedNote and Bilibili within an hour and a half, usually with a rewritten RedNote title. Four of them:

| Li Auto video | Douyin likes / comments | RedNote likes / comments | Bilibili views / comments |
|---|---|---|---|
| Dec 23, a short film made with 3D-printer maker Bambu Lab | 25,854 / 2,342 | 310 / 82 | 39,249 / 41 |
| Dec 24, a snow-and-ice gathering in Harbin | 11,559 / 1,204 | 77 / 21 | 9,164 / 13 |
| Dec 25, the Li i6 and European table tennis players | 11,809 / 953 | 56 / 5 | 1,218 / 7 |
| Dec 26, two emergency stops by the safety system | 1,896 / 534 | 25 / 7 | 941 / 1 |

The same video drew 76 to 211 times more likes on Douyin than on RedNote. Bilibili views are a different thing from Douyin likes: the Bambu Lab film had 39,253 views on Bilibili, and its detail showed 199 likes and 26 coins.

XPeng had one that went the other way. Its December 23 post announcing the XOS 6.4.0 software update for its Turing-chip models got 158 likes and 66 comments on Douyin, while the same video on Bilibili had 24,669 views and 93 comments, more comments than any other Bilibili post from the three brands that week. Which kind of post takes off where differs from brand to brand, so read each platform on its own.

## Code: three brands, three platforms, one run

```python
import csv
import os
import statistics
from datetime import datetime

import requests

API = "https://api.okdata.online"
HEADERS = {"Authorization": "Bearer " + os.environ["OKDATA_API_KEY"]}
# Your competitors: English label -> the name as people type it into each app's search box
BRANDS = {"Li Auto": "理想汽车", "NIO": "蔚来", "XPeng": "小鹏汽车"}
PLATFORMS = {  # platform: (account search, account posts, the main count to compare)
    "Douyin": ("/v1/douyin/search/users", "/v1/douyin/list/user_videos", "likes"),
    "RedNote": ("/v1/xiaohongshu/search/users", "/v1/xiaohongshu/list/user_notes", "likes"),
    "Bilibili": ("/v1/bilibili/search/users", "/v1/bilibili/list/user_videos", "views"),
}


def get(path, **params):
    resp = requests.get(API + path, headers=HEADERS, params=params, timeout=90)
    resp.raise_for_status()
    return resp.json()


def when(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def official(path, name):
    # The account whose name contains the brand and has the most followers; check it by eye once
    found = [a for a in get(path, query=name)["data"]["items"] if name in a["name"]]
    return max(found, key=lambda a: a.get("followers") or 0)


def median(posts, key):
    values = [(p.get("metrics") or {}).get(key) or 0 for p in posts]
    return statistics.median(values) if values else 0


rows = []
for platform, (search_path, posts_path, key) in PLATFORMS.items():
    for label, name in BRANDS.items():
        acct = official(search_path, name)
        body = get(posts_path, id=acct["id"])
        now, items = when(body["meta"]["fetched_at"]), body["data"]["items"]
        ages = [(now - when(p["published_at"])).total_seconds() / 86400 for p in items]
        pinned = 0  # pinned posts open page one and are older than a post after them
        while pinned < len(ages) - 1 and ages[pinned] > min(ages[pinned + 1:]):
            pinned += 1
        reach = max(ages[pinned:])
        week = [p for p, age in zip(items, ages) if age <= 7]
        count = f"{len(week)}" if reach >= 7 else f"at least {len(week)}"
        print(f"{platform:8} {label:7} {acct.get('followers'):>9} followers | page 1: {len(items)} posts, "
              f"{pinned} pinned, back {reach:.0f} days | last 7 days: {count} posts, "
              f"median {key} {median(week, key):.0f}, median comments {median(week, 'comments'):.0f}")
        for p in items:
            m = p.get("metrics") or {}
            rows.append([platform, label, p["id"], p["published_at"], p.get("url"), m.get("likes"),
                         m.get("comments"), m.get("favorites"), m.get("shares"), m.get("views")])

with open("competitors.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["platform", "brand", "post_id", "published_at", "url", "likes", "comments",
                     "favorites", "shares", "views"])
    writer.writerows(rows)
```

Against the December 27 responses it prints:

```text
Douyin   Li Auto   1245576 followers | page 1: 23 posts, 3 pinned, back 23 days | last 7 days: 8 posts, median likes 6891, median comments 560
Douyin   NIO       1878646 followers | page 1: 20 posts, 3 pinned, back 16 days | last 7 days: 6 posts, median likes 200, median comments 40
Douyin   XPeng     3141883 followers | page 1: 23 posts, 3 pinned, back 18 days | last 7 days: 9 posts, median likes 501, median comments 66
RedNote  Li Auto    273000 followers | page 1: 22 posts, 2 pinned, back 9 days | last 7 days: 18 posts, median likes 63, median comments 24
RedNote  NIO        195000 followers | page 1: 22 posts, 2 pinned, back 7 days | last 7 days: 15 posts, median likes 26, median comments 9
RedNote  XPeng      271000 followers | page 1: 22 posts, 2 pinned, back 5 days | last 7 days: at least 20 posts, median likes 24, median comments 27
Bilibili Li Auto     85994 followers | page 1: 30 posts, 0 pinned, back 31 days | last 7 days: 8 posts, median views 5191, median comments 5
Bilibili NIO        118235 followers | page 1: 30 posts, 0 pinned, back 46 days | last 7 days: 3 posts, median views 1606, median comments 18
Bilibili XPeng      202378 followers | page 1: 30 posts, 0 pinned, back 32 days | last 7 days: 7 posts, median views 1620, median comments 7
```

It also writes `competitors.csv`, one row per post (222 this time), with platform, brand, post ID, date, link, likes, comments, saves, shares and views. RedNote follower counts are rounded the way the app shows them, hence 273000.

The code takes the account whose name contains the brand and has the most followers. That picked all nine correctly here, but it will not always, so look at the picks the first time. Then store the account IDs and pull only the post lists from then on.

## What a daily run costs

With the IDs stored, one page per account per day for three brands on three platforms is $0.12, or $3.60 a month. Most of it is RedNote: a page of notes is $0.035, against $0.0025 for a Douyin page and $0.0025 for a Bilibili one. The first run, with the account searches, is $0.24.

New accounts usually get $0.20 of trial credit, enough to try two brands first, searches included: $0.16. [Create a key in the console](/console/), set it as `OKDATA_API_KEY`, and the code above runs as is.

## FAQ

**Do I need Douyin, RedNote or Bilibili accounts?** No. The calls read public profiles and posts. Your own accounts are not involved, so there is no login to lose.

**How do I know a competitor posted today?** Pull page one daily and compare its IDs with yesterday's. The busiest account here, XPeng on RedNote, posts three or four notes a day, far short of a 22-note page, so one page a day is enough.

**How do I track follower counts?** The account search already returns followers: Douyin adds post and total like counts, Bilibili gives followers only, and RedNote rounds them the way the app does (273K). A Douyin-only routine that logs followers daily is in [how to track a competitor's Douyin account every day](/answers/douyin-competitor-account-tracking/).

**Can I add WeChat Channels or WeChat official accounts?** They come back as the same post object, so the code barely changes. See [one API for Douyin, Xiaohongshu and WeChat Channels](/answers/douyin-xiaohongshu-wechat-channels-one-api/) and [monitoring competitors' WeChat official accounts](/answers/monitor-competitor-wechat-official-accounts/).

**Can an AI write the daily competitor report?** Yes, see [an AI daily report of what competitors posted on Xiaohongshu and Douyin](/answers/ai-competitor-daily-report/). For the cost of watching 50 accounts, see [what tracking 50 competitor accounts a day costs](/answers/competitor-accounts-tracking-cost/).

## Endpoints used

- [Douyin account search](https://okdata.online/apis/douyin/users/search/) `douyin.users.search`: $0.0025 per call · about 30 accounts per page
- [Xiaohongshu account search](https://okdata.online/apis/xiaohongshu/users/search/) `xiaohongshu.users.search`: $0.035 per call · about 20 accounts per page
- [Bilibili account search](https://okdata.online/apis/bilibili/users/search/) `bilibili.users.search`: $0.0025 per call · about 20 accounts per page
- [Douyin account videos](https://okdata.online/apis/douyin/users/videos/list/) `douyin.users.videos.list`: $0.0025 per call · about 20 videos per page
- [Xiaohongshu account notes](https://okdata.online/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`: $0.035 per call · about 20 notes per page
- [Bilibili account videos](https://okdata.online/apis/bilibili/users/videos/list/) `bilibili.users.videos.list`: $0.0025 per call · about 30 videos per page
- [Bilibili video detail](https://okdata.online/apis/bilibili/videos/get/) `bilibili.videos.get`: $0.0025 per call

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Bilibili API in Python: videos, comments, popular board (2026)](https://okdata.online/guides/bilibili-api-python/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [Xiaohongshu user ID vs 小红书号: which one does an API need?](https://okdata.online/answers/xiaohongshu-user-id-vs-red-id/)
- [How do I get Douyin and Xiaohongshu data into a Coze or Dify workflow without cookies?](https://okdata.online/answers/coze-dify-douyin-xiaohongshu-data/)
- [How do I find Bilibili creators (UP主) in a niche for sponsorships?](https://okdata.online/answers/bilibili-find-up-creators-for-sponsorship/)
- [How do I get a Douyin user's sec_uid from a profile link?](https://okdata.online/answers/douyin-sec-uid/)
- [How do I connect Douyin, Xiaohongshu and WeChat data in WorkBuddy?](https://okdata.online/answers/workbuddy-douyin-xiaohongshu-wechat-data/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)

## Sources

- [GitHub: SmartStudio/baize-bot issue #55, watching competitor and benchmark accounts](https://github.com/SmartStudio/baize-bot/issues/55) (read 2026-12-27)
- [GitHub: yang0/handraw-client issue #864, a benchmark-account workbench](https://github.com/yang0/handraw-client/issues/864) (read 2026-12-27)

Where people asked this (read 2026-12-27): 

- https://github.com/SmartStudio/baize-bot/issues/55
- https://github.com/yang0/handraw-client/issues/864

Updated 2026-12-27
