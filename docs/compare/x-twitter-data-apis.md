Canonical page: https://okdata.online/compare/x-twitter-data-apis/

# X (Twitter) data APIs: official pay-per-use, scraping or a third-party API (2026)

> Ways to get public X (Twitter) data in 2026: X's own pay-per-use API, scraping and third-party pay-per-call APIs, compared on cost per 1,000 posts, search depth, terms and upkeep.

okdata reads public X data with one key and no X developer app: post search costs $0.006 a page of about 20 posts, about $0.30 per 1,000, profiles $0.0035 each and trends $0.012 a call. X's own API is pay-per-use with no subscription: $5 per 1,000 posts read, $10 per 1,000 users and 1 cent per trends request; recent search covers 7 days, full-archive search is open to pay-per-use accounts, post reads are capped at 3 million a month, and it is the route for posting, DMs and your own account's data. Scraping X yourself costs nothing in code but breaks X's terms, which set liquidated damages of $15,000 per million posts above a million in 24 hours; third-party pay-per-call APIs differ in page size, search depth and coverage.

Updated 2026-12-18 · Other options checked on 2026-12-17

X now sells its own API per use, so the official route and the alternatives are all priced per post, per page or per call. What still separates them is the unit, how far back search reaches, what you may do with the data afterwards, and who keeps the thing running. First what okdata returns and what it costs, then one small job run on 17 December 2026 and priced both ways, then the options side by side.

## What okdata returns and what it costs

okdata is a read-only data API billed per call: 148 platforms behind one key, with no X account or developer app needed. For X:

- [Post search](https://okdata.online/apis/x/posts/search/): latest or top, and X's search operators work, such as quoted phrases, `lang:`, `since:` and `until:` ([which operators work](https://okdata.online/answers/x-search-operators-api/)). $0.006 a page of about 20 posts, about $0.30 per 1,000.
- [Account posts](https://okdata.online/apis/x/users/posts/list/): an account's posts, newest first, $0.0025 a page.
- [Profiles](https://okdata.online/apis/x/users/get/): followers, following, post count and bio by handle or ID, or up to 100 IDs in one call, $0.0035 per account.
- [One post](https://okdata.online/apis/x/posts/get/) by ID or link, with views, likes, reposts and replies: $0.0025.
- [Replies](https://okdata.online/apis/x/posts/replies/list/) at $0.0035 a page of about 35, and [quote posts](https://okdata.online/apis/x/posts/quotes/list/) at $0.00033 each.
- [Trends](https://okdata.online/apis/x/trends/list/), worldwide or for one country, $0.012 a call. The [X trends board](https://okdata.online/tools/hot-search/x/) shows them for free, no key.

New accounts usually get $0.20 of trial credit, and the same key works in Claude, Cursor and other agents through the [MCP server](https://okdata.online/mcp/).

## One job, priced both ways

On 17 December 2026, between 03:42 and 03:45 UTC, we ran a small job through okdata with a test key and priced the same reads at the rates on X's pricing page that day: $5 per 1,000 posts, $10 per 1,000 users and 1 cent per trends request.

| Step | What came back | okdata | At X's listed rates |
|---|---|---|---|
| Latest posts for `"claude code"`, 5 pages | 100 posts from 82 accounts, all written in the previous 12.4 minutes: 49 in Japanese, 25 in English, 24 in Chinese | $0.03 | $0.50 for 100 post reads |
| The same phrase with `since:2025-06-01 until:2025-06-02`, sorted by top | 20 posts from 1–3 June 2025 | $0.006 | $0.10 for 20 post reads, through full-archive search |
| Profiles of the 18 accounts on the first page, in one call | 18 profiles, from 59 to 21,665 followers | $0.063 | $0.18 for 18 user reads |
| The most-replied of those June posts, then one page of its replies | The post (130,243 views, 1,021 likes, 55 replies) and 35 of the replies | $0.006 | $0.18 for 36 post reads |
| United States trends | 29 topics | $0.012 | 1 cent |
| All of it | | $0.117 | $0.97 |

Two things stand out. Volume sets the bill more than any unit price: the newest 100 posts for one product name covered 12.4 minutes, so following that phrase around the clock means thousands of posts a day, at $5 per 1,000 on X's API and about $0.30 per 1,000 here. And trends are the one read in this job that costs more here than on X's API: $0.012 a call against 1 cent. X does not charge twice for the same post within a UTC day, which changes nothing in this run but helps a job that rereads the same posts.

## The comparison

The X API row comes from X's own pricing, search, rate-limit and policy pages, read on 2026-12-17. The other rows describe what each kind of option has in common; for any one service, its own docs and pricing page are what count.

| Option | Data | Cost | Account and setup | Risk and upkeep | Suits |
|---|---|---|---|---|---|
| X API, pay-per-use (official) | Recent search (last 7 days) and full-archive search back to March 2006, users, trends, post counts, likes, lists and Spaces; posting, DMs and your own account's data | $5 per 1,000 posts read, $10 per 1,000 users, 1 cent per trends request, $1 per 1,000 for your own data; post reads capped at 3 million a month; up to $70 of one-time credit for new paying accounts | An X account, the developer console, an app, a card and prepaid credits | Sanctioned by X; what you pass on to others is limited to post and user IDs | Products that post or manage accounts, full-archive research, anything that must run on X's own terms |
| Scraping X yourself | What a logged-in browser sees | Free in code; you supply accounts, proxies and time | Logged-in X accounts | Against X's terms, with liquidated damages above a million posts a day; accounts get locked and scrapers break when X changes | One-off checks and learning |
| Third-party pay-per-call APIs | Public posts, search, profiles, replies, trends; coverage varies | Per post, per page or per call; page sizes and search depth differ | An API key; no X developer app | No scraper to maintain; depends on the service and its terms | Public X data in code or an AI agent |
| okdata | Search with X operators (back to June 2025 in our run), account posts, profiles in batches of up to 100, posts with views, replies, quotes, trends by country | Search $0.006 a page (about $0.30 per 1,000 posts), profiles $0.0035 each, trends $0.012 a call; new accounts usually get $0.20 of trial credit | A key; no X account | Read-only | Monitoring, research and AI agents that read public X data |

## Price per 1,000, by job

What 1,000 items of each kind cost on X's API (rates on X's pricing page, read 18 December 2026) and on okdata, where the per-1,000 figure is the call price divided by what one call returned in our run on 18 December 2026:

| Job | X API (official) | okdata per call | Items per call (our run) | okdata per 1,000 |
|---|---|---|---|---|
| Posts from a search | $5.00 (billed per post read) | $0.006 | 20 | $0.30 |
| Posts from one account's timeline | $5.00 (billed per post read; $1.00 for your own account's posts under Owned Reads) | $0.0025 | 16 (first page for @OpenAI) | about $0.16 |
| Replies to one post | $5.00 (replies are post reads) | $0.0035 | 36 (a post with 1,378 replies) | about $0.07 |
| Profiles | $10.00 (billed per user read) | $0.0035 a profile, up to 100 in one call | 1 a profile | $3.50 |

Search fills its page of 20; a timeline page can come back short, as the first @OpenAI page did with 16 of 20, so budget timelines by the posts you actually receive. The same runs on [TikTok](https://okdata.online/answers/tiktok-api-cost-per-1000/), [YouTube](https://okdata.online/answers/youtube-api-cost-per-1000/) and [Instagram](https://okdata.online/answers/instagram-api-cost-per-1000/) have their own pages, and [the cross-platform table](https://okdata.online/answers/social-media-posts-cost-per-1000/) puts X next to the rest.

The other kinds of service each bill in their own way, so the cost of 1,000 posts has to be worked out from their pricing:

| Kind of service | How it bills | Cost of 1,000 posts | What to check |
|---|---|---|---|
| Pay-per-call data APIs | A price per request; one request returns one page | Price per call ÷ posts per page × 1,000 | How many posts a page really returns, and whether search, timelines, replies and profiles are priced alike |
| Monthly data plans (unit price assumes the whole allowance is used) | A monthly fee for a set number of calls, credits or posts | Monthly fee ÷ the posts the allowance covers × 1,000 | Usage below the allowance raises the real price per post; check what one credit buys on each endpoint |
| Pay-per-result scraping platforms | A rate per 1,000 results, sometimes plus compute time | The listed rate, plus compute or proxy charges where they apply | Minimum charges per run, and whether empty or repeated results count |

## X's own API

You sign in to the X developer console with an X account, accept the Developer Agreement and Policy, create an app and buy credits; each request draws them down. There are no contracts, subscriptions or minimum spend, and you can set a spending limit per billing cycle and an auto-recharge. New paying accounts can get up to $70 of one-time credit: $20 once the first card is saved and the first credits are bought, plus a match of the first auto-recharge up to $50. Those free credits expire three months after they are granted.

Reads are charged per resource returned: $5 per 1,000 posts, $10 per 1,000 users, $10 per 1,000 followers or following, $1 per 1,000 likes. Your own data, such as your posts, mentions, bookmarks and followers, costs $1 per 1,000 as Owned Reads. Writes are charged per request: creating a post costs 1.5 cents, or 20 cents when it carries a link. Post reads stop at 3 million per monthly billing cycle; beyond that X points you to Enterprise.

Search comes in two kinds. Recent search covers the last 7 days, returns up to 100 posts a request and allows 450 requests per 15 minutes per app. Full-archive search goes back to March 2006, returns up to 500 posts a request at one request a second, and is open to pay-per-use and Enterprise customers. Every post either returns counts as a post read.

The Developer Agreement and Policy limits what you hand on. To third parties, including through datasets or an API, you may pass only post, DM and user IDs, and no more than 1,500,000 post IDs to any one entity in 30 days without X's written permission. The one exception is up to 50,000 posts or users a day to each person using your service, by non-automated means such as a spreadsheet download.

## Scraping X yourself

X's terms of service, in the version effective 9 October 2026, put it plainly: "crawling or scraping the Services in any form, for any purpose without our prior written consent is expressly prohibited." The same terms set liquidated damages for anyone who breaks them and requests, views or accesses more than 1,000,000 posts in any 24 hours: $15,000 per 1,000,000 posts, or €15,000 in the version for European users.

In practice, scrapers run on pools of logged-in accounts and proxies, the accounts get locked, and the code breaks when X changes its pages. Older open-source scrapers that relied on logged-out access stopped working when X closed it; see [snscrape fails with blocked (404)](https://okdata.online/answers/snscrape-twitter-blocked-404/). Scraping still fits a one-off check you would otherwise do by hand. The wider trade-offs are in [scraping vs a data API](https://okdata.online/compare/scraping-vs-data-api/).

## Third-party pay-per-call APIs

These services turn public X data into HTTP endpoints behind one key, with no X developer app. They differ on points worth checking one by one:

- **Unit**: per post, per page or per call, and how many posts a page holds. Per-page pricing only pays off when pages come back full.
- **Search depth**: whether `since:` and `until:` reach years back, or search returns only the latest posts.
- **Coverage**: replies, quote posts, profiles in batches, trends by country, single posts with view counts.
- **Bursts**: what happens to back-to-back requests. In our run, some quick repeat search calls were answered with a short "busy, retry" and went through a few seconds later.
- **Terms**: what you may store and publish, and where.

## How to choose

- **Posting, replying, DMs or your own account's data**: X's API. Owned Reads at $1 per 1,000 are hard to beat.
- **Full-archive research with post counts over time, or a product that must run under X's own agreement**: X's API.
- **Public posts, profiles and replies at volume, in code or an AI agent**: a pay-per-call API. Compare the cost per 1,000 posts and how far back search goes.
- **Trends only**: X's API is cheaper per request, and the [free trends board](https://okdata.online/tools/hot-search/x/) may be enough.
- **A one-off look**: search X by hand.

## What okdata does not do

- It is read-only: no posting, replies, likes or DMs.
- No protected accounts, DMs or your own account's analytics.
- No streams or webhooks; poll search with `sort=latest` instead, as in [monitoring brand mentions on X](https://okdata.online/answers/monitor-brand-mentions-x/).
- No post counts over time, and the US trends list in our run came back with names and ranks but no post volumes.

## Try it

```bash
curl -G "https://api.okdata.online/v1/x/search/posts" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query="claude code" lang:en' \
  -d sort=latest

curl -G "https://api.okdata.online/v1/x/list/trends" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  -d country=US
```

A monthly budget for posts, profiles and trends is worked through in [what the X API costs in 2026](https://okdata.online/answers/x-api-pricing-2026/).

## Questions

### Is there a pay-per-call alternative to the official X API?

X's own API is now pay-per-use itself: $5 per 1,000 posts read and $10 per 1,000 users, with no subscription. Third-party APIs charge per post, per page or per call instead. On okdata, search costs $0.006 a page of about 20 posts, about $0.30 per 1,000. For posting, DMs and your own data, X's API is still the route.

### Can I search X posts older than 7 days?

On X's API, recent search covers 7 days; full-archive search, back to March 2006, is open to pay-per-use accounts at the same $5 per 1,000 posts. On okdata, `since:` and `until:` in the query reach older posts: in our run, a query for 1 June 2025 returned 20 posts from those days.

### How many posts can I read from the X API each month?

Pay-per-use accounts are capped at 3 million post reads per monthly billing cycle. Above that, X offers Enterprise plans.

### Is scraping X allowed?

Not without X's written consent. Its terms prohibit crawling or scraping in any form, for any purpose, without prior written consent, and set liquidated damages of $15,000 per million posts above a million in 24 hours. Whether a given project is lawful where you are is a question for a lawyer; [is collecting public social data legal](https://okdata.online/answers/is-scraping-public-social-media-data-legal/) has the background.

## Endpoints mentioned

- [X post search](https://okdata.online/apis/x/posts/search/) `x.search.posts`: $0.006 per call · about 20 posts per page
- [X account profile](https://okdata.online/apis/x/users/get/) `x.get.user`: $0.0035 per account · at most $0.35 per call
- [X account posts](https://okdata.online/apis/x/users/posts/list/) `x.list.user_posts`: $0.0025 per call · about 20 posts per page
- [X post detail](https://okdata.online/apis/x/posts/get/) `x.get.post`: $0.0025 per call
- [X post replies](https://okdata.online/apis/x/posts/replies/list/) `x.list.post_replies`: $0.0035 per call · about 35 posts per page
- [X trending topics](https://okdata.online/apis/x/trends/list/) `x.list.trends`: $0.012 per call · about 30 board entries per page

## More about X (Twitter)

- [X (Twitter) API](https://okdata.online/apis/x/)
- [How to search X (Twitter) posts by keyword and export them](https://okdata.online/guides/x-search-posts-by-keyword/)
- [How to record X (Twitter) trends for several countries every day](https://okdata.online/guides/x-trends-by-country/)
- [twscrape says No active accounts and my X accounts keep getting locked. What now?](https://okdata.online/answers/twscrape-no-active-accounts/)
- [Is there an X (Twitter) MCP server for Claude that reads live posts and replies?](https://okdata.online/answers/x-twitter-mcp-server-claude/)
- [How much does the X (Twitter) API cost in 2026?](https://okdata.online/answers/x-api-pricing-2026/)
- [snscrape fails on Twitter with blocked (404). Is there a working replacement?](https://okdata.online/answers/snscrape-twitter-blocked-404/)
- [Which pay-per-call APIs give public TikTok and X (Twitter) data?](https://okdata.online/answers/tiktok-x-pay-per-call-api/)
- [How do I give my AI agent live X (Twitter) search without the official X API?](https://okdata.online/answers/ai-agent-live-x-search/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Trending topics API](https://okdata.online/roles/trends-list/)
- [Profile API](https://okdata.online/roles/accounts-get/)
- [Account posts API](https://okdata.online/roles/accounts-posts-list/)

## Sources

- [X API: pay-per-usage pricing and credits](https://docs.x.com/x-api/getting-started/pricing) (read 2026-12-18)
- [X API: free credit incentives for pay-per-use accounts](https://docs.x.com/x-api/getting-started/free-credits) (read 2026-12-17)
- [X API: Search Posts introduction](https://docs.x.com/x-api/posts/search/introduction) (read 2026-12-17)
- [X API: rate limits](https://docs.x.com/x-api/fundamentals/rate-limits) (read 2026-12-17)
- [X API: getting access](https://docs.x.com/x-api/getting-started/getting-access) (read 2026-12-17)
- [X Developer Agreement and Policy](https://docs.x.com/developer-terms/agreement-and-policy) (read 2026-12-17)
- [X Terms of Service (effective 9 October 2026)](https://x.com/en/tos) (read 2026-12-17)

## Other comparisons

- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [TikTok data APIs: the Research API, scraping or a pay-per-call API (2026)](https://okdata.online/compare/tiktok-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [How to collect Douyin comments: API, crawler or no-code (2026)](https://okdata.online/compare/douyin-comment-scraping/)
- [Douyin data APIs: official vs third-party vs open-source (2026)](https://okdata.online/compare/douyin-data-apis/)
- [WeChat article APIs: official vs third-party vs open-source (2026)](https://okdata.online/compare/wechat-article-data-apis/)
- [Ways to get WeChat Official Account data: the official API, RSS bridges and data APIs](https://okdata.online/compare/wechat-official-account-data-apis/)
- [Xiaohongshu data APIs: official, third-party or open-source (2026)](https://okdata.online/compare/xiaohongshu-data-apis/)
