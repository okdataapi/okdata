Canonical page: https://okdata.online/answers/instagram-api-cost-per-1000/

# What does it cost to get 1,000 Instagram posts, comments or profiles through an API?

> What 1,000 Instagram posts, comments or profiles cost through an API: what Meta's official API allows, per-call prices and items per call from a real run, and how others bill.

**Short answer: **On okdata, 1,000 Instagram posts from public accounts cost $0.42 (pages of 12 posts at $0.005), 1,000 profiles cost $5.00, and 1,000 comments cost about $0.53, because our test calls on 18 December 2026 returned 8 and 11 comments a page at $0.005. Meta's Instagram API lists no price, but it reads comments only on media your app users own, reaches other professional accounts only through Business Discovery, and caps hashtag search at 30 hashtags per account a week.

A creator-marketing team shortlisting 200 Instagram creators usually wants three things from each: the profile with its follower count, the latest posts, and what people write under them. On okdata, 200 profiles plus one page of recent posts for each comes to $2.00. Adding 1,000 comments from competitors' posts costs about $0.53 more. The table shows where those numbers come from, and what Meta's own API offers for the same jobs.

## What 1,000 Instagram posts, comments and profiles cost

| Job | Official Instagram API (Meta) | okdata per call | Items per call (our run, 18 Dec 2026) | okdata per 1,000 |
|---|---|---|---|---|
| An account's posts | Your app users' own media; other professional accounts' published media through Business Discovery, at 200 calls an hour × your app's users | $0.005 | 12 | $0.42 |
| Posts under a hashtag | Hashtag search: 30 unique hashtags per account a week, recent media from the last 24 hours only, needs the Instagram Public Content Access feature | $0.005 | 10 | $0.50 |
| Comments on a post | Only media your app users own; none from other accounts' posts | $0.005 | 8 and 11 | about $0.53 |
| Profiles | Business Discovery: basic metadata and metrics of professional accounts; age-gated accounts not returned | $0.005 | 1 | $5.00 |

Per 1,000 is the price per call divided by the items a call returned, times 1,000, rounded up to whole calls. Comment pages hold up to 15, which would make 1,000 comments $0.335; our two pages held 8 and 11, so we budget about 106 calls. The official route lists no price, but it needs a Meta app and a professional account of your own, plus App Review and Business Verification once your app serves professional accounts you don't own or manage. The limits behind the official column are on [Instagram Graph API limits](/answers/instagram-graph-api-limits/).

## How other kinds of service bill

| Kind of service | How it bills | How to work out 1,000 | What to check |
|---|---|---|---|
| Pay-per-call data APIs | A price per request; each request returns one page or one profile | Price per call ÷ items a page really returns × 1,000 | How full comment and post pages really are, and whether profiles cost more than posts |
| Monthly data plans (unit price assumes the whole allowance is used) | A monthly fee for a set number of requests or credits | Monthly fee ÷ the items the full allowance returns | The per-item figure only holds if you use all of it; check how many credits one Instagram request uses |
| Pay-per-result scraping platforms | A rate per result or per 1,000 results, sometimes plus compute time | The rate per 1,000 results, plus compute where it is charged | Minimum charges per run, and whether profile lookups are priced as results |

## How we counted

On 18 December 2026 (Beijing time) we called each endpoint with a test key and counted the items returned:

- [Account posts](/apis/instagram/users/posts/list/) for @nasa: 12 posts, charged $0.005.
- [Hashtag posts](/apis/instagram/hashtags/posts/list/) for #desksetup: 10 posts, charged $0.005.
- [Post comments](/apis/instagram/posts/comments/list/) on two NASA posts with 6,686 and 5,155 comments: 8 and 11 comments, charged $0.005 each. That is 19 comments for $0.01, or about $0.53 per 1,000.
- [Profile](/apis/instagram/users/get/) for @nasa: one profile with follower, following and post counts, charged $0.005.

Prices in the table come from the live catalog; the amounts above are what the test calls were charged. Comment pages vary from post to post, so check the first page on the posts you care about before budgeting a large run.

## Try it

```bash
curl -G "https://api.okdata.online/v1/instagram/list/post_comments" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "id=DgqSvVqn29N"
```

New accounts usually get $0.20 of trial credit, enough for a few dozen of these calls.

## Related

- [What are the Instagram Graph API limits, and can it read other accounts' posts and comments?](/answers/instagram-graph-api-limits/)
- [How can I get the comments on someone else's Instagram post through an API?](/answers/instagram-comments-api-other-accounts/)
- [How do I get an Instagram account's follower count through an API?](/answers/instagram-follower-count-api/)
- [What 1,000 TikTok videos or comments cost](/answers/tiktok-api-cost-per-1000/)
- [What 1,000 comments cost across platforms](/answers/social-media-comments-cost-per-1000/)

## Endpoints used

- [Instagram account posts](https://okdata.online/apis/instagram/users/posts/list/) `instagram.users.posts.list`: $0.005 per call · about 12 posts per page
- [Instagram hashtag posts](https://okdata.online/apis/instagram/hashtags/posts/list/) `instagram.hashtags.posts.list`: $0.005 per call · about 10 posts per page
- [Instagram post comments](https://okdata.online/apis/instagram/posts/comments/list/) `instagram.posts.comments.list`: $0.005 per call · about 15 comments per page
- [Instagram account profile](https://okdata.online/apis/instagram/users/get/) `instagram.users.get`: $0.005 per call

## More about Instagram

- [Instagram API](https://okdata.online/apis/instagram/)
- [Instagram API in Python: profiles, posts and comments (2026)](https://okdata.online/guides/instagram-api-python/)
- [What are the Instagram Graph API limits, and can it read other accounts' posts and comments?](https://okdata.online/answers/instagram-graph-api-limits/)
- [Is there an Instagram MCP server for Claude or Cursor that reads profiles, reels, comments and hashtags?](https://okdata.online/answers/instagram-mcp-server-claude/)
- [How do I find Instagram creators in a niche and sort them by follower count?](https://okdata.online/answers/find-instagram-creators-by-niche/)
- [Is there an MCP server that lets Cursor search TikTok, Instagram and Reddit?](https://okdata.online/answers/cursor-mcp-tiktok-instagram-reddit/)
- [How can I get the comments on someone else's Instagram post through an API?](https://okdata.online/answers/instagram-comments-api-other-accounts/)
- [Comments API](https://okdata.online/roles/posts-comments-list/)
- [Hashtag posts API](https://okdata.online/roles/topics-posts-list/)
- [Profile API](https://okdata.online/roles/accounts-get/)
- [Account posts API](https://okdata.online/roles/accounts-posts-list/)

## Sources

- [Meta for Developers: Instagram Platform overview (access levels, rate limiting)](https://developers.facebook.com/docs/instagram-platform/overview/) (read 2026-12-18)
- [Meta for Developers: Business Discovery](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/business-discovery/) (read 2026-12-18)
- [Meta for Developers: Hashtag Search guide](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/hashtag-search/) (read 2026-12-18)
- [Meta for Developers: Comment moderation](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/comment-moderation/) (read 2026-12-18)
- [Meta for Developers: Graph API rate limiting](https://developers.facebook.com/docs/graph-api/overview/rate-limiting/) (read 2026-12-18)

Where people asked this (read 2026-12-18): 

- https://developers.facebook.com/docs/instagram-platform/overview/

Updated 2026-12-18
