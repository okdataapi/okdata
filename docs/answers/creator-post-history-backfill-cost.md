Canonical page: https://okdata.online/answers/creator-post-history-backfill-cost/

# How much does it cost to download a creator's full post history?

> What a full backfill of one account costs on Douyin, Xiaohongshu, X and WeChat Official Accounts: pages per account, price per page, and a script that writes as it goes.

**Short answer: **Backfilling an account on okdata costs one call per page of its posts. A Douyin creator with 600 videos is 30 pages, $0.075; 600 Xiaohongshu notes cost $1.05; 600 X posts cost $0.075. A WeChat Official Account with 600 articles takes 60 pages of ten, $1.68.

A competitor review often starts with one question: what has this account published since it started, and which posts took off? Answering it means walking the account's post list from newest to oldest, one page per call. The cost is pages times the price per page, and pages are the post count divided by the page size.

## Cost by account size

| Platform | Endpoint | Posts per page | 600 posts | 3,000 posts |
|---|---|---|---|---|
| Douyin | [Douyin account videos](/apis/douyin/users/videos/list/) | 20 | $0.075 | $0.375 |
| Xiaohongshu | [Xiaohongshu account notes](/apis/xiaohongshu/users/notes/list/) | 20 | $1.05 | $5.25 |
| X | [X account posts](/apis/x/users/posts/list/) | 20 | $0.075 | $0.375 |
| WeChat Official Account | [Official Account article history](/apis/wechat_mp/accounts/articles/list/) | 10 | $1.68 | $8.40 |

Each list item already carries the text, publish time and metrics, so a backfill rarely needs per-post detail calls. Finding a WeChat account's original ID first is one [account search](/apis/wechat_mp/accounts/search/), $0.064 per account returned.

## A backfill that survives a crash

Write each page to disk as soon as it arrives, and derive each page's `Idempotency-Key` from the account and the cursor. If the script dies and you rerun it within 24 hours, every page it already paid for comes back from storage for free.

```python
import hashlib, json, os, requests

URL = "https://api.okdata.online/v1/douyin/list/user_videos"
KEY = os.environ["OKDATA_API_KEY"]

def backfill(sec_uid, path):
    cursor = None
    with open(path, "w", encoding="utf-8") as out:
        while True:
            page_key = hashlib.sha256(f"{sec_uid}|{cursor}".encode()).hexdigest()
            h = {"Authorization": f"Bearer {KEY}", "Idempotency-Key": page_key}
            params = {"id": sec_uid, **({"cursor": cursor} if cursor else {})}
            body = requests.get(URL, headers=h, params=params, timeout=60).json()
            if body["code"] != "ok":
                raise RuntimeError(f"{body['code']}: {body['message']}")
            for post in body["data"]["items"]:
                out.write(json.dumps(post, ensure_ascii=False) + "\n")
            if not body["page"]["has_more"]:
                return
            cursor = body["page"]["next_cursor"]
```

A rerun starts from the first page again, but the pages it replays show `meta.replayed: true` and a charge of zero.

## Limits to plan for

- You get what the platform shows publicly. Hidden or deleted posts are not in the list, and `page.has_more: false` means you have reached the end of what is visible.
- The result is post data and media links. Video files are not downloaded for you; tools such as yt-dlp do that well.
- If the account is your own, the platform's creator dashboard has reach and audience numbers that no public endpoint returns.

Ongoing tracking after the backfill is cheaper still: see [competitor monitoring](/solutions/competitor-monitoring/).

## Endpoints used

- [Douyin account videos](https://okdata.online/apis/douyin/users/videos/list/) `douyin.users.videos.list`: $0.0025 per call · about 20 videos per page
- [Xiaohongshu account notes](https://okdata.online/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`: $0.035 per call · about 20 notes per page
- [X account posts](https://okdata.online/apis/x/users/posts/list/) `x.users.posts.list`: $0.0025 per call · about 20 posts per page
- [Official Account article history](https://okdata.online/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`: $0.028 per call · about 10 articles per page

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [WeChat Official Account API in Python for RAG (2026)](https://okdata.online/guides/wechat-official-account-api-python/)
- [How to get a WeChat Official Account's articles and full text](https://okdata.online/guides/wechat-official-account-articles/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How much does it cost to track 50 competitor accounts every day?](https://okdata.online/answers/competitor-accounts-tracking-cost/)
- [How do I connect Douyin, Xiaohongshu and WeChat data in WorkBuddy?](https://okdata.online/answers/workbuddy-douyin-xiaohongshu-wechat-data/)
- [Is there one API to monitor competitors on Douyin, RedNote and Bilibili?](https://okdata.online/answers/competitor-monitoring-douyin-xiaohongshu-bilibili/)
- [How do I get Douyin and Xiaohongshu data into a Coze or Dify workflow without cookies?](https://okdata.online/answers/coze-dify-douyin-xiaohongshu-data/)
- [Is there one API for Douyin, Xiaohongshu and WeChat Channels data?](https://okdata.online/answers/douyin-xiaohongshu-wechat-channels-one-api/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://stackoverflow.com/questions/59690743/scraping-all-videos-from-a-tiktok-profile
- https://stackoverflow.com/questions/50614117/how-to-get-public-user-all-posts-from-instagram-without-instagram-api

Updated 2026-11-12
