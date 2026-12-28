Canonical page: https://okdata.online/answers/kuaishou-search-export-comments/

# How do I search Kuaishou videos by keyword and export their comments?

> Search Kuaishou videos by keyword with views, likes, comments, shares and saves in the results, then export the comments of the ones worth reading. Parameters, a real response and cost.

**Short answer: **okdata's Kuaishou video search returns about 10 videos a page for $0.022, already with views, likes, comments, shares and saves. Pass the 3x… video ID or link of the ones you want to Kuaishou video comments, $0.0025 a page. Three pages of search plus five pages of comments on 10 videos cost $0.191.

Kuaishou (快手) is China's second-largest short-video app after Douyin, strongest outside the big cities. Its website lets you search, but not export, and comments have to be opened one video at a time. To measure how much a brand or topic is talked about there and what viewers say, work in two steps: search by keyword, where each result already carries its view count and engagement, pick the videos worth reading, then pull their comments. Unlike WeChat Channels, Kuaishou search results include views, so no per-video lookup is needed in between.

## The calls

1. **Search.** Call [Kuaishou video search](/apis/kuaishou/videos/search/) with your keywords in `query`, in Chinese for Chinese results. `sort` takes `relevance` (the default), `latest` or `popular`; `published_within` takes `day`, `week` or `month`; `duration` can limit results to under a minute, one to five minutes or over five. Each result has a video `id` starting with `3x`, the link, caption, time posted, author, and views, likes, comments, shares and saves under `metrics`. Page with `page.next_cursor`.
2. **Read the comments.** Pass the video `id` or its `www.kuaishou.com/short-video/…` link to [Kuaishou video comments](/apis/kuaishou/videos/comments/list/). Each comment has an `id`, `text`, `likes` and `published_at`. Keep paging until `page.has_more` is false.
3. **Replies, if you need them.** [Kuaishou comment replies](/apis/kuaishou/comments/replies/list/) takes the comment `id` and the video ID as `post_id`, $0.0025 a page.

## A real run

On November 20, 2026 we searched for 蜜雪冰城 (Mixue, the bubble tea chain). One page returned 9 videos in relevance order, posted anywhere from 2022 to 2026. One of them:

```json
{
  "id": "3xvfvhyqt22238w",
  "url": "https://www.kuaishou.com/short-video/3xvfvhyqt22238w",
  "published_at": "2026-03-27T15:30:26.113Z",
  "metrics": { "views": 823765, "likes": 33869, "comments": 713, "shares": 3611, "favorites": 861, "reposts": 0 }
}
```

Its first page of comments held 31 comments with `has_more: true`; the most-liked had 2,652 likes. None of the 31 carried `replies` (the reply count) or `ip_location`, and `meta.unavailable` marks the reply count as not provided by this endpoint.

## What it costs

| Approach | Calls | Cost |
|---|---|---|
| One page of search | 1 | $0.022 |
| Five pages of comments on one video | 5 | $0.0125 |
| Three search pages, five comment pages on 10 videos | 53 | $0.191 |

Comments are much cheaper than search, so most of the money goes on searching. Sharper keywords that need fewer search pages save more than reading fewer comments.

## Gotchas

- **Page sizes vary.** The first page of comments is bigger, often 30 to 40 (ours had 31), and later pages hold about 20; the search page had 9. Rely on `has_more` to know when you are done. A featured comment from the first page can come again on a later one, so dedupe by `id`.
- **Comments are not in time order.** Our first page mixed comments from late March and June. Sort by `published_at` after you have them all.
- **You cannot see which comments have replies.** Reply counts are not returned, so expand the most-liked comments and expect some empty pages.
- **Relevance digs up old videos.** Our results included 2022. Add `published_within=month` or use `sort=latest` for recent ones.
- **Short links.** How `v.kuaishou.com` links relate to video IDs: [What is a Kuaishou video ID, and how do I use a v.kuaishou.com link?](/answers/kuaishou-video-id-short-link/)
- **Commenter names are personal data.** For sentiment work, the text, likes and time are enough.

## Related

- Full Python examples: [Kuaishou API in Python](/guides/kuaishou-api-python/)
- The same job on Douyin: [How do I export Douyin video comments for sentiment analysis?](/answers/douyin-export-comments-sentiment/)
- Turning comments from several platforms into findings: [word of mouth](/solutions/word-of-mouth/)

## Endpoints used

- [Kuaishou video search](https://okdata.online/apis/kuaishou/videos/search/) `kuaishou.videos.search`: $0.022 per call · about 10 videos per page
- [Kuaishou video comments](https://okdata.online/apis/kuaishou/videos/comments/list/) `kuaishou.videos.comments.list`: $0.0025 per call · about 20 comments per page
- [Kuaishou comment replies](https://okdata.online/apis/kuaishou/comments/replies/list/) `kuaishou.comments.replies.list`: $0.0025 per call · about 20 comments per page

## More about Kuaishou

- [Kuaishou API](https://okdata.online/apis/kuaishou/)
- [Kuaishou API in Python: videos, accounts and comments (2026)](https://okdata.online/guides/kuaishou-api-python/)
- [How can a team outside China get Kuaishou creator and video data?](https://okdata.online/answers/kuaishou-data-outside-china-english/)
- [What is a Kuaishou video ID, and how do I use a v.kuaishou.com link?](https://okdata.online/answers/kuaishou-video-id-short-link/)
- [Which pay-per-call APIs give an AI agent live data from Chinese social media?](https://okdata.online/answers/china-pay-per-call-social-data-ai-agents/)
- [How do I get Kuaishou's hot list through an API?](https://okdata.online/answers/kuaishou-hot-list-api/)
- [How long do trending topics stay on China's hot search lists?](https://okdata.online/answers/china-trending-topics-how-long/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Comments API](https://okdata.online/roles/posts-comments-list/)
- [Comment replies API](https://okdata.online/roles/comments-replies-list/)
- [Post search API](https://okdata.online/roles/posts-search/)
- [Kuaishou hot list: today’s list](https://okdata.online/tools/hot-search/kuaishou/)

## Sources

Where people asked this (read 2026-11-20): 

- https://ask.csdn.net/questions/7463267

Updated 2026-11-20
