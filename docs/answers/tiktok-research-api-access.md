Canonical page: https://okdata.online/answers/tiktok-research-api-access/

# Who can get TikTok Research API access, and what are its daily limits?

> Who qualifies for TikTok's Research API, its quota of 1,000 requests and 100,000 records a day, what the Display API allows, and the route for companies that cannot apply.

**Short answer: **Only approved non-commercial researchers can get TikTok Research API access; a company, agency or seller that does not qualify can read public TikTok videos and comments through okdata instead, at $0.0025 for a search page of about 30 videos. TikTok gives approved projects 1,000 requests a day, up to 100,000 records (video and comment requests return up to 100 records each), reset at 12 AM UTC. Applicants must belong to an academic institution in the U.S., EEA, UK, Canada or Switzerland, a not-for-profit research body in the EU, or a Brazilian academic or not-for-profit studying youth safety, and TikTok's FAQ says creators, advertisers and commercial users are not eligible.

If you are a researcher at an eligible university or not-for-profit, the Research API is TikTok's official door to public data, and the quota is generous. If you work for a brand, an agency, a TikTok Shop seller or a data team inside a company, TikTok's own FAQ settles it in one word. Asked "I am a creator, advertiser, or commercial user. Am I eligible?", it answers "No."

## Who qualifies

TikTok's product page lists these routes, as read on 18 December 2026:

- **Academic institutions** in the U.S., EEA, UK, Canada or Switzerland.
- **Not-for-profit or independent research bodies in the EU.** TikTok says it is beta testing this with select researchers in the U.S., UK, Switzerland, Norway, Iceland and Liechtenstein.
- **Academic institutions or not-for-profits in Brazil** that study online youth safety.

On top of the region and the organisation, an applicant has to be independent of commercial interests and research on a not-for-profit basis, disclose the funding, submit a defined research proposal, commit to data security and show an ethical review. Ph.D. candidates add an endorsement letter from a professor or advisor. Approved non-academic not-for-profits work inside TikTok's Virtual Compute Environment, under strict security controls. A TikTok developer account on its own is not enough, and TikTok typically replies within 4 weeks.

## TikTok Research API limits and costs, from the official docs (read 18 Dec 2026)

| Item | Limit | Notes |
|---|---|---|
| Requests | 1,000 a day | Shared across the approved organisation; resets at 12 AM UTC |
| Records | Up to 100,000 a day | Video and comment requests return up to 100 records each |
| Follower and following lists | Up to 2 million records a day | Up to 20,000 calls of up to 100 records |
| Virtual Compute Environment, test stage | Up to 5,000 records a day | For approved VCE users |
| Freshness | New videos take up to 48 hours to become searchable | View and follower counts can take up to 10 days to update, because video queries run on archived data |
| Access tokens | Expire every 2 hours | |
| Team | Principal researcher plus up to 9 collaborators | Collaborators from another organisation need their own application |
| Quota increase | By email request | TikTok says it can't grant exceptions |
| Price | None listed | The [FAQ](https://developers.tiktok.com/doc/research-api-faq/) and [product page](https://developers.tiktok.com/products/research-api/) set out eligibility and quotas, not a fee |

The data covers public videos (counts, voice-to-text, subtitles, creation time, length), comments (text, likes, replies, time) and accounts (bios, follower counts, follower and following lists, liked, pinned and reposted videos).

## The other official route: the Display API

The [Display API](https://developers.tiktok.com/doc/display-api-overview/) is open to ordinary apps, but it reads only users who log in to your app and grant the `user.info.basic` and `video.list` scopes: their profile and their own recent videos, through `/v2/user/info/`, `/v2/video/list/` and `/v2/video/query/`. Each of those allows 600 requests per one-minute sliding window by default. It cannot search, and it cannot read an account that has not authorized you; [this page](/answers/tiktok-display-api-other-accounts/) covers that limit.

## When the official API is enough

- You qualify and your question is public-interest research: apply. At 100,000 records a day, a month of quota is up to 3 million video or comment records.
- You only need creators who sign in to your product, such as a portfolio or campaign tool: the Display API covers them.
- You are a company, an agency or a seller, or your team sits outside the listed regions: neither route gives you other accounts' videos or comments.

## What the same jobs cost on okdata

okdata needs no application, only an API key, and is billed per call. New accounts usually get $0.20 of trial credit.

| Job | Calls | Cost on okdata |
|---|---|---|
| 1,000 videos from a keyword search | 34 | $0.085 |
| 1,000 comments on one video | 20 | $0.05 |
| An account's latest 100 videos | 10 | $0.025 |
| 100 creator profiles | 100 | $0.25 |

In a test on 18 December 2026, one [video search](/apis/tiktok/videos/search/) call for "standing desk" returned 30 videos and one [comments](/apis/tiktok/videos/comments/list/) call on a NASA video with 12,340 comments returned 50. [Account videos](/apis/tiktok/users/videos/list/) come 10 to a call. The full breakdown, with how other kinds of service bill, is on [what 1,000 TikTok videos or comments cost](/answers/tiktok-api-cost-per-1000/).

## Try it

```bash
curl -G "https://api.okdata.online/v1/tiktok/search/videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=standing desk"
```

## Related

- [TikTok's Research API is only for academics. What can a company use instead?](/answers/tiktok-research-api-alternative/)
- [Can the TikTok Display API read other people's videos or comments?](/answers/tiktok-display-api-other-accounts/)
- [How much 1,000 TikTok videos or comments cost](/answers/tiktok-api-cost-per-1000/)
- [Official APIs vs data APIs](/compare/official-apis-vs-data-apis/)

## Endpoints used

- [TikTok video search](https://okdata.online/apis/tiktok/videos/search/) `tiktok.videos.search`: $0.0025 per call · about 30 videos per page
- [TikTok video comments](https://okdata.online/apis/tiktok/videos/comments/list/) `tiktok.videos.comments.list`: $0.0025 per call · about 50 comments per page
- [TikTok account videos](https://okdata.online/apis/tiktok/users/videos/list/) `tiktok.users.videos.list`: $0.0025 per call · about 10 videos per page
- [TikTok account profile](https://okdata.online/apis/tiktok/users/get/) `tiktok.users.get`: $0.0025 per call

## More about TikTok

- [TikTok API](https://okdata.online/apis/tiktok/)
- [TikTok comments in Python for sentiment analysis (2026)](https://okdata.online/guides/tiktok-comments-python/)
- [How to get TikTok Creative Center top ads by API](https://okdata.online/guides/tiktok-creative-center-top-ads/)
- [How to collect TikTok Shop product reviews by keyword](https://okdata.online/guides/tiktok-shop-product-reviews/)
- [TikTokApi keeps throwing EmptyResponseException. Is there a more reliable way to get TikTok data?](https://okdata.online/answers/tiktokapi-emptyresponseexception/)
- [How much does it cost to get 1,000 TikTok videos or comments through an API?](https://okdata.online/answers/tiktok-api-cost-per-1000/)
- [TikTok's Research API is only for academics. What can a company use instead?](https://okdata.online/answers/tiktok-research-api-alternative/)
- [How do I add TikTok and YouTube data as tools in a Node.js agent?](https://okdata.online/answers/node-agent-tiktok-youtube-tools/)
- [Is there an MCP server that lets Cursor search TikTok, Instagram and Reddit?](https://okdata.online/answers/cursor-mcp-tiktok-instagram-reddit/)
- [TikTok data APIs: the Research API, scraping or a pay-per-call API (2026)](https://okdata.online/compare/tiktok-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Comments API](https://okdata.online/roles/posts-comments-list/)
- [Profile API](https://okdata.online/roles/accounts-get/)

## Sources

- [TikTok for Developers: Research API (eligibility and how to apply)](https://developers.tiktok.com/products/research-api/) (read 2026-12-18)
- [TikTok for Developers: Research Tools FAQ (quotas, eligibility)](https://developers.tiktok.com/doc/research-api-faq/) (read 2026-12-18)
- [TikTok for Developers: About Research Tools (updated 26 November 2026)](https://developers.tiktok.com/doc/about-research-api/) (read 2026-12-18)
- [TikTok for Developers: Display API overview (updated 26 November 2026)](https://developers.tiktok.com/doc/display-api-overview/) (read 2026-12-18)
- [TikTok for Developers: Rate Limits (updated 30 November 2026)](https://developers.tiktok.com/doc/tiktok-api-v2-rate-limit/) (read 2026-12-18)

Where people asked this (read 2026-12-18): 

- https://developers.tiktok.com/doc/research-api-faq/
- https://developers.tiktok.com/products/research-api/

Updated 2026-12-18
