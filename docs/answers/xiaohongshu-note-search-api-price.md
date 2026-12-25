Canonical page: https://okdata.online/answers/xiaohongshu-note-search-api-price/

# How much does a Xiaohongshu (RedNote) note search API cost, per 1,000 notes and comments?

> What Xiaohongshu (RedNote) notes and comments cost through an API: per call, per 1,000 and for 10,000, with real page sizes and what Xiaohongshu's own open platform does not offer.

**Short answer: **On okdata, Xiaohongshu note search is $0.045 a call for a page of up to 20 notes, so 1,000 notes cost from $2.25 at full pages; in our run on 18 December 2026 the first two pages held 9 and 19 notes, about $3.21 per 1,000. Comments are $0.045 a page of about 10, $4.50 per 1,000, and Xiaohongshu's own open platform offers no notes or comments API to outside developers. The price is the same for every sort order.

[Xiaohongshu note search](/apis/xiaohongshu/notes/search/) costs $0.045 per call. A call is one page of results, up to 20 notes, each with title, text, images, likes, saves, comment count and the author. Overseas teams usually meet it as RedNote; the data is the same.

## What 1,000 notes and comments cost

| Job | Xiaohongshu's own API | okdata per call | Items per call (our run, 18 Dec 2026) | okdata per 1,000 |
|---|---|---|---|---|
| Notes from a keyword search | None: the open platform serves shops and their software vendors (orders, products, logistics) | $0.045 | 9, then 19 ("防晒霜 推荐") | about $3.21; $2.25 at full pages |
| Comments on one note | None for outside developers | $0.045 | 10 (a note with 83 comments) | $4.50 |
| One creator's notes | None | $0.035 | not run | $1.75 at full pages |

Search pages can come back short: our first page held 9 notes and the second 19, so a budget built on full pages of 20 is the floor, not the estimate. For 10,000 notes, plan on 500 to 1,100 calls, $22.50 to $49.50. Comments are the expensive part of Xiaohongshu work: 1,000 comments cost as much as 2,000 notes at full pages. What the official platform does offer, and who may join it, is on the [open platform page](/answers/xiaohongshu-open-platform-api/); the short answer for notes is on [whether Xiaohongshu has an official API](/answers/xiaohongshu-official-api/).

| Kind of service | How it bills | Cost of 1,000 notes | What to check |
|---|---|---|---|
| Pay-per-call data APIs | A price per request; one request returns one page | Price per call ÷ notes per page × 1,000 | How many notes a page really returns; whether comments cost more than search |
| Monthly data plans (unit price assumes the whole allowance is used) | A monthly fee for a set number of calls, credits or results | Monthly fee ÷ the notes the allowance covers × 1,000 | Usage below the allowance raises the real price per note |
| Pay-per-result scraping platforms | A rate per 1,000 results, sometimes plus compute time | The listed rate, plus compute or proxy charges where they apply | Minimum charges per run; whether a run needs your own logged-in account |

Each page is billed when it comes back. If you stop after three pages, you pay for three, and the bill for every call is in `meta.billing.amount`. The same view for other platforms: [posts](/answers/social-media-posts-cost-per-1000/), [comments](/answers/social-media-comments-cost-per-1000/), [Douyin](/answers/douyin-api-cost-per-1000/).

## Try it

```bash
curl -G "https://api.okdata.online/v1/xiaohongshu/search/notes" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=sunscreen' \
  --data-urlencode 'sort=latest'
```

`sort` can be `general`, `latest` or `popular`; `type` can limit results to `video` or `image` notes. Neither changes the price.

## The rest of the Xiaohongshu set

Full note text and every image: [note detail](/apis/xiaohongshu/notes/get/), $0.045 per note. Comments: [note comments](/apis/xiaohongshu/notes/comments/list/), $0.045 per page of about 10. Creator profiles and trending searches are on the [Xiaohongshu API page](/apis/xiaohongshu/). A new key comes with $0.20 of trial credit, enough for a few search pages.

## Spending less

- Search results already carry likes, saves and comment counts. Fetch note detail only for the notes you will read in full.
- For monitoring, sort by `latest` and stop paging once you reach notes you have already seen.
- Use `fields=id,title,metrics.likes` when a model reads the results; it saves tokens, not money, but tokens cost too.

## Endpoints used

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Xiaohongshu note comments](https://okdata.online/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.notes.comments.list`: $0.045 per call · about 10 comments per page
- [Xiaohongshu note detail](https://okdata.online/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`: $0.045 per call
- [Xiaohongshu account notes](https://okdata.online/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`: $0.035 per call · about 20 notes per page

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How can a university outside China see what Chinese students say about it on Xiaohongshu (RedNote) and Zhihu?](https://okdata.online/answers/chinese-students-university-xiaohongshu-zhihu/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [What does the Xiaohongshu (RedNote) Open Platform API offer, who can apply, and what does it cost?](https://okdata.online/answers/xiaohongshu-open-platform-api/)
- [Is there a Xiaohongshu MCP server that doesn't need a QR code login?](https://okdata.online/answers/xiaohongshu-mcp-qr-login-expires/)
- [On Xiaohongshu (RedNote), are saves or likes the better sign that people want to buy?](https://okdata.online/answers/xiaohongshu-saves-vs-likes-purchase-intent/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

- [小红书电商开放平台: 首页（工具型应用与自用型应用）](https://open.xiaohongshu.com/) (read 2026-12-18)
- [小红书电商开放平台: 开发者角色说明](https://open.xiaohongshu.com/document/developer/file/103) (read 2026-12-18)

Where people asked this (read 2026-11-12): 

- https://github.com/xpzouying/xiaohongshu-mcp/issues/874

Updated 2026-12-18
