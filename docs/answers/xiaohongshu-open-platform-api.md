Canonical page: https://okdata.online/answers/xiaohongshu-open-platform-api/

# What does the Xiaohongshu (RedNote) Open Platform API offer, who can apply, and what does it cost?

> RedNote's open platform is a commerce API for orders, products and logistics, open to mainland-China companies and enterprise shops, with 10,000 to 20,000 yuan deposits. No note search.

**Short answer: **Xiaohongshu's (RedNote's) Open Platform is an e-commerce platform for shop orders, after-sales, products, inventory, logistics and finance, open only to companies registered in mainland China and to enterprise shops, and its API list has no endpoint for searching notes or reading comments; for public notes and comments, okdata charges $0.045 per search page and $0.045 per page of comments. Software vendors who list apps in its service market also pay a deposit per category, from 10,000 yuan for an order-printing tool to 20,000 yuan for an enterprise ERP, added up per app, and a newly connected vendor's default limit is 100 requests a second per app.

Overseas brands and agencies looking for RedNote data often find open.xiaohongshu.com and assume it is the official route to notes, comments and creators. The page is titled 电商开放平台, the e-commerce open platform. It exists so that shops and the software vendors who serve them can connect orders, products and logistics to their own systems. Here is what Xiaohongshu's own documentation says about scope, eligibility, rate limits and deposits, read on 18 December 2026.

## Xiaohongshu Open Platform scope, limits and costs, from the official docs (read 18 Dec 2026)

| Topic | What the documentation says | Source |
|---|---|---|
| What it is for | Two kinds of app: tool apps for developers, which serve shops that authorize them with ERP, order printing, product listing and inventory; and in-house apps for a shop's own systems | [Home page](https://open.xiaohongshu.com/) |
| API groups | Common, orders, after-sales, products, inventory, asset library, logistics, finance, instant retail, membership and goods-supply (供货商) APIs | [API documentation](https://open.xiaohongshu.com/document/api) |
| Who can join | Software vendors: a company registered in mainland China, in good standing, founded at least a year ago, with system integration or software development, transfer, consulting or services in its business scope, and not on the list of abnormal businesses. In-house developers: an enterprise Xiaohongshu shop in normal operation, for its own shop only; individual and sole-proprietor shops are excluded | [Developer roles](https://open.xiaohongshu.com/document/developer/file/103) |
| Sign-up | Register with an email address; pass the qualification review before creating an app; an in-house developer binds the shop's main account | [Developer guide](https://open.xiaohongshu.com/document/developer) |
| Rate limits | 99.9% availability; a newly connected vendor gets 100 requests a second per app by default and 200 a second per method; existing vendors get 1.5 times their peak QPS per app and 2.5 times per method; big sales events can be reported in advance for a higher limit | [Rate limits](https://open.xiaohongshu.com/document/developer/file/292) |
| Deposits | Vendors listing in the service market deposit per category: 20,000 yuan each for enterprise ERP and cross-border ERP; 10,000 yuan each for one-click product moving, product optimization, order printing, order processing, live-stream tools, image tools and warehouse management; deposits add up, so an order-printing tool plus a product-moving tool means 20,000 yuan | [Deposits](https://open.xiaohongshu.com/document/developer/file/110) |
| Per-call price | None listed in the documents above | — |

There is no API group for notes, comments, search or creators. Whether Xiaohongshu's creator-deal and advertising tools can stand in is covered on [Does Xiaohongshu have an official API for searching notes and reading comments?](/answers/xiaohongshu-official-api/).

## When the official API is enough

- You run a shop on Xiaohongshu and want orders, after-sales, inventory and shipping in your own ERP or warehouse system. The in-house role is built for this.
- You are a software company in mainland China building ERP, order-printing or listing tools for Xiaohongshu merchants, and you are ready to pay the category deposit and list in the service market.
- Your traffic fits inside the default 100 requests a second, and you report big sales events ahead of time.

If you want public notes, comment threads or creator profiles for market research, campaign tracking or influencer shortlists, the open platform cannot help: it has no such endpoints, and both roles require a Chinese company or an enterprise shop.

## What the same jobs cost on okdata

okdata charges per call, with no qualification review and no deposit. A new key comes with $0.20 of trial credit.

| Job | Endpoint | Cost |
|---|---|---|
| One page of note search | [Xiaohongshu note search](/apis/xiaohongshu/notes/search/) | $0.045, up to 20 notes |
| One page each for 10 keywords | note search ×10 | $0.45 |
| 100 comments on one note | [Xiaohongshu note comments](/apis/xiaohongshu/notes/comments/list/) ×10 | $0.45 |
| A creator's latest 100 notes | [Xiaohongshu creator notes](/apis/xiaohongshu/users/notes/list/) ×5 | $0.175 |

On 18 December 2026 a search for 防晒霜 推荐 ("sunscreen recommendations") returned 9 notes on the first page and 19 on the second, each page at $0.045. The cost of 1,000 notes and comments is worked out on [How much does a Xiaohongshu (RedNote) note search API cost?](/answers/xiaohongshu-note-search-api-price/).

## Try it

```bash
curl -G "https://api.okdata.online/v1/xiaohongshu/search/notes" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=防晒霜 推荐" \
  -d sort=popular
```

You get one page of notes with title, a snippet of the text, author, publish time and like, comment and save counts. Pass a note's id to [Xiaohongshu note comments](/apis/xiaohongshu/notes/comments/list/) for its comments.

## Related

- [Does Xiaohongshu have an official API for searching notes and reading comments?](/answers/xiaohongshu-official-api/)
- [How much does a Xiaohongshu (RedNote) note search API cost?](/answers/xiaohongshu-note-search-api-price/)
- [Xiaohongshu data APIs compared](/compare/xiaohongshu-data-apis/)
- [Official APIs vs data APIs](/compare/official-apis-vs-data-apis/)

## Endpoints used

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Xiaohongshu note comments](https://okdata.online/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.notes.comments.list`: $0.045 per call · about 10 comments per page
- [Xiaohongshu account notes](https://okdata.online/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`: $0.035 per call · about 20 notes per page

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How much does a Xiaohongshu (RedNote) note search API cost, per 1,000 notes and comments?](https://okdata.online/answers/xiaohongshu-note-search-api-price/)
- [How can a university outside China see what Chinese students say about it on Xiaohongshu (RedNote) and Zhihu?](https://okdata.online/answers/chinese-students-university-xiaohongshu-zhihu/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [Does Xiaohongshu have an official API for searching notes and reading comments?](https://okdata.online/answers/xiaohongshu-official-api/)
- [How do I find Xiaohongshu KOLs in a niche and get their follower counts?](https://okdata.online/answers/xiaohongshu-find-kol-creators/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

- [Xiaohongshu e-commerce open platform: home page](https://open.xiaohongshu.com/) (read 2026-12-18)
- [Xiaohongshu e-commerce open platform: API documentation](https://open.xiaohongshu.com/document/api) (read 2026-12-18)
- [Xiaohongshu e-commerce open platform: developer guide](https://open.xiaohongshu.com/document/developer) (read 2026-12-18)
- [Xiaohongshu e-commerce open platform: rate limits (v1.0, 14 Sep 2024)](https://open.xiaohongshu.com/document/developer/file/292) (read 2026-12-18)
- [Xiaohongshu e-commerce open platform: developer roles](https://open.xiaohongshu.com/document/developer/file/103) (read 2026-12-18)
- [Xiaohongshu e-commerce open platform: service market deposits](https://open.xiaohongshu.com/document/developer/file/110) (read 2026-12-18)

Where people asked this (read 2026-12-18): 

- https://open.xiaohongshu.com/
- https://open.xiaohongshu.com/document/developer/file/292

Updated 2026-12-18
