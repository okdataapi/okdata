Canonical page: https://okdata.online/answers/compare-data-api-pricing-units/

# How do I compare data API prices quoted per call, per result, per credit or per GB?

> Turn social data quotes priced per call, per result, per credit, per compute unit or per GB of proxy traffic into one number: cost per 1,000 usable items.

**Short answer: **Convert every quote to the cost of 1,000 usable items. For per-call pricing that is the price times the calls needed: okdata Xiaohongshu search is $0.045 for about 20 notes, so $2.25 per 1,000. For per-result pricing it is the price times 1,000, plus any per-run fees. Credits, compute units and proxy gigabytes need one more step, so test a real run before trusting the estimate.

Vendor A says $0.02 a request, vendor B says $1 per 1,000 results, vendor C sells credits, and a scraping platform bills compute units plus proxy traffic. None of those numbers can be compared directly. The one number that can: what 1,000 items you can actually use will cost.

## The formulas

| Quoted as | Cost per 1,000 items | Ask the vendor |
|---|---|---|
| Per call (per page) | price × ⌈1,000 ÷ items per page⌉ | How many items does a page really hold? Are empty pages billed? |
| Per result | price × 1,000, plus per-run or start fees | What counts as a result: replies, duplicates, ads? |
| Credits | credits per call × price per credit × calls | Do credits expire? Does the credit price change by plan? |
| Compute units | compute per run × unit price, plus proxy and storage | How much does a typical run of my size use? |
| Proxy per GB | GB per 1,000 pages × price per GB, plus your servers and time | How heavy are the pages? How many requests fail and retry? |

Scraping platforms that bill compute often charge compute units, proxies and storage for some scrapers and a fixed price per result for others, so the same platform can land in two rows. Proxy providers usually sell residential traffic by the gigabyte, and a page with video previews weighs far more than a text page.

## okdata in this table

Most endpoints are per call, so cost per 1,000 is printed next to each one: [Xiaohongshu note search](/apis/xiaohongshu/notes/search/) is $2.25, [TikTok video comments](/apis/tiktok/videos/comments/list/) $0.05. One endpoint is per item: [Official Account search](/apis/wechat_mp/accounts/search/) charges $0.064 per account returned, at least one and at most $0.64 per call. Every response states its own charge:

```bash
curl -s -G "https://api.okdata.online/v1/wechat_mp/search/accounts" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=36氪' | jq '.meta.billing, (.data.items | length)'
```

## The traps that wreck comparisons

- **Usable items.** If a third of what a vendor returns are duplicates from overlapping pages, its real cost per 1,000 is 50% higher.
- **Failures.** Ask whether failed requests, timeouts and blocked pages are billed. With proxies you always pay for the traffic, success or not.
- **Fields.** A cheap result without like counts or full text may force a second, pricier lookup.
- **Your time.** Compute and proxy pricing leaves the fixing to you when a platform changes.

Run each shortlisted option on the same 1,000-item job and divide the real invoice by the usable items. The [pricing page](/pricing/) lists cost per 1,000 for every endpoint here.

## Endpoints used

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Official Account search](https://okdata.online/apis/wechat_mp/accounts/search/) `wechat_mp.accounts.search`: $0.064 per account · at most $0.64 per call
- [TikTok video comments](https://okdata.online/apis/tiktok/videos/comments/list/) `tiktok.videos.comments.list`: $0.0025 per call · about 50 comments per page

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [TikTok comments in Python for sentiment analysis (2026)](https://okdata.online/guides/tiktok-comments-python/)
- [WeChat Official Account API in Python for RAG (2026)](https://okdata.online/guides/wechat-official-account-api-python/)
- [How to get a WeChat Official Account's articles and full text](https://okdata.online/guides/wechat-official-account-articles/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [Am I charged when a data API call fails or finds nothing?](https://okdata.online/answers/failed-api-calls-charged-refund/)
- [How do I choose between social media data API vendors?](https://okdata.online/answers/choose-social-media-data-api-vendor/)
- [What do view=compact and fields= do, and do they change the price?](https://okdata.online/answers/api-view-fields-params/)
- [Is there an API for WeChat article read counts and likes?](https://okdata.online/answers/wechat-article-read-count-api/)
- [How can a university outside China see what Chinese students say about it on Xiaohongshu (RedNote) and Zhihu?](https://okdata.online/answers/chinese-students-university-xiaohongshu-zhihu/)
- [TikTok data APIs: the Research API, scraping or a pay-per-call API (2026)](https://okdata.online/compare/tiktok-data-apis/)

## Sources

- [okdata docs: Billing (per call, per item, what costs nothing)](https://okdata.online/docs/billing/) (read 2026-11-12)
- [okdata price list (prices.json): unit, price, minimum and most per call for every endpoint](https://okdata.online/prices.json) (read 2026-11-12)

Updated 2026-11-12
