Canonical page: https://okdata.online/compare/social-media-data-apis/

# How to choose a social media data API (2026)

> Five things to check before you pick a source of social media data: failed-call charges, logins, Chinese platforms, AI and MCP access, and how you pay. Approaches compared, sources dated.

Check five things before you commit: who pays when a call fails, whether you need a platform login or cookie, how far the Chinese platforms go, whether an AI agent can use it over MCP, and how you can pay. okdata has 1408 endpoints on 146 platforms from $0.00033 a call and needs no platform account; a call that reaches the platform is charged even when it comes back empty or failed, while calls stopped before that are free. The other options were checked on 2026-11-12.

Updated 2026-12-12 · Other options checked on 2026-11-12

There are four broad ways to get public social media data into your code: the platform's own API, a crawler you run yourself, a general-purpose scraping service where you rent someone else's scraper, and a per-call data API that hands back ready-made JSON. Which one fits depends less on the headline price than on what happens around each call: the failures, the logins, the platforms you actually need and who will be making the calls. The five criteria below are the ones that usually decide it.

## What to compare first

**Who pays for a failed call.** Calls fail. A post gets deleted, a platform blocks a request, a request times out. Find out whether you are billed for those, and whether a retry after a dropped connection can bill you twice. A low price per 1,000 items means less than it seems if a fifth of the calls come back empty, so count those calls in the budget.

**Login and cookie needs.** Some routes need a platform account of your own: a QR login, a cookie pasted into a config file, or a browser profile that has to stay signed in. That account can expire, get logged out by another session or be restricted. Other routes need only an API key.

**Chinese platform coverage.** Douyin, Xiaohongshu, WeChat Official Accounts, WeChat Channels, Bilibili, Weibo, Kuaishou and Zhihu each have their own IDs, signatures and login rules. Check which of them a source covers and how deep it goes: search only, or also comments, profiles and an account's full history.

**AI and MCP readiness.** If an agent will do the calling, check whether there is an MCP server, whether it runs on your machine or at a hosted URL, and whether the agent can learn the price of a call before it spends anything. MCP is an open standard for connecting AI applications to outside tools and data, so one server works in many clients. Machine-readable docs, such as an OpenAPI file or Markdown copies of the pages, help an agent too.

**How you pay.** Subscription or prepaid balance, the smallest top-up, the currency, and whether card, Alipay or WeChat Pay work. For a team in China, or a researcher outside it, this alone can rule an option in or out.

## Side by side

The table compares approaches, not products. The official APIs are named because each platform has exactly one; their facts come from the official pages under Sources, read on 2026-11-12, and where a page does not say, the cell says so. The other rows are categories: check the specific tool or provider against its own pages.

| Option | A failed call | Platform login | Douyin, Xiaohongshu, WeChat | AI and MCP | How you pay |
|---|---|---|---|---|---|
| X API (official) | Reads are charged per resource returned; the same resource is not charged again within one UTC day | A developer account, with credits bought in the Developer Console | X only | Not stated on its pricing page as of 2026-11-12 | Prepaid credits, pay per use: $5 per 1,000 posts read, capped at 3 million post reads a month |
| YouTube Data API (official) | Every request, invalid ones included, costs at least one quota unit | A Google Cloud project; caption downloads need permission to edit the video | YouTube only | Not stated on its quota page as of 2026-11-12 | A free daily quota: 100 search.list calls, 100 uploads and 10,000 units for everything else; more by request |
| Open-source crawler you run | Your server, proxies and accounts cost the same whether a run works or not | Usually a QR or cookie login with your own account, kept in a browser | Depends on the project; each platform needs its own login and its own fixes when it changes | Depends on the project | Free; licences vary, and some forbid commercial use |
| General-purpose scraping APIs and actor marketplaces | Depends on the provider and on each scraper's own terms; read both | Depends on the scraper; check whether it asks for your cookies | Depends on the scraper | Check the provider's docs | Check the provider's pricing page |
| Other per-call social data APIs | Read each provider's billing terms | Usually an API key | Coverage differs most on WeChat; compare endpoint lists | Check the provider's docs | Check the provider's pricing page |
| okdata | Charged once at the normal price if it reached the platform, empty, `not_found`, failed and timed-out answers included; bad parameters, rate limits and balance problems are free | None: one API key | Douyin, Xiaohongshu, WeChat Official Accounts and Channels, Bilibili, Weibo, Kuaishou, Zhihu | Hosted MCP server at `https://api.okdata.online/mcp`; `find` and `describe` are free | A US-dollar balance, $0.20 trial credit, top-ups from $15 by card, Alipay or WeChat Pay |

## Where okdata differs

- **One response shape across platforms.** A Douyin video and an X post both come back as a post with `text`, `author`, `published_at` and `metrics`. Swapping [Douyin video search](https://okdata.online/apis/douyin/videos/search/) for [TikTok video search](https://okdata.online/apis/tiktok/videos/search/) changes the path, not your parser.
- **Prices before the call.** Every endpoint page and [prices.json](https://okdata.online/prices.json) list the price, and through MCP the free `describe` tool tells an agent what a call will cost. A page of [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) is $0.045, a page of [X post search](https://okdata.online/apis/x/posts/search/) $0.006, and a [YouTube transcript](https://okdata.online/apis/youtube/videos/transcript/get/) $0.005, for any public video that has captions.
- **One charge per call.** A call that reaches the platform is charged once at its listed price, even when the answer is empty or the platform fails, and retries on our side do not add to it. Calls stopped before the source, such as bad parameters or rate limits, are free. Send an `Idempotency-Key` header; the same request with the same key within 24 hours returns the stored answer with `meta.replayed: true` and no new charge.
- **No account of yours is involved.** There is no QR code to scan, no cookie to refresh and no account to get restricted.
- **Payment from inside or outside China.** Card through Stripe, or Alipay and WeChat Pay.

## When okdata is the wrong choice

- **You need to post, reply, like or send messages.** okdata reads public data only. Use the platform's official API or its own tools.
- **You need private numbers about accounts you own**, such as your X bookmarks or your WeChat account's daily follower changes. The official APIs give you those under your own credentials, and X prices reads of your own data at $1 per 1,000 resources.
- **You need only a little YouTube metadata.** The YouTube Data API's free daily quota covers small jobs at no cost.
- **The platform is not in the catalog**, for example Baidu Tieba threads or Douban groups. An open-source crawler or a general-purpose scraper is the way there.
- **You run very high volumes and have engineers to spare.** At some scale your own crawlers can cost less per item; [self-hosted scraper vs API cost](https://okdata.online/answers/self-hosted-scraper-vs-api-cost/) works through the numbers, and [scraping it yourself vs a per-call API](https://okdata.online/compare/scraping-vs-data-api/) compares the upkeep.

## How to try it

Sign up and you get $0.20 of credit with no card, enough for a few searches and comment pages. Each endpoint page and the [pricing page](https://okdata.online/pricing/) show what a call costs. The [quickstart](https://okdata.online/docs/quickstart/) walks through the first request:

```bash
curl -G "https://api.okdata.online/v1/douyin/search/videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=露营' \
  --data-urlencode 'fields=id,text,author.name,metrics.likes'
```

To let an agent do the work, add the [MCP server](https://okdata.online/mcp/) to Claude, Cursor, Codex or ChatGPT and ask it to state the cost of a task before it starts.

## Questions

### Is a failed call charged on okdata?

Yes, if it reached the platform. An empty answer, an item that no longer exists (`not_found`), a platform error or a timeout is charged once at the endpoint's normal price. Calls refused before that are free: bad parameters (`invalid_params`), insufficient balance, key problems and rate limits. When a charge was made, the error body carries `charged: true` and `amount`; for `rate_limited` it also says how many seconds to wait. See [failed calls and refunds](https://okdata.online/answers/failed-api-calls-charged-refund/).

### Do I need a Douyin or Xiaohongshu account?

No. Every call is an HTTPS request with your okdata key. You never hand over a cookie, scan a QR code or run signature code.

### Is the official API always the safer choice?

For your own accounts and for anything that writes, yes. For public data about accounts you do not control, official routes are often narrower: YouTube's captions download, for example, works only for videos you have permission to edit. [Official APIs vs third-party data APIs](https://okdata.online/compare/official-apis-vs-data-apis/) goes platform by platform.

### Can an AI agent use it without code?

Yes. Connect `https://api.okdata.online/mcp` in an MCP client with your key in the `Authorization` header. The agent finds an endpoint, reads its price for free and calls it; only the call is charged.

### Can I pay with Alipay or WeChat Pay?

Yes. Top-ups start at $15 and can be paid by card, Alipay or WeChat Pay. Top-ups are final, so start with the trial credit and a small top-up. See [paying with Alipay or WeChat Pay](https://okdata.online/answers/pay-for-data-api-alipay-wechat-pay/).

## Endpoints mentioned

- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.search.videos`: $0.022 per call · about 7 videos per page
- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.search.notes`: $0.045 per call · about 20 notes per page
- [TikTok video search](https://okdata.online/apis/tiktok/videos/search/) `tiktok.search.videos`: $0.0025 per call · about 30 videos per page
- [X post search](https://okdata.online/apis/x/posts/search/) `x.search.posts`: $0.006 per call · about 20 posts per page
- [YouTube video transcript](https://okdata.online/apis/youtube/videos/transcript/get/) `youtube.get.video_transcript`: $0.005 per call

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [TikTok comments in Python for sentiment analysis (2026)](https://okdata.online/guides/tiktok-comments-python/)
- [How to search X (Twitter) posts by keyword and export them](https://okdata.online/guides/x-search-posts-by-keyword/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How to get YouTube video transcripts from a keyword search](https://okdata.online/guides/youtube-video-transcript/)
- [What does it cost to pull 1,000 posts from X, TikTok, Weibo or Xiaohongshu through an API?](https://okdata.online/answers/social-media-posts-cost-per-1000/)
- [Should I use a platform's official API or a third-party social data API?](https://okdata.online/answers/official-api-vs-third-party-social-data/)
- [Is there an MCP server that gives Claude TikTok, YouTube and X data?](https://okdata.online/answers/tiktok-youtube-x-mcp-server/)
- [How do I give a LangChain or LangGraph agent social media data tools?](https://okdata.online/answers/langchain-mcp-social-data-tools/)

## Sources

- [X API pay-per-usage pricing and credits](https://docs.x.com/x-api/getting-started/pricing) (read 2026-11-12)
- [YouTube Data API: Getting started (quota usage)](https://developers.google.com/youtube/v3/getting-started) (read 2026-11-12)
- [YouTube Data API: Captions download](https://developers.google.com/youtube/v3/docs/captions/download) (read 2026-11-12)
- [What is the Model Context Protocol (MCP)?](https://modelcontextprotocol.io/docs/getting-started/intro) (read 2026-11-12)
- [okdata docs: billing, holds and what is free](https://okdata.online/docs/billing/) (read 2026-11-12)

## Other comparisons

- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [TikTok data APIs: the Research API, scraping or a pay-per-call API (2026)](https://okdata.online/compare/tiktok-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [X (Twitter) data APIs: official pay-per-use, scraping or a third-party API (2026)](https://okdata.online/compare/x-twitter-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [How to collect Douyin comments: API, crawler or no-code (2026)](https://okdata.online/compare/douyin-comment-scraping/)
- [Douyin data APIs: official vs third-party vs open-source (2026)](https://okdata.online/compare/douyin-data-apis/)
- [WeChat article APIs: official vs third-party vs open-source (2026)](https://okdata.online/compare/wechat-article-data-apis/)
- [Ways to get WeChat Official Account data: the official API, RSS bridges and data APIs](https://okdata.online/compare/wechat-official-account-data-apis/)
- [Xiaohongshu data APIs: official, third-party or open-source (2026)](https://okdata.online/compare/xiaohongshu-data-apis/)
