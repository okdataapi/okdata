Canonical page: https://okdata.online/compare/tiktok-data-apis/

# TikTok data APIs: the Research API, scraping or a pay-per-call API (2026)

> Ways to get public TikTok data in 2026: TikTok's Research, Display and Commercial Content APIs, scraping and pay-per-call APIs, compared on who may use them, freshness, cost and terms.

okdata reads public TikTok videos, comments, profiles and hashtags with one API key and no application: video search costs $0.0025 a page of about 30 videos, about $0.085 per 1,000, and comments $0.0025 a page of about 50. TikTok lists no fee for its own Research API, but only approved non-commercial researchers get it, with 1,000 requests and up to 100,000 records a day; the Display API reads only accounts that log in to your app, and the Commercial Content API covers ads shown in the EU. Scraping TikTok yourself breaks its terms of service, which forbid extracting data with any automated system without TikTok's written approval.

Updated 2026-12-24 · Other options checked on 2026-12-24

TikTok has three official APIs that touch public data, and a brand, agency or seller can use none of them to read other accounts' videos and comments. The Research API is for approved non-commercial researchers, the Display API reads only people who log in to your app, and the Commercial Content API covers ads. That leaves scraping, which TikTok's terms forbid, and third-party APIs billed per call. First what okdata returns and what it costs, then one small job run on 24 December 2026, then the options side by side.

## What okdata returns and what it costs

okdata is a read-only data API billed per call: 146 platforms behind one key, with no TikTok account, developer app or application needed. For TikTok:

- [Video search](https://okdata.online/apis/tiktok/videos/search/) by keyword, by relevance, latest or most liked, optionally limited to the last day, week, month, three months or half year. $0.0025 a page of about 30 videos, about $0.085 per 1,000.
- [Comments](https://okdata.online/apis/tiktok/videos/comments/list/) on any public video, with likes and reply counts: $0.0025 a page of about 50, about $0.05 per 1,000.
- [Profiles](https://okdata.online/apis/tiktok/users/get/) by handle, with followers, likes, video count and bio: $0.0025 each. [An account's videos](https://okdata.online/apis/tiktok/users/videos/list/), 10 a page, newest or most popular first: $0.0025 a page.
- [Hashtag detail](https://okdata.online/apis/tiktok/hashtags/get/), with total views and video count, $0.0025; [a hashtag's videos](https://okdata.online/apis/tiktok/hashtags/videos/list/), about 20 a page, $0.0035.
- [One video](https://okdata.online/apis/tiktok/videos/get/) by ID or link, $0.0025, and its [transcript](https://okdata.online/apis/tiktok/videos/transcript/get/) from the video's captions, $0.0025.
- Ads: [the Ads Library](https://okdata.online/apis/tiktok/ads/search/) of ads shown in Europe, and [Creative Center top ads](https://okdata.online/apis/tiktok/creative_center/ads/search/) by country.

New accounts usually get $0.20 of trial credit, and the same key works in Claude, Cursor and other agents through the [MCP server](https://okdata.online/mcp/). For a quick look without a key, the [TikTok search tool](https://okdata.online/tools/tiktok-search/) and the [TikTok search trends board](https://okdata.online/tools/hot-search/tiktok/searches/) are free.

## One job, run on 24 December 2026

Between 03:44 and 03:49 UTC (the latest-sorted page at 04:38) we ran the kind of job a kitchen-appliance brand might run on its category, with a test key, and noted which official route could have done each step.

| Step | What came back | okdata | Through TikTok's own APIs |
|---|---|---|---|
| Search `air fryer`, 3 pages | 90 results: 87 distinct videos from 79 accounts, 66 of them in English. 85 were posted in 2026 and 18 in the previous seven days; 97 million views between them | $0.0075 | Research API only, for approved non-commercial researchers |
| The same search sorted by latest, 1 page | 30 videos, newest first, all from the previous 11 days: the newest was 6 hours old and 10 were under 48 hours old | $0.0025 | Research API, where new videos take up to 48 hours to become searchable |
| The same search limited to the past week | 14 videos and no next page | $0.0025 | Research API only |
| Profiles of the 10 most-viewed creators | Followers from 3,909 to 768,629. The account with 3,909 posted the most-viewed video of all, at 14.3 million views | $0.025 | Research API, or the Display API for accounts that log in to your app |
| Comments on the most-commented video, 2 pages: a video about PFAS in air fryers with 8,457 comments | 99 comments, 92 distinct. 19 mention a material or a liner, 12 of them glass | $0.005 | Research API only |
| A recipe account with 118,906 followers, 2 pages of its videos | 20 videos: 3 from 2025 at the top, where pinned videos go, then 17 posted on 2 and 3 December 2026, with 7,145 to 4.6 million views | $0.005 | Display API, only if that account logs in to your app; Research API |
| `#airfryer`: the hashtag, then its first page of videos | 36.9 billion views and 1,464,147 videos; 20 videos posted between January 2022 and December 2026 | $0.006 | Research API only |
| All of it | 21 calls | $0.0535 | Not open to a brand: asked whether a creator, advertiser or commercial user is eligible, TikTok's FAQ answers "No." |

Three things in this run are worth planning for. Search found reach that follower counts miss: the most-viewed air fryer video came from an account with 3,909 followers, so a list of big creators would have skipped it. Freshness differs: 10 of the newest 30 videos were under 48 hours old, the window in which TikTok says new videos may not yet be searchable in the Research API. And pages overlap: 3 of the 90 search results and 7 of the 99 comments were repeats, so deduplicate by ID before counting anything.

## The comparison

The official rows come from TikTok's own product, FAQ, rate-limit and terms pages, read on 2026-12-24 as Wayback Machine copies made between 25 November and 23 December 2026, because TikTok's developer site did not load from our network that day. The other rows describe what each kind of option has in common; for any one service, its own docs and pricing page are what count.

| Option | Data | Cost | Account and setup | Risk and upkeep | Suits |
|---|---|---|---|---|---|
| Research API (official) | Public videos, comments and accounts, and EU-based TikTok Shops; video queries run on archived data | No fee listed. 1,000 requests a day, up to 100,000 records, 100 per request | An approved application from an academic or not-for-profit body in an eligible region, with a research proposal, funding disclosure and ethical review; TikTok replies within about 4 weeks | Access tokens expire every two hours; quota is shared across the organisation and TikTok says it can't grant exceptions | Non-commercial research in the U.S., Europe, Canada or Brazil |
| Display API (official) | The profile and videos of users who log in to your app and grant `user.info.basic` and `video.list` | No fee listed; 600 requests a minute per endpoint by default | A TikTok developer app and each user's login | Reads nobody who has not authorised you; no search, no comments | Showing creators their own videos inside your product |
| Commercial Content API (official) | Ads, advertisers and targeting, kept for a year after an ad last ran; EU ads only for now | No fee listed | An application; TikTok replies within 2 working days | Ads only, no organic videos | Ad research on the EU |
| Scraping TikTok yourself | What the web app shows | Free in code; you supply accounts, proxies and time | None, or logged-in accounts | Against TikTok's terms; blocks and breakage when the app changes | One-off checks and learning |
| Third-party pay-per-call APIs | Public videos, search, comments, profiles, hashtags; coverage varies | Per call, per page or per item; page sizes differ | An API key | No scraper to maintain; depends on the service and its terms | Brands, agencies, sellers and AI agents that need other accounts' data |
| okdata | Video search with time filters, comments, profiles, account and hashtag videos, single videos, transcripts, Ads Library and Creative Center ads | Search $0.0025 a page (about $0.085 per 1,000 videos), comments about $0.05 per 1,000, profiles $0.0025 each; $0.20 trial credit | A key; no TikTok account or application | Read-only; no private accounts or messages | Public TikTok data in code or an AI agent |

## Price per 1,000, by job

TikTok does not sell this data, so the official column says who may get it; the okdata per-1,000 figure is the call price divided by what one call returned in our run on 24 December 2026:

| Job | TikTok's own APIs | okdata per call | Items per call (our run) | okdata per 1,000 |
|---|---|---|---|---|
| Videos from a keyword search | Research API only; no fee listed, for approved researchers | $0.0025 | 30 | $0.085 |
| Comments on a video | Research API only | $0.0025 | 49 and 50 | $0.05 |
| An account's videos | Display API for accounts that authorise you; Research API | $0.0025 | 10 | $0.25 |
| Videos under a hashtag | Research API only | $0.0035 | 20 | $0.175 |
| Profiles | Research API; Display API for users who log in | $0.0025 a profile | 1 | $2.50 |

[What 1,000 TikTok videos or comments cost](https://okdata.online/answers/tiktok-api-cost-per-1000/) works the same sums for more endpoints. Other kinds of service bill in their own way, so the cost of 1,000 items has to be worked out from their pricing:

| Kind of service | How it bills | Cost of 1,000 videos | What to check |
|---|---|---|---|
| Pay-per-call data APIs | A price per request; one request returns one page | Price per call ÷ videos per page × 1,000 | How full pages really are, with filters on and off, and how many results repeat across pages |
| Monthly data plans (unit price assumes the whole allowance is used) | A monthly fee for a set number of calls, credits or results | Monthly fee ÷ the videos the allowance covers × 1,000 | Usage below the allowance raises the real price per video; check what one credit buys on each endpoint |
| Pay-per-result scraping platforms | A rate per 1,000 results, sometimes plus compute time | The listed rate, plus compute or proxy charges where they apply | Minimum charges per run, and whether empty or repeated results count |

## TikTok's Research API

The Research API is TikTok's door to public data for independent research. Applicants must be at an academic institution in the U.S., the EEA, the UK, Canada or Switzerland, at a not-for-profit or independent research body in the EU, or at an academic or not-for-profit organisation in Brazil studying online youth safety. TikTok says it is beta testing access with select researchers in the U.S., the UK, Switzerland, Norway, Iceland and Liechtenstein. On top of that, an applicant must be independent of commercial interests, disclose the funding, submit a research proposal, commit to data security and show an ethical review. A TikTok developer account alone is not enough, and TikTok typically answers within 4 weeks.

Once approved, the [FAQ](https://developers.tiktok.com/doc/research-api-faq/) sets the quota at 1,000 requests a day, up to 100,000 records across the APIs, with video and comment requests returning up to 100 records each; it resets at midnight UTC. A principal researcher can add up to 9 collaborators, and the limits are shared across the organisation. Video queries search an archived copy of the data: "New videos take up to 48 hours to be added to the search engine, and statistics such as view count and follower count can take up to 10 days to update." Access tokens expire every two hours. [Who can get Research API access](https://okdata.online/answers/tiktok-research-api-access/) goes through the rules in more detail.

## The Display API and the Commercial Content API

The [Display API](https://developers.tiktok.com/doc/display-api-overview/) has three endpoints, `/v2/user/info/`, `/v2/video/list/` and `/v2/video/query/`, for showing a creator's profile and videos inside your own product. It reads only users who log in and grant the `user.info.basic` and `video.list` scopes, and each endpoint allows 600 requests per one-minute sliding window by default. It has no search and no comments; [this page](https://okdata.online/answers/tiktok-display-api-other-accounts/) covers the limit.

The [Commercial Content API](https://developers.tiktok.com/products/commercial-content-api) opens TikTok's library of ads: ads, ad and advertiser metadata and targeting, kept for one year after an ad was last shown. Researchers and professionals can apply from any country, and TikTok says it replies within 2 working days, but for now the data covers ads shown in EU countries only. It holds no organic videos or comments.

## Scraping TikTok yourself

TikTok's U.S. terms of service, in the version updated 15 July 2026, list among the things users may not do: "scrape, crawl, export or otherwise extract any data or content in any form, for any purpose, from the Platform using any automated system or software, including automated “bots,” except as approved in writing by TikTok USDS Joint Venture".

In practice a scraper has to follow the web app's internal requests, which change without notice, and it runs into rate limits, blocks and logins as it grows. That still fits a one-off check you would otherwise do by hand. The wider trade-offs are in [scraping vs a data API](https://okdata.online/compare/scraping-vs-data-api/), and [is collecting public social data legal](https://okdata.online/answers/is-scraping-public-social-media-data-legal/) has the legal background.

## Third-party pay-per-call APIs

These services turn public TikTok data into HTTP endpoints behind one key, with no TikTok application. They differ on points worth checking one by one:

- **Page fill**: in our run search filled pages of 30, comments 49 and 50, account videos 10 and hashtag videos 20, but the past-week search stopped at 14. A price per page is only as cheap as the pages are full.
- **Repeats**: 3 of 90 search results and 7 of 99 comments repeated across pages. Deduplicate by ID before counting anything.
- **Freshness**: how soon a new video shows up in search, and whether counts are live.
- **Coverage**: comments and replies, account videos, hashtags, transcripts, TikTok Shop products and reviews, ads.
- **Terms**: what you may store and publish, and where.

## How to choose

- **You are an eligible academic or not-for-profit researcher**: apply for the Research API. TikTok lists no fee, and a month of quota reaches 3 million records.
- **You show creators who log in to your product their own videos**: the Display API.
- **You study ads shown in the EU**: the Commercial Content API, or the [Ads Library search](https://okdata.online/apis/tiktok/ads/search/) here.
- **You are a brand, agency or seller, or a data team inside a company, and need other accounts' videos, comments and profiles**: a pay-per-call API. Compare the cost per 1,000 items at real page fill, and how fresh search is.
- **A one-off look**: search TikTok by hand, or use the free [TikTok search tool](https://okdata.online/tools/tiktok-search/).

## What okdata does not do

- It is read-only: no posting, comments, likes or messages.
- No private accounts, messages or your own account's analytics.
- Video search has no region filter and no exact date range: `published_within` covers the last day, week, month, three months or half year, and anything finer means filtering on `published_at`.
- No streams or webhooks; poll search sorted by latest and keep the IDs you have seen.

## Try it

```bash
curl -G "https://api.okdata.online/v1/tiktok/search/videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=air fryer" \
  -d sort=latest

curl -G "https://api.okdata.online/v1/tiktok/list/video_comments" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  -d id=7707744122332810528
```

For comments in a spreadsheet, see [exporting TikTok comments to CSV](https://okdata.online/answers/export-tiktok-comments-csv/); for finding creators by topic, [TikTok creators by niche](https://okdata.online/answers/find-tiktok-creators-by-niche/).

## Questions

### Is there an official TikTok API a company can use to read other accounts' videos?

Not for organic videos. TikTok's Research Tools FAQ answers "No" to creators, advertisers and commercial users; the Display API reads only accounts that log in to your app; and the Commercial Content API covers ads. A third-party API fills that gap: on okdata, search costs $0.0025 a page of about 30 videos.

### Is the TikTok Research API free?

TikTok's product page and FAQ set out eligibility and quotas and list no fee. Approved projects get 1,000 requests a day, up to 100,000 records, reset at midnight UTC, and TikTok says it can't grant exceptions to the limit.

### How fresh is TikTok Research API data?

TikTok's FAQ says new videos take up to 48 hours to be added to the search engine, and view and follower counts can take up to 10 days to update, because video queries run on archived data. In our run, a latest-sorted search on okdata returned 30 videos newest first: the first was posted 6 hours earlier, and 10 within the previous 48 hours.

### Is scraping TikTok allowed?

Not without TikTok's written approval. Its U.S. terms forbid extracting "any data or content in any form, for any purpose" with automated systems or bots. Whether a given project is lawful where you are is a question for a lawyer.

## Endpoints mentioned

- [TikTok video search](https://okdata.online/apis/tiktok/videos/search/) `tiktok.search.videos`: $0.0025 per call · about 30 videos per page
- [TikTok account profile](https://okdata.online/apis/tiktok/users/get/) `tiktok.get.user`: $0.0025 per call
- [TikTok video comments](https://okdata.online/apis/tiktok/videos/comments/list/) `tiktok.list.video_comments`: $0.0025 per call · about 50 comments per page
- [TikTok account videos](https://okdata.online/apis/tiktok/users/videos/list/) `tiktok.list.user_videos`: $0.0025 per call · about 10 videos per page
- [TikTok hashtag detail](https://okdata.online/apis/tiktok/hashtags/get/) `tiktok.get.hashtag`: $0.0025 per call
- [TikTok hashtag videos](https://okdata.online/apis/tiktok/hashtags/videos/list/) `tiktok.list.hashtag_videos`: $0.0035 per call · about 20 videos per page
- [TikTok video detail](https://okdata.online/apis/tiktok/videos/get/) `tiktok.get.video`: $0.0025 per call
- [TikTok video transcript](https://okdata.online/apis/tiktok/videos/transcript/get/) `tiktok.get.video_transcript`: $0.0025 per call

## More about TikTok

- [TikTok API](https://okdata.online/apis/tiktok/)
- [TikTok comments in Python for sentiment analysis (2026)](https://okdata.online/guides/tiktok-comments-python/)
- [How to get TikTok Creative Center top ads by API](https://okdata.online/guides/tiktok-creative-center-top-ads/)
- [How to collect TikTok Shop product reviews by keyword](https://okdata.online/guides/tiktok-shop-product-reviews/)
- [TikTokApi keeps throwing EmptyResponseException. Is there a more reliable way to get TikTok data?](https://okdata.online/answers/tiktokapi-emptyresponseexception/)
- [How much does it cost to get 1,000 TikTok videos or comments through an API?](https://okdata.online/answers/tiktok-api-cost-per-1000/)
- [Who can get TikTok Research API access, and what are its daily limits?](https://okdata.online/answers/tiktok-research-api-access/)
- [TikTok's Research API is only for academics. What can a company use instead?](https://okdata.online/answers/tiktok-research-api-alternative/)
- [Which pay-per-call APIs give public TikTok and X (Twitter) data?](https://okdata.online/answers/tiktok-x-pay-per-call-api/)
- [Can the TikTok Display API read other people's videos or comments?](https://okdata.online/answers/tiktok-display-api-other-accounts/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Comments API](https://okdata.online/roles/posts-comments-list/)
- [Hashtag posts API](https://okdata.online/roles/topics-posts-list/)

## Sources

- [TikTok for Developers: Research API, who can apply (Wayback Machine copy of 14 December 2026)](https://web.archive.org/web/20261214171607/https://developers.tiktok.com/products/research-api/) (read 2026-12-24)
- [TikTok for Developers: Research Tools FAQ, updated 1 September 2026 (Wayback Machine copy of 12 December 2026)](https://web.archive.org/web/20261212112952/https://developers.tiktok.com/docs/en/research-api-faq) (read 2026-12-24)
- [TikTok for Developers: Display API overview, updated 26 November 2026 (Wayback Machine copy of 17 December 2026)](https://web.archive.org/web/20261217191325/https://developers.tiktok.com/docs/en/display-api-overview) (read 2026-12-24)
- [TikTok for Developers: rate limits, updated 30 November 2026 (Wayback Machine copy of 6 December 2026)](https://web.archive.org/web/20261206081826/https://developers.tiktok.com/docs/en/tiktok-api-v2-rate-limit) (read 2026-12-24)
- [TikTok for Developers: Commercial Content API (Wayback Machine copy of 25 November 2026)](https://web.archive.org/web/20261125090427/https://developers.tiktok.com/products/commercial-content-api) (read 2026-12-24)
- [TikTok U.S. Terms of Service, updated 15 July 2026 (Wayback Machine copy of 23 December 2026)](https://web.archive.org/web/20261223205315/https://www.tiktok.com/legal/page/us/terms-of-service/en) (read 2026-12-24)

## Other comparisons

- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [X (Twitter) data APIs: official pay-per-use, scraping or a third-party API (2026)](https://okdata.online/compare/x-twitter-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [How to collect Douyin comments: API, crawler or no-code (2026)](https://okdata.online/compare/douyin-comment-scraping/)
- [Douyin data APIs: official vs third-party vs open-source (2026)](https://okdata.online/compare/douyin-data-apis/)
- [WeChat article APIs: official vs third-party vs open-source (2026)](https://okdata.online/compare/wechat-article-data-apis/)
- [Ways to get WeChat Official Account data: the official API, RSS bridges and data APIs](https://okdata.online/compare/wechat-official-account-data-apis/)
- [Xiaohongshu data APIs: official, third-party or open-source (2026)](https://okdata.online/compare/xiaohongshu-data-apis/)
