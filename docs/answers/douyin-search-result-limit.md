Canonical page: https://okdata.online/answers/douyin-search-result-limit/

# How many videos can one Douyin search return, and why does it stop at a couple of hundred?

> Douyin video search returns about 7 videos a page and runs dry at roughly 150-180 per keyword. A real run of one keyword through all three sort orders, the overlap, and how to build a bigger sample.

**Short answer: **A couple of hundred per keyword. We paged the keyword 露营 (camping) to the end in all three sort orders with okdata: latest gave 161 unique videos over 25 pages, most_liked 153 over 25, and relevance 174 after 30 pages, still going but adding fewer new videos each page. All three together came to 224 unique videos. At $0.022 a page, the way to get more is more keywords, more than one sort, and deduplicating by video ID.

If you're researching a topic on Douyin (China's TikTok) and expect a keyword search to give you thousands of videos, you'll be disappointed: every tool runs dry after a couple of hundred. The limit is Douyin's. It only serves so many results per search, and no API can return what Douyin doesn't. When `page.has_more` turns false, you've reached the end.

## One keyword, three sort orders, paged to the end

On December 9, 2026 we searched 露营 (camping) with [Douyin video search](/apis/douyin/videos/search/) and kept paging in each sort order:

| Sort | Pages | Rows | Unique videos | Reached the end? |
|---|---|---|---|---|
| `latest` | 25 | 175 | 161 | Yes |
| `most_liked` | 25 | 179 | 153 | Yes |
| `relevance` | 30 | 212 | 174 | No, we stopped at page 30 |
| All three combined | 80 | 566 | **224** | |

What stood out:

- **About 7 videos a page.** 25 pages is only 150-odd videos.
- **Repeats within one sort.** Relevance returned 212 rows but only 174 distinct videos, so count by video `id`, not rows.
- **Relevance thins out.** The first 12 pages were almost all new videos; after page 13, often only 2 to 5 per page were new.
- **Other sorts help, but overlap a lot.** 100 videos appeared in all three. Combined, 224 unique, about 50 more than the best single sort.
- **"Latest" isn't only recent.** By the last page it had reached videos from 2022, so it doesn't replace ongoing monitoring.

## Getting a bigger sample

- **Split the keyword**: 露营装备 (camping gear), 露营 帐篷 (tents), 带娃露营 (camping with kids), winter camping, place names, brand names. Each keyword gets its own couple of hundred.
- **Use two sorts per keyword.** `relevance` plus `latest` covers most of it; `most_liked` adds a little.
- **Deduplicate by `id`.**
- **Accumulate over time.** Pull the first few pages of `latest` daily; a month of that beats one deep crawl.

## Cost

| Plan | Calls | Cost |
|---|---|---|
| 1 keyword, 1 sort, to the end | ~25 | $0.55 |
| This run: 1 keyword, 3 sorts | 80 | $1.76 |
| 10 keywords × 2 sorts × 5 pages | 100 | $2.20 |
| 10 keywords, latest, 1 page a day for 30 days | 300 | $6.60 |

## Example

```bash
curl -s -G "https://api.okdata.online/v1/douyin/search/videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=露营" \
  --data-urlencode "sort=latest"
# pass page.next_cursor back as cursor for the next page; stop when page.has_more is false
```

You can try a search for free first in the [Douyin search tool](/tools/douyin-search/).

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

- [Douyin search crawler: scrolling the results page further brings up a captcha after about 30 scrolls (掘金)](https://juejin.cn/post/7514983928378228774) (read 2026-12-09)

Where people asked this (read 2026-11-12): 

- https://juejin.cn/post/7514983928378228774

Updated 2026-12-09
