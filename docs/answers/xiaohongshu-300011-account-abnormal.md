Canonical page: https://okdata.online/answers/xiaohongshu-300011-account-abnormal/

# Xiaohongshu returns error 300011 (account abnormal). How do I keep collecting notes?

> What Xiaohongshu error code 300011 means for scrapers and MCP tools, why the account is the problem, and how to read public notes without logging any account in.

**Short answer: **Code 300011 means Xiaohongshu has flagged the logged-in account behind your requests as abnormal, so it stops serving that account data. Public notes can still be read through okdata, which uses no account of yours: note search is $0.045 per page of about 20 notes and a creator profile $0.022.

A scraper or an MCP tool such as xiaohongshu-mcp has been pulling notes with your account's cookie. One morning every call returns `{"code": 300011, "success": false}`, or the tool reports that the account is abnormal and asks you to switch accounts. The data is still public. What changed is that Xiaohongshu now treats that one account as a bot, and the code is attached to the account, not to your code. You will often see it next to 300012 and 300013, which point at the IP and the request rate. For public notes, the fix is to stop needing an account at all.

## Stop depending on an account

Logging in again, or buying a fresh account, starts the same clock over. If the job is reading public notes and creator pages, an API that fetches them for you removes the account from the picture. okdata needs only an API key; Xiaohongshu never sees an account of yours, so there is nothing to flag.

- [Xiaohongshu note search](/apis/xiaohongshu/notes/search/) by keyword, newest or most popular first.
- [Xiaohongshu note detail](/apis/xiaohongshu/notes/get/) by note ID or link.
- [Xiaohongshu account profile](/apis/xiaohongshu/users/get/): followers, likes and saves, note count.

## Cost of a daily job

Say you watch three keywords and look at ten creators every day.

| Daily task | Calls | Cost |
|---|---|---|
| 3 keywords, 2 pages each | 6 | $0.27 |
| 10 creator profiles | 10 | $0.22 |
| One day | 16 | $0.49 |
| Thirty days | 480 | $14.70 |

A call that reached the platform is charged even when it comes back empty or failed. Repeating a finished call with the same `Idempotency-Key` within 24 hours is free.

## Python example

```python
import os, requests

r = requests.get(
    "https://api.okdata.online/v1/xiaohongshu/get/user",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://www.xiaohongshu.com/user/profile/5f1234567890abcdef123456"},
    timeout=60,
)
body = r.json()
print(body["data"]["item"]["followers"], body["meta"]["billing"]["amount"])
```

Errors come back with `charged` and `retry` fields, so your loop knows whether to wait or fix the request. The full list is on the [errors page](/docs/errors/).

## What you give up

- Anything that needs a login: your own feed, private notes, messages, posting. This is read-only public data.
- View counts. Xiaohongshu does not show them, so `metrics.views` is null and `meta.unavailable` says so.
- Cheap replies. The comments endpoint returns top-level comments with a reply count; the replies themselves come from [comment replies](/apis/xiaohongshu/comments/replies/list/), about 5 a call for $0.035, so fetch them only for the comments that matter.

If you need to post or reply from an account, keep the logged-in tool for that part and slow it right down; that is the only way 300011 stays away. For reading, the [competitor monitoring](/solutions/competitor-monitoring/) page shows a daily setup built on these calls.

## Endpoints used

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Xiaohongshu note detail](https://okdata.online/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`: $0.045 per call
- [Xiaohongshu account profile](https://okdata.online/apis/xiaohongshu/users/get/) `xiaohongshu.users.get`: $0.022 per call
- [Xiaohongshu comment replies](https://okdata.online/apis/xiaohongshu/comments/replies/list/) `xiaohongshu.comments.replies.list`: $0.035 per call · about 5 comments per page

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [Is there a Xiaohongshu MCP server that doesn't need a QR code login?](https://okdata.online/answers/xiaohongshu-mcp-qr-login-expires/)
- [How can a university outside China see what Chinese students say about it on Xiaohongshu (RedNote) and Zhihu?](https://okdata.online/answers/chinese-students-university-xiaohongshu-zhihu/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [How much does a Xiaohongshu (RedNote) note search API cost, per 1,000 notes and comments?](https://okdata.online/answers/xiaohongshu-note-search-api-price/)
- [Does Xiaohongshu have an official API for searching notes and reading comments?](https://okdata.online/answers/xiaohongshu-official-api/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/cv-cat/Spider_XHS/issues/109
- https://github.com/xpzouying/xiaohongshu-mcp/issues/877

Updated 2026-12-12
