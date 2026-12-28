Canonical page: https://okdata.online/answers/instagram-graph-api-limits/

# What are the Instagram Graph API limits, and can it read other accounts' posts and comments?

> Instagram Graph API rate limits, hashtag caps and access levels from Meta's docs, what it reads from accounts you don't manage, and a per-call route for the rest.

**Short answer: **The Instagram Graph API fully serves only professional accounts that log in to your app; for accounts you don't manage it offers Business Discovery (follower counts and published posts of other professional accounts) and hashtag search, but never their comments, while okdata reads public posts and comments of accounts you don't manage at $0.005 per page of about 12 posts. Meta's limits are 4,800 calls per 24 hours times the account's impressions for most endpoints, 200 calls an hour times your app's users for Business Discovery and hashtag search, and 30 unique hashtags per account in a rolling 7 days, with recent hashtag media covering only the last 24 hours.

An agency that runs Instagram for its clients and also sends them a monthly competitor report meets both halves of the Instagram Graph API. For the client accounts, which log in to the agency's app, the API covers nearly everything: posts, comments, insights, publishing. For the competitors it stops at the counts and posts that Business Discovery returns, and the comments under a competitor's launch post are not available at all.

## Instagram Graph API limits, from Meta's docs (read 18 Dec 2026)

| Item | Limit | Notes |
|---|---|---|
| Who it serves | Instagram professional accounts (business or creator) | Your app users must have a professional account |
| Standard Access | Default for every app | For apps used by people with a role on the app, such as accounts you own or manage |
| Advanced Access | Needs App Review and Business Verification | Required to serve professional accounts you don't own or manage |
| Most endpoints | Calls within 24 hours = 4,800 × number of impressions | Counted per app and app-user pair; impressions are how often the account's content was seen in the last 24 hours |
| Business Discovery and hashtag search | Calls within one hour = 200 × number of users | Platform rate limits, based on your app's daily active users |
| Hashtags | 30 unique hashtags per account in a rolling 7 days | Fetching a hashtag's recent or top media counts too; needs the Instagram Public Content Access feature and `instagram_basic` |
| Recent hashtag media | Only posts from the last 24 hours, up to 50 per page | No promoted media; not always in chronological order |
| Top hashtag media | At most 200 results per query from 16 February 2027 | Meta's announced change |
| Comments | Only on media your app users own | Read-only on media where your app user is an accepted collaborator |
| Conversations API | 2 calls per second per professional account | Messaging |
| Private replies to post and reel comments | 750 calls per hour per professional account | Messaging |
| Price | None listed | The [overview](https://developers.facebook.com/docs/instagram-platform/overview/) and [rate limiting](https://developers.facebook.com/docs/graph-api/overview/rate-limiting/) pages set limits and review steps, not a fee |

## What it can read from accounts you don't manage

- **Business Discovery.** Through your own professional account you can look up another professional account by username and get basic metadata and metrics, such as follower and media counts, and its published media. Data about age-gated accounts is not returned, and it counts against the hourly platform limit.
- **Hashtag search.** Public posts tagged with a hashtag, inside the 30-hashtags-a-week cap and, for recent media, the 24-hour window.
- **Not available:** the comments under another account's posts. The comment endpoints work on media owned by your app users, so a competitor's comment section is out of reach; [this page](/answers/instagram-comments-api-other-accounts/) covers that gap.

## When the official API is enough

- You manage the accounts: moderating comments, replying, publishing and reading insights for your own or your clients' professional accounts is what the Graph API is built for, and Meta lists no fee for it.
- You need light competitor numbers: follower counts and recent posts of a handful of other professional accounts fit inside Business Discovery.
- You track a few campaign hashtags: up to 30 a week, fetched at least once a day because recent media only reaches back 24 hours.

It stops being enough when you need comment text from accounts you don't manage, more than 30 hashtags a week, or data without setting up a Meta app and App Review.

## What the same jobs cost on okdata

okdata reads public Instagram data with an API key, billed per call, with no Meta app or professional account on your side. New accounts usually get $0.20 of trial credit.

| Job | Calls | Cost on okdata |
|---|---|---|
| 1,000 posts from public accounts | 84 | $0.42 |
| 1,000 posts under a hashtag | 100 | $0.50 |
| 1,000 comments on competitors' posts | about 106 | about $0.53 |
| 100 profiles with follower counts | 100 | $0.50 |

The comment row comes from our test on 18 December 2026: two calls on NASA posts returned 8 and 11 comments, $0.005 each. A full page holds up to 15, which would bring 1,000 comments down to $0.335. Endpoints: [account posts](/apis/instagram/users/posts/list/), [post comments](/apis/instagram/posts/comments/list/), [hashtag posts](/apis/instagram/hashtags/posts/list/) and [profiles](/apis/instagram/users/get/). The per-1,000 breakdown is on [what 1,000 Instagram posts, comments or profiles cost](/answers/instagram-api-cost-per-1000/).

## Try it

```bash
curl -G "https://api.okdata.online/v1/instagram/list/user_posts" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "username=nasa"
```

## Related

- [How can I get the comments on someone else's Instagram post through an API?](/answers/instagram-comments-api-other-accounts/)
- [How do I get Instagram posts for a hashtag through an API?](/answers/instagram-hashtag-posts-api/)
- [How do I get an Instagram account's follower count through an API?](/answers/instagram-follower-count-api/)
- [Official APIs vs data APIs](/compare/official-apis-vs-data-apis/)

## Endpoints used

- [Instagram account posts](https://okdata.online/apis/instagram/users/posts/list/) `instagram.users.posts.list`: $0.005 per call · about 12 posts per page
- [Instagram post comments](https://okdata.online/apis/instagram/posts/comments/list/) `instagram.posts.comments.list`: $0.005 per call · about 15 comments per page
- [Instagram hashtag posts](https://okdata.online/apis/instagram/hashtags/posts/list/) `instagram.hashtags.posts.list`: $0.005 per call · about 10 posts per page
- [Instagram account profile](https://okdata.online/apis/instagram/users/get/) `instagram.users.get`: $0.005 per call

## More about Instagram

- [Instagram API](https://okdata.online/apis/instagram/)
- [Instagram API in Python: profiles, posts and comments (2026)](https://okdata.online/guides/instagram-api-python/)
- [What does it cost to get 1,000 Instagram posts, comments or profiles through an API?](https://okdata.online/answers/instagram-api-cost-per-1000/)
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
- [Meta for Developers: Graph API rate limiting](https://developers.facebook.com/docs/graph-api/overview/rate-limiting/) (read 2026-12-18)
- [Meta for Developers: Hashtag Search guide (30 hashtags in 7 days, top_media change)](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/hashtag-search/) (read 2026-12-18)
- [Meta for Developers: IG Hashtag Search reference](https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-hashtag-search/) (read 2026-12-18)
- [Meta for Developers: IG Hashtag recent_media reference](https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-hashtag/recent-media/) (read 2026-12-18)
- [Meta for Developers: Business Discovery](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/business-discovery/) (read 2026-12-18)
- [Meta for Developers: Comment moderation](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/comment-moderation/) (read 2026-12-18)
- [Meta for Developers: Instagram Platform App Review](https://developers.facebook.com/docs/instagram-platform/app-review/) (read 2026-12-18)

Where people asked this (read 2026-12-18): 

- https://developers.facebook.com/docs/instagram-platform/overview/
- https://developers.facebook.com/docs/graph-api/overview/rate-limiting/

Updated 2026-12-18
