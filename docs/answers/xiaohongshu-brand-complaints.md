Canonical page: https://okdata.online/answers/xiaohongshu-brand-complaints/

# How do I find complaints about a brand on Xiaohongshu?

> Find negative Xiaohongshu (RedNote) notes and comments about a brand or product: the search words users actually write, a comment pull, and a cost per report.

**Short answer: **Search the brand together with the words Xiaohongshu users use for bad experiences (避雷, 踩雷, 翻车, 拔草) sorted by latest, then pull the comments on the notes that drew the most discussion and filter them. With okdata a weekly report of 10 search pages and 30 comment pages costs $2.25.

Complaints on Xiaohongshu rarely say "complaint". They look like a note titled "避雷！这款面霜千万别买" with 300 comments agreeing, or a calm review where the real problem sits in the replies. A brand team that only searches its brand name sees mostly ads and fan posts. The trick is to search the way unhappy users write.

## Step 1: search with complaint words

Run [Xiaohongshu note search](/apis/xiaohongshu/notes/search/) for the brand or product name combined with words like 避雷 (steer clear), 踩雷 (got burned), 翻车 (went wrong), 拔草 (talked out of buying), 难用 (hard to use), 过敏 (allergic), 售后 (after-sales). Use `sort=latest` for monitoring, `sort=popular` for the notes doing the most damage.

## Step 2: read the comments where it matters

For the notes with the highest comment counts, pull [note comments](/apis/xiaohongshu/notes/comments/list/). Comments carry text, likes, reply counts and IP location; sorting by likes shows which complaints other users agree with.

## Step 3: filter

A keyword filter (refund, fake, broke, rash, customer service) catches most of it. An LLM pass grouping comments into themes catches the rest. Keep the note link next to each quote so someone can reply.

## Cost of a weekly report

| Step | Calls | Cost |
|---|---|---|
| 5 complaint phrasings × 2 pages | 10 | $0.45 |
| Top 10 notes × 3 comment pages | 30 | $1.80 |
| Per week | 40 | $2.25 |

## Example

```bash
for w in 避雷 踩雷 翻车 售后; do
  curl -s -G "https://api.okdata.online/v1/xiaohongshu/search/notes" \
    -H "Authorization: Bearer $OKDATA_API_KEY" \
    --data-urlencode "query=某品牌 $w" -d sort=latest \
    -d fields=id,title,url,metrics.comments,published_at
done
```

## Limits

- Top-level comments only. Each carries its reply count; heated threads show up as comments with many replies.
- Search matching is fuzzy; read before escalating.
- Only public content. Complaints in private groups or messages are not visible to anyone outside them.
- Every page is a separate charge, so cap pages per phrase.

## Alternatives

Social listening suites do this with dashboards and alerting and suit teams that want no scripts. MediaCrawler can collect the same notes and comments with a logged-in account. For the full routine, including Douyin and Weibo, see [word-of-mouth monitoring](/solutions/word-of-mouth/).

## Endpoints used

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Xiaohongshu note comments](https://okdata.online/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.notes.comments.list`: $0.06 per call · about 10 comments per page
- [Xiaohongshu note detail](https://okdata.online/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`: $0.045 per call

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How do I get Xiaohongshu (RedNote) note data in bulk?](https://okdata.online/answers/xiaohongshu-batch-notes-data/)
- [How can a university outside China see what Chinese students say about it on Xiaohongshu (RedNote) and Zhihu?](https://okdata.online/answers/chinese-students-university-xiaohongshu-zhihu/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [How much does a Xiaohongshu (RedNote) note search API cost, per 1,000 notes and comments?](https://okdata.online/answers/xiaohongshu-note-search-api-price/)
- [Is there a Xiaohongshu MCP server that doesn't need a QR code login?](https://okdata.online/answers/xiaohongshu-mcp-qr-login-expires/)
- [How do I get Douyin, Xiaohongshu and WeChat data into Qwen?](https://okdata.online/answers/qwen-douyin-xiaohongshu-data/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)

## Sources

Where people asked this (read 2026-11-17): 

- https://github.com/huihuidawang231222-del/social-media/issues/2
- https://github.com/xpzouying/xiaohongshu-mcp/issues/214

Updated 2026-11-12
