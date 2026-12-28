Canonical page: https://okdata.online/answers/weibo-ai-search-answers-api/

# Can I get Weibo's AI search answers, and the posts they cite, through an API?

> Ask Weibo's AI search (Zhisou) a question from outside China and get its written answer plus every Weibo post it cites. Each post ID also gives its publish time, so you can date every source.

**Short answer: **Yes. okdata returns the answer Weibo's own AI search, Zhisou (智搜), writes for a question or keyword, together with the Weibo posts it cites and their links, for $0.0025 a call, from any country and without a Weibo account. A Weibo post ID also carries its publish time, so one line of code dates every cited post and shows whether the answer rests on today's posts or on posts from months ago.

Weibo has its own AI search, Zhisou (智搜). Ask it a question and it writes a short answer from recent Weibo posts, then lists the posts it drew on. For a brand or research team outside China, that is a fast read on how a topic is being framed on Chinese social media right now, and on which posts are doing the framing. The feature lives inside Weibo's app and website, in Chinese, one question at a time. Through an API you can ask it in bulk from anywhere and keep the answers and their sources.

## What one call returns

| Field | What it holds |
|---|---|
| `ai_overview` | The written answer, in Chinese, with headings and bullet points |
| `organic` | The cited posts in order, each with its link (`m.weibo.cn/detail/<post ID>`). The first 8 to 33 (20 on average in our run) also carry the account name |
| `query` | The question as asked |

Call [Weibo AI search answer](/apis/weibo/ai_answers/get/) with `query` set to a question or keyword as someone would type it into Weibo search ($0.0025 a call). To read a cited post in full, with author, likes, comments, reposts and publish time, call [Weibo post detail](/apis/weibo/posts/get/) with its ID ($0.0025), or paste the link into the free [Weibo post tool](/tools/weibo-post/).

Weibo takes a moment to write an answer. If one comes back short, ask again a little later.

## How fresh are the sources? A real run

On 11 December 2026 we took 24 topics from that morning's [Weibo hot search](/apis/weibo/trends/list/) top 50 (lifestyle, entertainment, tech and sports, no politics) and asked Zhisou about each one between 10:49 and 10:52 Beijing time. Each answer cited between 36 and 103 posts, 67 on average. We dated every citation from its post ID (see below), then read 101 of the cited posts in full to check the dates and the wording.

| Hot-search topic | Cited posts | Posted in the last 24 hours | Oldest cited post |
|---|---|---|---|
| 现在车都降价成啥样了 ("How far have car prices fallen now?") | 98 | 16 | 2 Jan 2026 |
| 闲鱼150元开山姆会员 ("A Sam's Club membership for 150 yuan on Xianyu") | 62 | 21 | 27 Mar 2026 |
| 生肉不能直接冲洗那怎么洗 ("If you can't rinse raw meat, how do you wash it?") | 49 | 18 | 12 Dec 2025 |
| 爱吃苹果糖的人天塌了 ("Bad news for candied-apple fans") | 80 | 77 | 8 Dec 2026 |
| 女子花11万打造庭院却撞款墓地 ("A 110,000-yuan garden that looks like a cemetery") | 37 | 37 | 10 Dec 2026 |

What the dates showed:

- **"Now" can mean August.** The car-price answer says the BMW 5 Series has dropped to about 280,000 yuan. All eight cited posts that give that figure were posted on 17 and 18 August, and none of the 43 cited posts from December repeats it. The answer's line about new-energy cars passing 65% of sales comes from a 15 October post describing July's figures.
- **Old subjects come back as hot topics.** Six of the 24 topics had fewer than half their citations from the last 24 hours. The oldest post behind the Sam's Club answer, from 27 March, is about a buyer who paid 2.1 yuan online for a one-day guest pass and then lost 2,302 yuan after their phone ID was misused.
- **New events are cited from the last day.** All 37 citations for the garden story were under 24 hours old.

The share of citations from the last 24 hours tells you whether a hot topic is new or an old one coming back. For any question about "now", check the date of a figure's source before you quote it.

## Date a cited post from its ID

A numeric Weibo post ID (the digits in `m.weibo.cn/detail/…`) encodes when the post went up: shift it right by 22 bits and add 515483463 to get Unix seconds. On the 101 posts we read in full, this matched the published time to within a second.

```python
from datetime import datetime, timedelta, timezone

BEIJING = timezone(timedelta(hours=8))

def weibo_post_time(post_id: str) -> datetime:
    return datetime.fromtimestamp((int(post_id) >> 22) + 515483463, BEIJING)

print(weibo_post_time("5250434958623152"))  # 2026-01-02 00:25:05+08:00
```

Links in the `weibo.com/<uid>/<code>` form carry a letter code instead. Convert it to the numeric ID first, as shown in [what uid, mid and bid are](/answers/weibo-uid-mid-bid/).

## Check how fresh any answer is

```python
import os
from datetime import datetime, timedelta, timezone

import requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
BEIJING = timezone(timedelta(hours=8))

def post_time(post_id):
    return datetime.fromtimestamp((int(post_id) >> 22) + 515483463, BEIJING)

def zhisou(question):
    r = requests.get(API + "/v1/weibo/ai_answers/get", headers=H, params={"query": question}, timeout=120)
    item = r.json()["data"]["item"]
    times = [post_time(o["url"].rsplit("/", 1)[-1]) for o in item["organic"] if "/detail/" in o["url"]]
    fresh = sum(1 for t in times if datetime.now(BEIJING) - t <= timedelta(days=1))
    oldest = f"{min(times):%Y-%m-%d}" if times else "-"
    print(f"{question}: {len(times)} cited, {fresh} from the last 24 hours, oldest {oldest}")
    return item["ai_overview"], times

answer, times = zhisou("现在车都降价成啥样了")
```

Run it over the day's hot search, or over a list of questions about your brand and category, and keep the answers: a week of them shows which posts Weibo's AI keeps leaning on.

## What it costs

Asking about 24 hot topics and reading 101 cited posts, as in the run above, costs $0.3125. Ten brand questions a day for 30 days come to $0.75. The same calls work from Claude, Cursor or any MCP client through the [okdata MCP server](/mcp/), so you can also just ask: "What is Weibo's AI search saying about our brand this week, and how old are its sources?"

New accounts usually get $0.20 of trial credit to try it.

## Endpoints used

- [Weibo AI search answer](https://okdata.online/apis/weibo/ai_answers/get/) `weibo.ai_answers.get`: $0.0025 per call
- [Weibo post detail](https://okdata.online/apis/weibo/posts/get/) `weibo.posts.get`: $0.0025 per call
- [Weibo hot search](https://okdata.online/apis/weibo/trends/list/) `weibo.trends.list`: $0.0025 per call · about 50 board entries per page

## More about Weibo

- [Weibo API](https://okdata.online/apis/weibo/)
- [Weibo API in Python: search, profiles and hot search (2026)](https://okdata.online/guides/weibo-api-python/)
- [How do I build a bot that posts an AI summary of China's hot search lists every morning?](https://okdata.online/answers/ai-hot-search-digest-bot/)
- [Is there one API for Chinese hot lists: Weibo, Bilibili, Douyin and Xiaohongshu?](https://okdata.online/answers/china-hot-lists-one-api/)
- [How do I let DeepSeek read today's Weibo and Douyin hot search?](https://okdata.online/answers/deepseek-weibo-douyin-hot-search/)
- [Is the heat number on a hot search list a count of searches?](https://okdata.online/answers/hot-search-heat-value-meaning/)
- [How can I track Weibo and Bilibili trends in English?](https://okdata.online/answers/track-weibo-bilibili-trends-in-english/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Trending topics API](https://okdata.online/roles/trends-list/)
- [Post detail API](https://okdata.online/roles/posts-get/)
- [Weibo hot search: today’s list](https://okdata.online/tools/hot-search/weibo/)

## Sources

Where people asked this (read 2026-12-11): 

- https://www.woshipm.com/it/6287525.html
- https://www.woshipm.com/share/6330633.html
- https://technode.com/2025/02/21/weibo-starts-internal-testing-of-deepseek-r1-model-for-its-intelligent-search-feature/

Updated 2026-12-11
