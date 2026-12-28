Canonical page: https://okdata.online/answers/bilibili-data-outside-china-english/

# How can a team outside China get Bilibili data in English?

> Search Bilibili videos, read coins and comments, and price creators on Huahuo from any country, with no Bilibili account. English JSON keys, a real Switch 2 run.

**Short answer: **Call Bilibili through an API instead of the website: okdata returns public Bilibili videos, comments, account profiles, today's popular videos and creators' Huahuo rate cards to callers in any country, with no Bilibili account. Field names are in English; titles, comments and creator names stay in Chinese for your model to translate. A keyword search costs $0.0025 for about 20 videos, and a Huahuo creator search, rate cards in yuan included, costs $0.028 for about 20 creators.

A controller maker in Europe is bringing a Switch 2 accessory to China. Before it books sponsored videos, the team wants to see what Bilibili's gamers watch about the console and what Bilibili creators charge. Nobody on the team reads Chinese, and the research runs from a laptop in Berlin. okdata reads public Bilibili data when you call it and returns JSON to a caller in any country, with no Bilibili account. The keys are in English. Titles, comments and creator names stay in Chinese, and your model turns them into an English brief.

## Why the usual routes stall

- **The community documentation is gone.** The best-known write-up of Bilibili's undocumented web API stopped in January 2026. Its docs and code were deleted, and the repository is archived.
- **Bilibili's web API pushes back on servers.** Search from a cloud machine and you soon meet risk-control errors (-412) and signed parameters. See [why Bilibili search returns -412](/answers/bilibili-search-api-412-error/).

## What you can pull

| Need | Endpoint | Price |
|---|---|---|
| Videos for a keyword, by relevance, date or views | [video search](/apis/bilibili/videos/search/) | $0.0025 per page of about 20 |
| One video's views, likes, coins, saves and danmaku count | [video detail](/apis/bilibili/videos/get/) | $0.0025 |
| What viewers say | [video comments](/apis/bilibili/videos/comments/list/) | $0.0025 per page of about 20 |
| What Bilibili is pushing today | [popular videos](/apis/bilibili/videos/trending/) | $0.0025 per page of about 20 |
| A creator's or brand's account: followers, videos, total likes | [account profile](/apis/bilibili/users/get/) | $0.0025 |
| Creators for a brief, with rate cards | [Huahuo creator search](/apis/bilibili/huahuo/creators/search/) | $0.028 per page of about 20 |
| One creator's averages, rates and audience | [Huahuo creator profile](/apis/bilibili/huahuo/creators/get/) | $0.016 |

Huahuo (花火) is Bilibili's official sponsorship marketplace. Each creator in a Huahuo search comes with followers, engagement rate, content categories and rate cards in yuan: custom videos, integrated videos, feed posts and more. A Huahuo profile adds average views, likes, comments, saves and danmaku per video, the split of followers by gender, age and phone brand, and the date Huahuo measured them. The median rates in seven sections are in [Bilibili creator rates by section](/answers/bilibili-creator-rates-2026/).

A few Bilibili words you will meet in the data:

- **UP主** is a creator, the person who uploads.
- **Coins (投币)** are given by viewers from their own balance, one or two per video, so they say more than likes about how much a video landed. See [coins versus likes](/answers/bilibili-coins-vs-likes-engagement/).
- **Danmaku (弹幕)** are the comments that fly across the screen. Video detail gives their count under `ext.danmaku`, next to `ext.coins`, when you ask for `view=full`.
- **BV id** is the video ID in every link, such as `BV1xx411c7mD`; **mid** is the account ID. See [BV and AV numbers](/answers/bilibili-bv-vs-av-number/) and [what a mid is](/answers/bilibili-mid-uid/).

## A real run: Switch 2 on Bilibili

On 12 December 2026 (Beijing time) we searched Bilibili for "Switch 2", most viewed first, posted since 12 November. Then we read one video, two accounts, the first page of creators Huahuo lists for "Switch" and one creator's Huahuo profile. Six calls cost $0.054.

- **One media brand owns the topic.** The first page held 20 videos with 143,227 to 749,073 views. Seven came from one account: the Chinese channel of an international games media brand, with 2.13 million followers.
- **Small accounts still break through.** A video posted on 21 November by an account with 7,930 followers and 30 videos had 167,080 views, about 21 for every follower, with 5,589 likes, 2,936 coins, 1,963 saves and 421 danmaku.
- **The creator list needs a filter.** Huahuo's first page for "Switch" returned 20 creators with 5,298 to 281,891 followers. Eleven were tagged tech and gadgets, six everyday life, one home, one car buying, and only one games.
- **Rates do not follow followers.** Integrated videos (a segment inside the creator's own video) ran from 100 to 16,000 yuan across the 18 creators that list one, and custom videos from 250 to 30,000 yuan across 15. A tech creator with 127,634 followers asked 30,000 yuan for a custom video, more than the games creator with 281,891 followers (26,000 yuan).
- **The profile fills in the rest.** Huahuo's profile of that games creator, measured on 10 December, gives an average of 169,941 views a video, so its 10,000-yuan integrated video works out at about 59 yuan per 1,000 views. Its followers were 92.7% male; 45.9% were 18 to 24 and 29.6% were 25 to 30; about 31% used Apple phones.

## Getting to English

Every endpoint answers in the same JSON shape, with keys such as `title`, `author.name`, `metrics.views`, `metrics.likes`, `published_at`, `followers`, `engagement_rate` and `rates`. Keys and units are fixed and in English, so an engineer who reads no Chinese can write the parser. The values are what Bilibili shows: titles, comments, creator names and Huahuo categories arrive in Chinese, and rates in yuan with `currency` set to `CNY`.

Hand the items to your model with an instruction like "translate into English, keep the Chinese original beside each quote, leave game, brand and product names as they are". Filter first and translate second, and ask only for the fields you need with `fields`; both save tokens.

Search in Chinese as well. Titles also call the console NS2 or Switch2, and Nintendo is 任天堂, so let the model turn your brief into Chinese keywords and spellings before the first call.

## A month of launch tracking, priced

| Task | Calls | Cost |
|---|---|---|
| 6 keywords, 2 pages each, most viewed, every week | 48 | $0.12 |
| Coins and danmaku for the top 20 videos, every week | 80 | $0.20 |
| Comments on the top 10 videos, 2 pages each, every week | 80 | $0.20 |
| Huahuo creator search, 5 niches, 2 pages each, once | 10 | $0.28 |
| Huahuo profiles of 15 shortlisted creators, once | 15 | $0.24 |
| The whole month | 233 | $1.04 |

Prices are in US dollars.

## Code

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def get(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]

# 1. The most viewed Switch 2 videos of the last month
videos = get("/v1/bilibili/search/videos", query="Switch 2",
             sort="most_viewed", since="2026-11-12")["items"]

# 2. Coins and danmaku for the top five (under ext, with view=full)
for v in videos[:5]:
    d = get("/v1/bilibili/get/video", id=v["id"], view="full")["item"]
    print(v["id"], d["metrics"]["views"], d["ext"]["coins"], d["ext"]["danmaku"], v["title"])

# 3. Creators Huahuo lists for the topic, with rate cards in yuan
creators = get("/v1/bilibili/huahuo/creators/search", query="Switch",
               fields="name,followers,categories,engagement_rate,rates")["items"]
for c in creators:
    rates = {r["name"]: r["price"] for r in c.get("rates") or []}
    print(c["name"], c["followers"], c["categories"], rates)
```

## Things to keep in mind

- Huahuo only lists creators who have joined it. For anyone else, find the account with [user search](/apis/bilibili/users/search/) and read followers, videos and total likes from account profile.
- A Huahuo creator's ID is the same number as their Bilibili mid, so Huahuo results join straight onto account and video data.
- Only public data comes back. Completion rate and traffic sources stay in the creator's own dashboard.
- The numbers are a snapshot. Keep `meta.fetched_at` next to them in the report.

The same calls work from Claude, Cursor or any MCP client through the [okdata MCP server](/mcp/), so you can also ask in plain English: "Which Bilibili creators who cover the Switch 2 charge under 5,000 yuan for an integrated video?" For the same work on Douyin, see [Douyin data in English](/answers/douyin-data-outside-china-english/). New accounts usually get $0.20 of trial credit to try it.

## Endpoints used

- [Bilibili video search](https://okdata.online/apis/bilibili/videos/search/) `bilibili.videos.search`: $0.0025 per call · about 20 videos per page
- [Bilibili video detail](https://okdata.online/apis/bilibili/videos/get/) `bilibili.videos.get`: $0.0025 per call
- [Bilibili video comments](https://okdata.online/apis/bilibili/videos/comments/list/) `bilibili.videos.comments.list`: $0.0025 per call · about 20 comments per page
- [Bilibili account profile](https://okdata.online/apis/bilibili/users/get/) `bilibili.users.get`: $0.0025 per call
- [Bilibili popular videos](https://okdata.online/apis/bilibili/videos/trending/) `bilibili.videos.trending`: $0.0025 per call · about 20 videos per page
- [Bilibili Huahuo creator search](https://okdata.online/apis/bilibili/huahuo/creators/search/) `bilibili.huahuo.creators.search`: $0.028 per call · about 20 creators per page
- [Bilibili Huahuo creator profile](https://okdata.online/apis/bilibili/huahuo/creators/get/) `bilibili.huahuo.creators.get`: $0.016 per call

## More about Bilibili

- [Bilibili API](https://okdata.online/apis/bilibili/)
- [Bilibili API in Python: videos, comments, popular board (2026)](https://okdata.online/guides/bilibili-api-python/)
- [How do I find Bilibili creators (UP主) in a niche for sponsorships?](https://okdata.online/answers/bilibili-find-up-creators-for-sponsorship/)
- [How do I scrape the comments on a Bilibili video?](https://okdata.online/answers/bilibili-video-comments-api/)
- [What is a Bilibili mid (UID), and where do I get it?](https://okdata.online/answers/bilibili-mid-uid/)
- [How much do Bilibili creators charge? Huahuo rate cards in 7 categories (December 2026)](https://okdata.online/answers/bilibili-creator-rates-2026/)
- [Is there an API for Bilibili's popular (热门) board?](https://okdata.online/answers/bilibili-popular-board-api/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Comments API](https://okdata.online/roles/posts-comments-list/)
- [Profile API](https://okdata.online/roles/accounts-get/)
- [Post detail API](https://okdata.online/roles/posts-get/)
- [Post search API](https://okdata.online/roles/posts-search/)
- [Trending posts API](https://okdata.online/roles/posts-trending/)
- [Bilibili hot searches: today’s list](https://okdata.online/tools/hot-search/bilibili/)

## Sources

Where people asked this (read 2026-12-12): 

- https://github.com/huggingface/smolagents/issues/2670
- https://github.com/SocialSisterYi/bilibili-API-collect

Updated 2026-12-12
