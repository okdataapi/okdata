Canonical page: https://okdata.online/answers/weibo-search-without-cookie/

# How can I search Weibo posts by keyword without a login cookie?

> Search Weibo by keyword from code with no Weibo account, cookie or QR login: the endpoint, price per page, a curl example, and when a cookie crawler still wins.

**Short answer: **Use okdata's Weibo post search (/v1/weibo/search/posts) with an API key and no Weibo login: send a keyword, get posts with text, author, reposts, comments and likes. Each page of about 10 posts costs $0.0025, and 1,000 posts take 100 calls, $0.25 in total.

Most open-source Weibo crawlers start the same way: log in to Weibo in a browser, copy the cookie, paste it into a config file. The cookie expires after a while, the job fails at 3 am, and an account that searches hard enough can get restricted. If all you need is posts that match a keyword, you can skip the account entirely. okdata takes an API key, runs the search on public Weibo data and returns clean JSON.

## The endpoint

[Weibo post search](/apis/weibo/posts/search/) has two parameters that matter:

- `query`: the keywords, typed as you would type them into Weibo's search box. Chinese works as is.
- `sort`: `hot` (the default) for posts with the most engagement, or `latest` for newest first.

Each post comes back with `text`, `published_at`, `url`, the author's ID, name, follower count and verification, `metrics.likes`, `metrics.comments`, `metrics.reposts`, images and hashtags. Video posts also carry a play count in `metrics.views` where Weibo shows one.

## Price

| You want | Calls | Cost |
|---|---|---|
| One page | 1 | $0.0025 |
| 200 posts | 20 | $0.05 |
| 1,000 posts | 100 | $0.25 |

A bad parameter is refused for free. A busy platform or a timeout at the platform is charged like any call.

## curl

```bash
curl -s -G "https://api.okdata.online/v1/weibo/search/posts" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=新能源 车展" \
  -d sort=latest \
  -d fields=id,text,published_at,author.name,metrics

# next page: pass page.next_cursor back
curl -s -G "https://api.okdata.online/v1/weibo/search/posts" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=新能源 车展" -d sort=latest \
  --data-urlencode "cursor=<page.next_cursor>"
```

If you get `rate_limited`, wait the number of seconds in the `Retry-After` header and send the same request again. The full list of error codes and which ones to retry is on [errors](/docs/errors/).

## What you give up without a login

- Besides search, the hot search board and account profiles, the catalog has [single posts](/apis/weibo/posts/get/), [comments](/apis/weibo/posts/comments/list/) and [one account's posts](/apis/weibo/users/posts/list/), all without a cookie.
- Long posts can be cut short in search results. Ask for `view=full` and check `ext.is_long_text`; the full text is on the post's page.
- Search shows what Weibo's search shows. Posts hidden from search will not appear here either.
- Fields Weibo does not expose, such as shares and favorites, are null and listed in `meta.unavailable`.

## When a cookie or the official route is better

- If you need comment threads or a full account timeline, a cookie-based crawler such as weibo-crawler or MediaCrawler gets them. Use a spare account and a slow pace.
- Weibo's open platform offers keyword search to verified developers on a plan. Choose it when your company needs a contract with Weibo itself.
- For a dozen posts, the Weibo app is free.

To run the same search from Claude or another agent, connect the [MCP server](/mcp/).

## Endpoints used

- [Weibo post search](https://okdata.online/apis/weibo/posts/search/) `weibo.posts.search`: $0.0025 per call · about 10 posts per page
- [Weibo post detail](https://okdata.online/apis/weibo/posts/get/) `weibo.posts.get`: $0.0025 per call
- [Weibo post comments](https://okdata.online/apis/weibo/posts/comments/list/) `weibo.posts.comments.list`: $0.0025 per call · about 20 comments per page
- [Weibo account posts](https://okdata.online/apis/weibo/users/posts/list/) `weibo.users.posts.list`: $0.0025 per call · about 20 posts per page

## More about Weibo

- [Weibo API](https://okdata.online/apis/weibo/)
- [Weibo API in Python: search, profiles and hot search (2026)](https://okdata.online/guides/weibo-api-python/)
- [How do I monitor Weibo for new posts mentioning my brand?](https://okdata.online/answers/weibo-keyword-monitoring/)
- [Is there an English API for Chinese social media data (Douyin, Weibo, Bilibili)?](https://okdata.online/answers/chinese-social-media-api-english/)
- [How do I find Weibo bloggers (KOLs) in a niche?](https://okdata.online/answers/weibo-find-kols-in-niche/)
- [How do I get alerted when my brand or a keyword hits Weibo hot search?](https://okdata.online/answers/weibo-hot-search-brand-alert/)
- [How do I export Weibo search results to Excel?](https://okdata.online/answers/weibo-search-export-excel/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Comments API](https://okdata.online/roles/posts-comments-list/)
- [Account posts API](https://okdata.online/roles/accounts-posts-list/)
- [Post detail API](https://okdata.online/roles/posts-get/)
- [Post search API](https://okdata.online/roles/posts-search/)
- [Weibo hot search: today’s list](https://okdata.online/tools/hot-search/weibo/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/dataabc/weibo-crawler/issues/593
- https://github.com/dataabc/weibo-crawler/issues/367

Updated 2026-12-12
