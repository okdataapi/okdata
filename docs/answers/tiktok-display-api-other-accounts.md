Canonical page: https://okdata.online/answers/tiktok-display-api-other-accounts/

# Can the TikTok Display API read other people's videos or comments?

> What TikTok's Display API can and cannot read, why comments and other accounts' videos are out of reach, and how to get public TikTok data about any account instead.

**Short answer: **No. TikTok's Display API only returns the profile and videos of users who log in and authorize your app, and it has no endpoint for comments. For public videos, comments and profiles of any account, okdata charges $0.0025 per video, $0.0025 per profile and $0.0025 per page of about 50 comments, with no OAuth step.

A developer registers a TikTok app, gets Display API access approved, and tries to read the comments on a competitor's video. It does not work, and it was never meant to. The Display API exists so a person can sign in with TikTok and show their own profile and videos inside your product. Every call runs on that person's access token, so the data is theirs and nobody else's.

## Display API versus public data

| You want | Display API | Here |
|---|---|---|
| Your signed-in user's profile and stats | Yes, with their consent | [Account profile](/apis/tiktok/users/get/) works too, by handle |
| That user's own videos with counts | Yes | One video at a time with [video detail](/apis/tiktok/videos/get/) |
| Another account's profile | No | Yes, $0.0025 |
| Any public video's stats | No | Yes, $0.0025 |
| Comments on a video | No | [Video comments](/apis/tiktok/videos/comments/list/), $0.0025 per page |
| Keyword search | No | [Video search](/apis/tiktok/videos/search/), $0.0025 per page |

## Reading comments on someone else's video

```bash
curl -s -G "https://api.okdata.online/v1/tiktok/list/video_comments" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  -d id=7305085486984858894 \
  -d fields=text,likes,replies,published_at,author.username
```

The `id` is the long number in the video URL. If you only have a share link, pass it to video detail first; its response carries the ID. Then send `page.next_cursor` back as `cursor` for each further page. Fifty pages, about 2,500 comments, cost $0.125.

## Limits to plan around

- Public data only. Videos you cannot see without logging in, and deleted posts, return `not_found`, which is still charged as one call.
- Comments are the top level with a `replies` count. Reply threads are not returned.
- There is no profile video list. To see what an account posts, search for its topics or collect links from its page.
- Nothing here acts on an account: no posting, no replies, no likes.

## Which to use

Use the Display API when your users are TikTok creators who want to connect their accounts: a link-in-bio tool, a portfolio, a dashboard of their own posts. Consent comes built in, and the data comes straight from TikTok. Use public data endpoints when the accounts you study never heard of your app: competitors, creators you might hire, conversations about your category. If you are an academic, TikTok's Research API covers public data for approved projects.

Plugging the public endpoints into an AI assistant takes one config block; see [MCP](/mcp/). For the comment side of brand research, see [word of mouth](/solutions/word-of-mouth/).

## Endpoints used

- [TikTok video detail](https://okdata.online/apis/tiktok/videos/get/) `tiktok.videos.get`: $0.0025 per call
- [TikTok video comments](https://okdata.online/apis/tiktok/videos/comments/list/) `tiktok.videos.comments.list`: $0.0025 per call · about 50 comments per page
- [TikTok account profile](https://okdata.online/apis/tiktok/users/get/) `tiktok.users.get`: $0.0025 per call

## More about TikTok

- [TikTok API](https://okdata.online/apis/tiktok/)
- [TikTok comments in Python for sentiment analysis (2026)](https://okdata.online/guides/tiktok-comments-python/)
- [How to get TikTok Creative Center top ads by API](https://okdata.online/guides/tiktok-creative-center-top-ads/)
- [How to collect TikTok Shop product reviews by keyword](https://okdata.online/guides/tiktok-shop-product-reviews/)
- [TikTok's Research API is only for academics. What can a company use instead?](https://okdata.online/answers/tiktok-research-api-alternative/)
- [TikTokApi keeps throwing EmptyResponseException. Is there a more reliable way to get TikTok data?](https://okdata.online/answers/tiktokapi-emptyresponseexception/)
- [Who can get TikTok Research API access, and what are its daily limits?](https://okdata.online/answers/tiktok-research-api-access/)
- [Which pay-per-call APIs give public TikTok and X (Twitter) data?](https://okdata.online/answers/tiktok-x-pay-per-call-api/)
- [How do I export all the comments on a TikTok video to CSV or Excel?](https://okdata.online/answers/export-tiktok-comments-csv/)
- [TikTok data APIs: the Research API, scraping or a pay-per-call API (2026)](https://okdata.online/compare/tiktok-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Comments API](https://okdata.online/roles/posts-comments-list/)
- [Profile API](https://okdata.online/roles/accounts-get/)

## Sources

Where people asked this (read 2026-11-12): 

- https://stackoverflow.com/questions/73308152
- https://stackoverflow.com/questions/72791892

Updated 2026-11-12
