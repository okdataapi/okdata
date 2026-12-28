Canonical page: https://okdata.online/answers/competitor-accounts-tracking-cost/

# How much does it cost to track 50 competitor accounts every day?

> Daily tracking of 50 competitor accounts on Douyin, Xiaohongshu, X and WeChat Official Accounts: calls per day, the monthly bill, and why one page per account is enough.

**Short answer: **Checking the newest page of each account once a day is one call per account. For 50 competitors split as 20 Douyin, 15 Xiaohongshu, 10 X and 5 WeChat Official Accounts, a month on okdata costs $22.20. A weekly follower snapshot of the 20 Douyin accounts adds $0.20.

A growth team that wants a morning note saying "competitor A posted three videos yesterday, one is already at 40,000 likes" does not need to crawl anything deep. Account post lists come newest first, and most brand accounts publish fewer posts in a day than one page holds. So the daily job is one call per account.

## The monthly bill for 50 accounts

| Platform | Endpoint | Accounts | Calls a month | Month |
|---|---|---|---|---|
| Douyin | [Douyin account videos](/apis/douyin/users/videos/list/) | 20 | 600 | $1.50 |
| Xiaohongshu | [Xiaohongshu account notes](/apis/xiaohongshu/users/notes/list/) | 15 | 450 | $15.75 |
| X | [X account posts](/apis/x/users/posts/list/) | 10 | 300 | $0.75 |
| WeChat | [Official Account article history](/apis/wechat_mp/accounts/articles/list/) | 5 | 150 | $4.20 |
| Douyin followers, weekly | [Douyin account profile](/apis/douyin/users/get/) | 20 | 80 | $0.20 |

Re-reading the first page every day has a side benefit: the likes and comments on the last few posts are refreshed too, so you see which new post is taking off without any extra calls. WeChat is the exception: its article list usually comes without reads or likes, so those take one [article stats](/apis/wechat_mp/articles/metrics/) call per article. Checking each of the 5 accounts' daily headline adds 150 calls, $6.75 a month. Checking weekly instead of daily cuts the list calls to about a seventh.

## One account, one call

```bash
curl -G "https://api.okdata.online/v1/xiaohongshu/list/user_notes" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=5f1234567890abcdef123456' \
  --data-urlencode 'fields=id,title,published_at,metrics.likes,metrics.comments'
```

Compare the returned IDs with yesterday's file; anything new is a new post. Keep the response's `meta.fetched_at` with the snapshot so the report says when the numbers were read.

## What to watch for

- News-style accounts that post more than a page a day need a second page on busy days. Fetch it only when every post on page one is new.
- Account IDs come first. On Douyin and Xiaohongshu that is the profile ID or link; for WeChat it is the original ID from [Official Account search](/apis/wechat_mp/accounts/search/), looked up once and saved.
- Public posts only. Ads shown only to targeted audiences and deleted posts do not appear.

## Other ways to do it

Following the accounts and reading them yourself works up to about ten. Subscription dashboards sell ready-made rankings and are worth it when you want industry leaderboards more than your own list. When you want your own list in your own sheet or in an AI daily brief, the calls above are the simpler route; the [competitor monitoring guide](/solutions/competitor-monitoring/) shows the full setup.

## Endpoints used

- [Douyin account videos](https://okdata.online/apis/douyin/users/videos/list/) `douyin.users.videos.list`: $0.0025 per call · about 20 videos per page
- [Xiaohongshu account notes](https://okdata.online/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`: $0.035 per call · about 20 notes per page
- [X account posts](https://okdata.online/apis/x/users/posts/list/) `x.users.posts.list`: $0.0025 per call · about 20 posts per page
- [Official Account article history](https://okdata.online/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`: $0.028 per call · about 10 articles per page
- [Douyin account profile](https://okdata.online/apis/douyin/users/get/) `douyin.users.get`: $0.0025 per call
- [Official Account article stats](https://okdata.online/apis/wechat_mp/articles/metrics/) `wechat_mp.articles.metrics`: $0.045 per call

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [WeChat Official Account API in Python for RAG (2026)](https://okdata.online/guides/wechat-official-account-api-python/)
- [How to get a WeChat Official Account's articles and full text](https://okdata.online/guides/wechat-official-account-articles/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How much does it cost to download a creator's full post history?](https://okdata.online/answers/creator-post-history-backfill-cost/)
- [How do I get Douyin and Xiaohongshu data into a Coze or Dify workflow without cookies?](https://okdata.online/answers/coze-dify-douyin-xiaohongshu-data/)
- [How do I connect Douyin, Xiaohongshu and WeChat data in WorkBuddy?](https://okdata.online/answers/workbuddy-douyin-xiaohongshu-wechat-data/)
- [How do I get an AI daily report of what competitors posted on Xiaohongshu and Douyin?](https://okdata.online/answers/ai-competitor-daily-report/)
- [Is there one API to monitor competitors on Douyin, RedNote and Bilibili?](https://okdata.online/answers/competitor-monitoring-douyin-xiaohongshu-bilibili/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/vladkens/twscrape/issues/268

Updated 2026-11-12
