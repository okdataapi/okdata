Canonical page: https://okdata.online/answers/tiktok-video-search-api/

# Is there an API to search TikTok videos by keyword?

> Search TikTok videos by keyword from code and get plays, likes, comments and shares for each one: the endpoint, the price per page, a curl example and the limits.

**Short answer: **Yes. okdata's TikTok video search (/v1/tiktok/search/videos) takes a keyword and returns a page of about 30 public videos with caption, author, plays, likes, comments and shares for $0.0025 a call. 1,000 videos take 34 calls, $0.085 in total, with no TikTok account and no approval process.

Say a sunscreen brand wants to know what TikTok shows for "sunscreen review" this week: which videos rank, who made them, and how many people watched. In the app that is ten minutes of scrolling and screenshots. With an API key it is one request that returns the same kind of list as structured data, ready for a spreadsheet or a model.

## The endpoint

[TikTok video search](/apis/tiktok/videos/search/) needs one parameter, `query`, typed the way a person types into TikTok's search box. `sort` is optional: `relevance` (the default) or `most_liked`. Each video in the page carries:

- `text` (the caption), `hashtags`, `published_at` and `url`
- `author` with handle, display name and verification
- `metrics.views`, `metrics.likes`, `metrics.comments`, `metrics.shares` and `metrics.favorites` (saves)
- `images` for photo posts, and with `view=full` the length, music title and region under `ext`

## Price

| You want | Calls | Cost |
|---|---|---|
| One page (about 30 videos) | 1 | $0.0025 |
| About 300 videos | 10 | $0.025 |
| 1,000 videos | 34 | $0.085 |

Each page is charged when it comes back, even an empty one or one that failed at the platform; only calls refused before that, such as bad parameters, are free.

## Try it

```bash
curl -s -G "https://api.okdata.online/v1/tiktok/search/videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=sunscreen review" \
  -d sort=most_liked \
  -d fields=id,url,text,published_at,author.username,metrics

# next page: send page.next_cursor back as cursor
curl -s -G "https://api.okdata.online/v1/tiktok/search/videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=sunscreen review" -d sort=most_liked \
  --data-urlencode "cursor=<page.next_cursor>"
```

## What search will not do

- There is no country or date filter. TikTok ranks by relevance or by likes, so `sort=latest` does not promise newest first; sort on `published_at` yourself and drop what is too old.
- `author.followers` is empty inside search results. Look up the creators you care about with [TikTok account profile](/apis/tiktok/users/get/).
- When TikTok hides a play count, `metrics.views` is null and the field is named in `meta.unavailable`.
- How many pages a keyword yields is up to TikTok. Stop when `page.has_more` is false.

## Other ways to search TikTok

- **TikTok's Research API** has keyword, date and region queries and costs nothing, but only approved non-profit academic researchers get access.
- **TikTokApi and similar open-source libraries** drive a real browser. They are free and fine for a weekend project; expect bot checks and empty responses on a server.
- **The app itself** is the right tool for a one-off look at twenty videos.

The [content research](/solutions/content-research/) page shows a full keyword study across platforms, and every TikTok price is on [pricing](/pricing/).

## Endpoints used

- [TikTok video search](https://okdata.online/apis/tiktok/videos/search/) `tiktok.videos.search`: $0.0025 per call · about 30 videos per page

## More about TikTok

- [TikTok API](https://okdata.online/apis/tiktok/)
- [TikTok comments in Python for sentiment analysis (2026)](https://okdata.online/guides/tiktok-comments-python/)
- [How to get TikTok Creative Center top ads by API](https://okdata.online/guides/tiktok-creative-center-top-ads/)
- [How to collect TikTok Shop product reviews by keyword](https://okdata.online/guides/tiktok-shop-product-reviews/)
- [What does it cost to pull 1,000 posts from X, TikTok, Weibo or Xiaohongshu through an API?](https://okdata.online/answers/social-media-posts-cost-per-1000/)
- [How much does it cost to get 1,000 TikTok videos or comments through an API?](https://okdata.online/answers/tiktok-api-cost-per-1000/)
- [Who can get TikTok Research API access, and what are its daily limits?](https://okdata.online/answers/tiktok-research-api-access/)
- [TikTok's Research API is only for academics. What can a company use instead?](https://okdata.online/answers/tiktok-research-api-alternative/)
- [How do I add TikTok and YouTube data as tools in a Node.js agent?](https://okdata.online/answers/node-agent-tiktok-youtube-tools/)
- [TikTokApi keeps throwing EmptyResponseException. Is there a more reliable way to get TikTok data?](https://okdata.online/answers/tiktokapi-emptyresponseexception/)
- [TikTok data APIs: the Research API, scraping or a pay-per-call API (2026)](https://okdata.online/compare/tiktok-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Post search API](https://okdata.online/roles/posts-search/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/davidteather/TikTok-Api/issues/1206
- https://github.com/davidteather/TikTok-Api/issues/1039

Updated 2026-11-12
