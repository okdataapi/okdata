Canonical page: https://okdata.online/answers/xiaohongshu-search-result-limit/

# Why does Xiaohongshu search stop after about 200 notes per keyword, and how do I get more?

> Why Xiaohongshu (RedNote) keyword search runs dry after a couple of hundred notes in every tool, and how splitting keywords and sort orders widens coverage.

**Short answer: **The ceiling is on Xiaohongshu's side: its search only serves a limited number of pages per query, so every scraper and API hits it, okdata included. To cover more, split the topic into narrower keywords and run each with more than one sort order, deduplicating by note ID; at $0.045 a page, 20 keyword and sort combinations of 5 pages each cost $4.50.

You search "sunscreen" expecting thousands of notes, and the tool stops at roughly 200 to 220. Switching scrapers does not help; people report the same number with every open-source client. That is because Xiaohongshu itself stops handing out pages for a query after a certain depth. No API can make it return results it does not serve, and we will not pretend otherwise: when Xiaohongshu stops, `page.has_more` turns false.

What you can change is how many different queries you ask.

## Widen the net

With [Xiaohongshu note search](/apis/xiaohongshu/notes/search/):

- **Narrower keywords.** "sunscreen" becomes "sunscreen oily skin", "sunscreen for kids", "sunscreen 50ml review", brand names, ingredients. Each is a fresh query with its own result depth.
- **Several sort orders.** `general`, `latest` and `popular` return overlapping but different sets.
- **Note type.** `type=video` and `type=image` split the pool again.
- **Deduplicate by `id`.** Overlap is normal; count unique notes, not rows.
- **Repeat over time.** With `sort=latest`, running daily collects new notes as they appear, so a month of daily runs builds a far larger set than one big crawl.

## Budget it

| Plan | Calls | Cost |
|---|---|---|
| 1 keyword, pages until it stops (about 10) | 10 | $0.45 |
| 10 keywords × 2 sorts × 5 pages | 100 | $4.50 |
| 10 keywords, `latest`, 1 page daily for 30 days | 300 | $13.50 |

## Example

```bash
for kw in "防晒 油皮" "防晒 儿童" "防晒霜 测评"; do
  for s in general latest popular; do
    curl -s -G "https://api.okdata.online/v1/xiaohongshu/search/notes" \
      -H "Authorization: Bearer $OKDATA_API_KEY" \
      --data-urlencode "query=$kw" -d "sort=$s" -d "fields=id,title,metrics.likes" >> notes.jsonl
    echo >> notes.jsonl
  done
done
```

Then deduplicate on `id` in your notebook or sheet.

## Also worth knowing

- Results can differ from what you see in the app, which personalizes search for each logged-in user.
- Each page is a separate charge, so cap pages per query; the last pages of a query tend to add the fewest new notes.
- Engagement counts in search results are enough for ranking. Fetch [note detail](/apis/xiaohongshu/notes/get/) only for notes you will read.

## Is a bigger dataset available anywhere?

Not from public search. Xiaohongshu's official channels, such as its open platform and the PGY creator marketplace, serve merchants and advertisers and do not offer bulk keyword exports. For academic or market research needing a large sample, the keyword-splitting approach above is the honest path. The [content research](/solutions/content-research/) page shows how to plan keyword sets.

## Endpoints used

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [What do view=compact and fields= do, and do they change the price?](https://okdata.online/answers/api-view-fields-params/)
- [How can a university outside China see what Chinese students say about it on Xiaohongshu (RedNote) and Zhihu?](https://okdata.online/answers/chinese-students-university-xiaohongshu-zhihu/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [What does it cost to pull 1,000 posts from X, TikTok, Weibo or Xiaohongshu through an API?](https://okdata.online/answers/social-media-posts-cost-per-1000/)
- [How much does a Xiaohongshu (RedNote) note search API cost, per 1,000 notes and comments?](https://okdata.online/answers/xiaohongshu-note-search-api-price/)
- [Does Xiaohongshu have an official API for searching notes and reading comments?](https://okdata.online/answers/xiaohongshu-official-api/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/ReaJason/xhs/issues/17
- https://github.com/cv-cat/Spider_XHS/issues/92

Updated 2026-11-12
