Canonical page: https://okdata.online/answers/agent-retry-charged-twice/

# If my agent retries a tool call after a timeout, will I be charged twice?

> Agents retry when an X or Douyin data call times out or the connection drops. How a retry key makes the second attempt replay the first result for free, on HTTP and MCP.

**Short answer: **Not if the retry carries the same idempotency key as the first attempt: okdata keeps each successful result for 24 hours and hands it back with no new charge, so a retried X search costs $0.006 once. A call that reached the platform is charged even when it comes back empty or failed, and retrying a failed one is a new call. After a timeout, resend with the same key to find out whether the first attempt went through.

Here is how it usually goes wrong. The agent asks for page 3 of an X search, the client gives up after 60 seconds, the server finishes the call anyway, and the agent asks again. Without protection you pay for page 3 twice and the agent may process the same posts twice. The MCP spec itself is still working on this: an open issue shows a lost response leading to a re-executed tool call, and a proposal for request idempotency is under discussion. Until clients handle it, the fix lives in the API you call.

## How retries work on okdata

Send a random key with each logical request and reuse it on every retry of that request:

- **HTTP:** an `Idempotency-Key` header.
- **MCP:** the `idempotency_key` argument of the `call` tool.

The rules, from the [errors page](/docs/errors/):

- Same key and same request within 24 hours: you get the stored result with `meta.replayed: true`, `meta.billing.amount: "0"`, the original `request_id` and an `Idempotent-Replayed: true` header. No new charge.
- Same key, different request: rejected as `409 idempotency_conflict`, so a reused key can never return the wrong data.
- Failed calls are not stored. Retrying a failure with the same key runs it again as a new call, charged again if it reaches the platform.
- A retry that arrives while the first attempt is still running gets `rate_limited` with `retry_after_seconds: 1`. Wait a second and send it again with the same key.

## What to do with each outcome

| Response | Charged | Next step |
|---|---|---|
| `ok` | yes, once | use it |
| `timeout` (504) | yes, once, if it reached the platform | resend with the same key, or look it up at `/v1/calls/{request_id}` |
| `busy`, `fetch_failed` | yes, once, if it reached the platform | retry with the same key; the retry is a new call |
| `internal_error` | no | retry with the same key |
| `rate_limited` (429) | no | wait `retry_after_seconds`, retry with the same key |
| `invalid_params`, `insufficient_balance` | no | fix the request or top up first |
| `not_found` | yes, the call price | do not retry |

## What the key saves

| Job: 5 pages of X search | Calls billed | Cost |
|---|---|---|
| Each page retried 3 times, no key | 15 | $0.09 |
| Same retries with a key | 5 | $0.03 |

The same holds for [Douyin video search](/apis/douyin/videos/search/) at $0.022 a page, or any other endpoint such as [X post search](/apis/x/posts/search/); the more expensive the endpoint, the more a missing key costs.

## Code

```python
import os, time, uuid
import requests

URL = "https://api.okdata.online/v1/x/search/posts"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def search_page(query, cursor=None):
    key = str(uuid.uuid4())               # one key for this page, reused below
    params = {"query": query, "sort": "latest", **({"cursor": cursor} if cursor else {})}
    for attempt in range(4):
        try:
            body = requests.get(URL, headers={**H, "Idempotency-Key": key},
                                params=params, timeout=60).json()
        except requests.Timeout:
            continue                       # same key: a finished call replays for free
        if body["code"] == "ok":
            return body
        if body["retry"] in ("yes", "same_key"):
            time.sleep(body.get("retry_after_seconds") or 2 ** attempt)
            continue
        raise RuntimeError(f"{body['code']}: {body['message']}")
    raise RuntimeError("no answer after 4 tries")
```

If your agent talks MCP, tell it in the system prompt: "When you retry `call`, pass the same `idempotency_key` as the first attempt."

## Alternatives

A dedupe cache in your own code (store results by request hash) prevents double processing inside one process, but it cannot stop a second charge if the first response never arrived. Some APIs offer no idempotency at all; with those, keep timeouts generous and avoid automatic retries on calls that cost money. Request shapes and headers are on the [requests page](/docs/requests/).

## Endpoints used

- [X post search](https://okdata.online/apis/x/posts/search/) `x.posts.search`: $0.006 per call · about 20 posts per page
- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page

## More about X (Twitter)

- [X (Twitter) API](https://okdata.online/apis/x/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to search X (Twitter) posts by keyword and export them](https://okdata.online/guides/x-search-posts-by-keyword/)
- [How to record X (Twitter) trends for several countries every day](https://okdata.online/guides/x-trends-by-country/)
- [Should I use a platform's official API or a third-party social data API?](https://okdata.online/answers/official-api-vs-third-party-social-data/)
- [What does it cost to pull 1,000 posts from X, TikTok, Weibo or Xiaohongshu through an API?](https://okdata.online/answers/social-media-posts-cost-per-1000/)
- [What happens to a social data API when the platform changes or an endpoint breaks?](https://okdata.online/answers/social-data-api-reliability-failover/)
- [Can a pay-per-call data API change its prices in the middle of my project?](https://okdata.online/answers/data-api-price-changes/)
- [How do I give a LangChain or LangGraph agent social media data tools?](https://okdata.online/answers/langchain-mcp-social-data-tools/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [X (Twitter) data APIs: official pay-per-use, scraping or a third-party API (2026)](https://okdata.online/compare/x-twitter-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/modelcontextprotocol/modelcontextprotocol/issues/3394
- https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3182

Updated 2026-11-12
