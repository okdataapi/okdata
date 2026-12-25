Canonical page: https://okdata.online/answers/tiktok-follower-count-api/

# How can I get a TikTok account's follower count through an API?

> Read the follower count, total likes and video count of any public TikTok account by handle, with no OAuth from the creator. Fields, price and a weekly tracking example.

**Short answer: **Call okdata's TikTok account profile (/v1/tiktok/get/user) with the handle. It returns followers, following, total likes, video count, bio and verification for $0.0025 a profile, and the creator does not have to log in to anything. Refreshing 200 accounts once a week for a month is 800 calls, $2.00.

You keep a sheet of 200 TikTok creators you might work with, and the follower column is three months stale. TikTok's official route to a follower count needs each creator to sign in to your app and grant a stats scope, which is fine for creators who use your product and useless for a prospect list. For public accounts, the handle is enough.

## What one call returns

[TikTok account profile](/apis/tiktok/users/get/) takes `username`, with or without the @.

| Field | Meaning |
|---|---|
| `followers` | Follower count |
| `following` | Accounts it follows |
| `likes` | Total likes across all its videos |
| `posts` | Number of videos |
| `bio`, `verified`, `avatar_url`, `url` | Profile details |

With `view=full` you also get the numeric user ID and the verification reason under `ext`.

## Cost

| Job | Calls | Cost |
|---|---|---|
| One account | 1 | $0.0025 |
| 200 accounts, once | 200 | $0.50 |
| 200 accounts, weekly for 4 weeks | 800 | $2.00 |

## Try it

```bash
curl -s -G "https://api.okdata.online/v1/tiktok/get/user" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  -d username=khaby.lame \
  -d fields=username,name,followers,following,likes,posts,verified
```

For the weekly refresh, loop over the handles in your sheet, write `followers`, `likes` and `posts` with the date, and compare against last week. A creator whose followers jump while likes stay flat is worth a closer look.

## Gotchas

- Use the handle from the profile URL (`tiktok.com/@handle`), not the display name. If a creator renames their handle, the old one returns `not_found`, which is still charged as one call.
- Follower counts inside video and comment objects are empty on purpose; only this endpoint carries them.
- There is no list of who follows an account and no follower history. Store your own snapshots if you need growth.
- Keys are rate limited. In big loops, read the `X-RateLimit-Remaining` header, and on a 429 wait for the seconds in `Retry-After`; rejected calls cost nothing.

## Other routes

- **TikTok Display API**: the right choice when creators connect their own accounts to your product. It needs their consent per account, and in exchange you get data straight from TikTok.
- **TikTok Research API**: free with date and region filters, for approved non-profit academic researchers only.
- **By hand**: for five accounts, open the profiles.

Finding new creators rather than refreshing known ones is a different job; [creator discovery](/solutions/creator-discovery/) shows how search and profiles combine.

## Endpoints used

- [TikTok account profile](https://okdata.online/apis/tiktok/users/get/) `tiktok.users.get`: $0.0025 per call

## More about TikTok

- [TikTok API](https://okdata.online/apis/tiktok/)
- [TikTok comments in Python for sentiment analysis (2026)](https://okdata.online/guides/tiktok-comments-python/)
- [How to get TikTok Creative Center top ads by API](https://okdata.online/guides/tiktok-creative-center-top-ads/)
- [How to collect TikTok Shop product reviews by keyword](https://okdata.online/guides/tiktok-shop-product-reviews/)
- [Who can get TikTok Research API access, and what are its daily limits?](https://okdata.online/answers/tiktok-research-api-access/)
- [TikTok's Research API is only for academics. What can a company use instead?](https://okdata.online/answers/tiktok-research-api-alternative/)
- [TikTokApi keeps throwing EmptyResponseException. Is there a more reliable way to get TikTok data?](https://okdata.online/answers/tiktokapi-emptyresponseexception/)
- [Which pay-per-call APIs give public TikTok and X (Twitter) data?](https://okdata.online/answers/tiktok-x-pay-per-call-api/)
- [How much does it cost to look up follower counts for 1,000 creators?](https://okdata.online/answers/creator-profile-lookup-cost/)
- [How do I find TikTok creators in a niche with an API?](https://okdata.online/answers/find-tiktok-creators-by-niche/)
- [TikTok data APIs: the Research API, scraping or a pay-per-call API (2026)](https://okdata.online/compare/tiktok-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Profile API](https://okdata.online/roles/accounts-get/)

## Sources

Where people asked this (read 2026-11-12): 

- https://stackoverflow.com/questions/72791892
- https://stackoverflow.com/questions/77464264

Updated 2026-11-12
