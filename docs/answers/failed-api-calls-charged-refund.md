Canonical page: https://okdata.online/answers/failed-api-calls-charged-refund/

# Am I charged when a data API call fails or finds nothing?

> Which social data API outcomes cost money: errors, deleted posts, timeouts, empty Xiaohongshu searches, per-item WeChat searches, and which refusals stay free.

**Short answer: **On okdata, a call that reached the platform is charged once at the endpoint's normal price even when it comes back empty, not found or failed: a Xiaohongshu search costs $0.045 whether it finds notes, finds nothing or the platform fails on it. Calls stopped before reaching the platform are free: bad parameters, a low balance, key problems and rate limits, and the amount held for them goes straight back to your balance. Test a new keyword on one page before paging.

Teams that have used credit-based tools know the feeling: a run fails halfway and nobody can say what the credits paid for. Developers file issues about it, such as a request to [stop losing credits when search requests fail](https://github.com/enginow-in/cortex/issues/209). Here is exactly what is and is not billed, and how each response tells you.

## Outcome by outcome

| What happened | Code | Charged | Retry? |
|---|---|---|---|
| Wrong or missing key | `unauthorized` | no | after fixing |
| Bad parameter | `invalid_params` | no | after fixing |
| Balance too low for this call | `insufficient_balance` | no | after topping up |
| Post deleted, account private | `not_found` | yes, the call price | no |
| Too many requests | `rate_limited` | no | yes, after `retry_after_seconds` |
| Platform or source down | `fetch_failed`, `busy` | yes, once, if the call reached the platform | yes, with backoff; a retry is a new call |
| No answer in time | `timeout` | yes, once, if the call reached the platform | with the same `Idempotency-Key` |
| Something broke on our side | `internal_error` | no | yes, with backoff |
| Search found nothing | `ok`, empty `items` | yes, the call price | change the query |

Behind the table: before a call goes out, the most it can cost is held from your balance. On success the real price is charged. An empty, not-found or failed answer that reached the platform is charged once at the endpoint's price (one item on a per-item endpoint), however many times we retried behind the scenes. When a call is stopped before it reaches the platform, the whole hold is released on the spot.

## Answers that cost money without returning data

- **Empty results.** A [Xiaohongshu note search](/apis/xiaohongshu/notes/search/) that matches nothing is still a completed search: $0.045. Run one page of a new keyword before paging through it.
- **Per-item search with no matches.** [Official Account search](/apis/wechat_mp/accounts/search/) is billed per account returned, at least one: $0.064 even when nothing matches.
- **Not found and source failures.** A [Douyin video lookup](/apis/douyin/videos/get/) for a deleted video is `not_found` and costs $0.0025, the same as a lookup where the platform failed or timed out. Sending it again is a new call and is charged again.

What stays free: bad parameters, a low balance, key or spend-limit problems, rate limits, paused endpoints, errors on our side, the MCP `find`, `describe` and `account` tools, and replaying a stored result with the same `Idempotency-Key` within 24 hours.

## Keep a clean record

```python
import os, requests

H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
body = requests.get("https://api.okdata.online/v1/douyin/get/video", headers=H,
                    params={"url": "https://v.douyin.com/xxxxxx/"}, timeout=60).json()

if body["code"] == "ok":
    print("charged", body["meta"]["billing"]["amount"], "balance", body["meta"]["billing"]["balance_after"])
else:
    print(body["code"], "charged:", body["charged"], "request_id:", body["request_id"])
```

For a timeout, look the call up at `GET https://api.okdata.online/v1/calls/{request_id}` to see how it settled.

## Refunds of balance

Calls refused before reaching the platform never leave your balance. When an empty or failed answer was charged, its error body says `charged: true` with the `amount`, so every charge is on record. Top-ups themselves are final under the [terms of service](/terms/): unused balance is not refunded, but it never expires, so top up what you expect to use. Every code is explained on the [errors page](/docs/errors/), and prices are on the [pricing page](/pricing/).

## Endpoints used

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Official Account search](https://okdata.online/apis/wechat_mp/accounts/search/) `wechat_mp.accounts.search`: $0.064 per account · at most $0.64 per call
- [Douyin video detail](https://okdata.online/apis/douyin/videos/get/) `douyin.videos.get`: $0.0025 per call

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [WeChat Official Account API in Python for RAG (2026)](https://okdata.online/guides/wechat-official-account-api-python/)
- [How to get a WeChat Official Account's articles and full text](https://okdata.online/guides/wechat-official-account-articles/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How do I get Douyin, Xiaohongshu and WeChat data into Qwen?](https://okdata.online/answers/qwen-douyin-xiaohongshu-data/)
- [Can Tencent Yuanbao read Douyin and Xiaohongshu data?](https://okdata.online/answers/yuanbao-douyin-xiaohongshu-data/)
- [How do I write a Claude Code skill that pulls Douyin comments or Xiaohongshu notes?](https://okdata.online/answers/agent-skill-social-media-data/)
- [How do I compare data API prices quoted per call, per result, per credit or per GB?](https://okdata.online/answers/compare-data-api-pricing-units/)
- [How do I export every video from a Douyin creator's account?](https://okdata.online/answers/douyin-creator-all-videos/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/enginow-in/cortex/issues/209

Updated 2026-12-11
