Canonical page: https://okdata.online/answers/xiaohongshu-official-api/

# Does Xiaohongshu have an official API for searching notes and reading comments?

> What Xiaohongshu's official open platform, PGY and ad tools actually offer, why none of them lets you search public notes or export comments, and the practical options.

**Short answer: **Not for public content. Xiaohongshu's official platforms serve merchants, advertisers and partners with their own stores, ads and creator deals, and do not offer an endpoint to search anyone's notes or pull comments. For public notes, comments and creator profiles, okdata sells API access per call: $0.045 per search page and $0.045 per page of comments.

Product managers usually ask this first, before anyone writes a scraper: is there a proper, official Xiaohongshu API we can sign up for? The short answer is that there are official APIs, but they are about your own business on Xiaohongshu, not about reading what everyone else posts.

## What the official channels cover

- **Xiaohongshu open platform.** For merchants and service providers: store products, orders, after-sales, logistics and similar operations, with access granted per business.
- **PGY (蒲公英).** The creator marketplace where brands find creators, see their rates and audience data, and book sponsored notes. It is a web platform for advertisers, with its own data for deals made there.
- **Ads (聚光) and the creator center.** Campaign reporting for your ads, and analytics for your own account.

As far as the public documentation shows, none of these lets a developer search all public notes by keyword, list another account's notes or export the comments on someone else's note. Most teams discover this after applying.

## The practical route for public data

okdata offers that read-only layer as a plain HTTP API and an MCP server, with no account, contract or minimum:

| Job | Endpoint | Price |
|---|---|---|
| Search notes by keyword | [note search](/apis/xiaohongshu/notes/search/) | $0.045 per page of about 20 |
| Read a note | [note detail](/apis/xiaohongshu/notes/get/) | $0.045 |
| Comments | [note comments](/apis/xiaohongshu/notes/comments/list/) | $0.045 per page of about 10 |
| Creator profile | [account profile](/apis/xiaohongshu/users/get/) | $0.022 |

A typical pilot, 20 search pages and 50 comment pages, costs $3.15.

## First call

```bash
curl -G "https://api.okdata.online/v1/xiaohongshu/search/notes" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=咖啡机 推荐'
```

The response is the same shape on every platform: `data.items`, `page` for paging, and `meta.billing` showing what the call cost.

## Honest trade-offs

- It is public data only: no private notes, no audience demographics, no rates. Those stay in PGY.
- Fields Xiaohongshu does not show publicly, such as view counts, come back null with the reason in `meta.unavailable`.
- Each page is a separate charge; there is no flat monthly plan.

## When to use what

Use the open platform if you run a store on Xiaohongshu. Use PGY if you buy creator campaigns and want their private metrics. Use open-source scrapers like MediaCrawler for small one-off studies where account risk is acceptable. Use a per-call API when public data has to flow into a product or a weekly report. Prices for every platform are on the [pricing page](/pricing/).

Who may join Xiaohongshu's open platform, its rate limits and deposits are on [the Xiaohongshu Open Platform page](/answers/xiaohongshu-open-platform-api/); what 1,000 notes or comments cost is on [the Xiaohongshu price page](/answers/xiaohongshu-note-search-api-price/).

## Endpoints used

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Xiaohongshu note comments](https://okdata.online/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.notes.comments.list`: $0.045 per call · about 10 comments per page
- [Xiaohongshu account profile](https://okdata.online/apis/xiaohongshu/users/get/) `xiaohongshu.users.get`: $0.022 per call

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How do I add Xiaohongshu data to Cursor or Cline through MCP?](https://okdata.online/answers/cursor-cline-xiaohongshu-mcp/)
- [Is there a Xiaohongshu MCP server that doesn't need a QR code login?](https://okdata.online/answers/xiaohongshu-mcp-qr-login-expires/)
- [How can a university outside China see what Chinese students say about it on Xiaohongshu (RedNote) and Zhihu?](https://okdata.online/answers/chinese-students-university-xiaohongshu-zhihu/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [How much does a Xiaohongshu (RedNote) note search API cost, per 1,000 notes and comments?](https://okdata.online/answers/xiaohongshu-note-search-api-price/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

Where people asked this (read 2026-11-12): 

- https://dev.to/sami_8858131362756585e4f4/how-to-scrape-rednote-xiaohongshu-data-in-2026-the-complete-guide-25hk

Updated 2026-12-18
