Canonical page: https://okdata.online/answers/douyin-search-sort-params/

# What do the sort options on Douyin video search return?

> relevance, latest and most_liked on Douyin video search map to the app's 综合排序, 最新发布 and 最多点赞; published_within keeps the last day, week or half year. What each returns, with a side-by-side run.

**Short answer: **They are Douyin's own three search orders: relevance is 综合排序 (the default the app shows), latest is 最新发布 (newest first) and most_liked is 最多点赞 (most liked first). For recent posts only, add published_within (day, week or half_year). Every order returns the same fields, about 7 posts a page, and costs the same $0.022 per page on okdata's Douyin video search. A run for 露营装备 (camping gear) on 11 December: the default order's 7 videos ranged from May 2024 to 9 December; with most_liked and week, all 7 were from 4–9 December, ordered by likes from 15,274 down to 117.

Type a keyword into Douyin's search, tap the filter button, and you get three ways to order videos: 综合排序, 最新发布 and 最多点赞. Douyin's web API numbers them 0, 1 and 2 (综合 is 0, 最多点赞 is 1, 最新发布 is 2), which is what open-source crawlers expose as `sort_type`. [Douyin video search](/apis/douyin/videos/search/) gives them readable names in its `sort` parameter. The words "relevance" and "most liked" sound more precise than they are, so here is what each one actually gets you.

## The three orders

| `sort` | In the app | What comes first | Good for |
|---|---|---|---|
| `relevance` (default) | 综合排序 | Douyin's default mix for the keyword, the same list a user sees first | Seeing what a viewer sees; content research |
| `latest` | 最新发布 | The newest matching posts | Daily monitoring, catching posts soon after they go up |
| `most_liked` | 最多点赞 | The most liked of the posts search returns | Finding formats and hooks that already worked |

Douyin does not publish how 综合排序 is computed, and the order changes over time, so two runs of `relevance` a week apart rarely line up. `most_liked` ranks the posts search surfaces for that keyword; it is not an all-time chart of the topic. `latest` is the right order for monitoring, but it only covers what search chooses to show, so a post can be live and still not appear.

## What does not change with the order

- **Fields.** Each post has `id`, `url`, `type` (`video` or `image`), caption in `text`, `published_at`, likes, comments, shares, saves (`metrics.favorites`), hashtags and the author. `metrics.views` is null in every order because Douyin hides plays.
- **Price.** One page is one call, $0.022, whatever the order.
- **Paging.** About 7 posts a page (6 to 7 each time we paged 露营 to the end). Send `page.next_cursor` back as `cursor` and stop when `page.has_more` is false or you have enough; for how far one keyword goes, see [How many videos can one Douyin keyword return](/answers/douyin-search-result-limit/).

| Plan | Calls | Cost |
|---|---|---|
| One keyword, one page in each order | 3 | $0.066 |
| One keyword, 5 pages of `latest` | 5 | $0.11 |
| 10 keywords, 2 pages of `latest` a day for 30 days | 600 | $13.20 |

## Example: compare the orders for one keyword

```python
import os, requests

URL = "https://api.okdata.online/v1/douyin/search/videos"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

seen = {}
for order in ["relevance", "latest", "most_liked"]:
    body = requests.get(URL, headers=H, timeout=60,
                        params={"query": "露营装备", "sort": order,
                                "fields": "id,published_at,metrics.likes"}).json()
    ids = [p["id"] for p in body["data"]["items"]]
    seen[order] = set(ids)
    print(order, len(ids), "posts")
print("in all three:", len(seen["relevance"] & seen["latest"] & seen["most_liked"]))
```

The overlap is usually small, which is the point: each order shows a different slice of the same topic. Deduplicate on `id` if you combine them.

## A run: default order vs most liked this week

On 11 December 2026 we searched 露营装备 (camping gear) twice:

| Params | Posts | Posted | Likes |
|---|---|---|---|
| `query` only (default `relevance`) | 7 | 2024-05-26 to 2026-12-09 | 161 to 411,687, not in like order |
| `sort=most_liked` + `published_within=week` | 7 | 2026-12-04 to 2026-12-09 | 15,274 → 117, highest first |

The default order opened with a video from April (411,687 likes) and put one from two days earlier (3,032 likes) second: relevance mixes old hits with new posts. For what is taking off this week, use `most_liked` with `week`; for a daily watch, `latest` with `day`. The two calls came to $0.044.

## Limits

- Filter by time with `published_within` (`day`, `week`, `half_year`) and by length with `duration` (`under_1_min`, `1_to_5_min`, `over_5_min`). Users of other tools report Douyin's time filter letting older videos through; all 7 in the run above were inside the week, but check `published_at` yourself when it matters. For a window the three options don't cover (last month, say), page through `latest` and stop once `published_at` is older than its start.
- Search depth per keyword is set by Douyin, and pages run out. Narrower keywords (`露营装备 轻量化` rather than `露营`) widen what you can reach.
- Check `published_at` and `metrics.likes` yourself before drawing a cutoff; treat the order as Douyin's ranking, not a guarantee.
- For the endpoint overall, fields and the per-1,000 cost, see [Douyin video search API](/answers/douyin-video-search-api/); for a daily brand watch, see [Douyin keyword monitoring](/answers/douyin-keyword-monitoring/).

## Endpoints used

- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [Which pay-per-call APIs give an AI agent live data from Chinese social media?](https://okdata.online/answers/china-pay-per-call-social-data-ai-agents/)
- [What do view=compact and fields= do, and do they change the price?](https://okdata.online/answers/api-view-fields-params/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [How much do 1,000 Douyin videos or comments cost through an API?](https://okdata.online/answers/douyin-api-cost-per-1000/)
- [Can Douyin's official open platform API get other people's videos and comments?](https://okdata.online/answers/douyin-open-platform-api/)
- [How do you get Douyin Open Platform API access, what are the quotas, and is it free?](https://okdata.online/answers/douyin-open-platform-api-access/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)

## Sources

- [Douyin search filter: 综合排序, 最新发布 and 最多点赞, with sort_type 1 for most liked and 2 for latest (video_bug PR #37)](https://github.com/Sakeroux168/video_bug/pull/37) (read 2026-11-17)

Where people asked this (read 2026-11-17): 

- https://github.com/Sakeroux168/video_bug/pull/37

Updated 2026-12-11
