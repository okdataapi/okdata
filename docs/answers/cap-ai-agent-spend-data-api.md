Canonical page: https://okdata.online/answers/cap-ai-agent-spend-data-api/

# How do I stop an AI agent from overspending on a paid data API?

> Agents loop, retry and page further than you meant. Budget guardrails for Xiaohongshu, Douyin and other social data calls: free price checks, page caps, prepaid limits.

**Short answer: **Have the agent price the task before it runs (looking up endpoints and prices on okdata is free), enforce a page cap and a dollar budget in your own code using the charge returned with every call, and retry only failures that are safe to retry. Because the balance is prepaid, the worst case is the balance itself: 500 runaway Xiaohongshu searches would cost $22.50, then calls stop.

The classic overnight bill comes from an agent stuck in a loop: a tool call fails, the agent tries again, pages a little further, tries again, thousands of times. People on the OpenAI forum describe account limits and try/except wrappers that did not stop the charge before it happened. The guardrail has to sit in the code that makes the call, and it has to know what each call cost.

## Four guardrails, cheapest first

1. **Price the task before running it.** Over MCP, the `find` and `describe` tools cost nothing and need no key, and `describe` shows the price of an endpoint. Ask the agent to say "this is about 12 calls, roughly X" before the first paid `call`. Over HTTP, read prices from the endpoint pages, such as [Xiaohongshu note search](/apis/xiaohongshu/notes/search/) or [Douyin video search](/apis/douyin/videos/search/).
2. **Cap pages in code.** Every page is a separate charge. A `max_pages` argument that the model cannot change beats any instruction in the prompt.
3. **Track real spend.** Each response carries `meta.billing.amount`, the exact charge for that call as a decimal string. Add it up and stop when the budget is gone.
4. **Retry only what is worth retrying.** Errors say whether a retry can help (`retry: "yes"`, `"after_fix"`, `"no"`, `"same_key"`). A failed or empty answer that reached the platform is charged, and so is each retry of it, so a loop of pointless retries burns money as well as time and rate limit.

## What a budget buys

| Budget | Xiaohongshu searches | Douyin searches |
|---|---|---|
| $2.25 | 50 pages | — |
| $1.10 | — | 50 pages |
| Runaway loop, 500 calls | $22.50 | $11.00 |

## A budget wrapper

```python
import os, time, uuid
from decimal import Decimal
import requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

class Budget:
    def __init__(self, usd: str, max_calls: int):
        self.left = Decimal(usd)
        self.calls_left = max_calls

    def get(self, path: str, **params):
        key = str(uuid.uuid4())  # one key per logical call, reused on retry
        for _ in range(3):
            if self.left <= 0 or self.calls_left <= 0:
                raise RuntimeError("budget used up, stopping")
            body = requests.get(API + path, params=params, timeout=60,
                                headers={**H, "Idempotency-Key": key}).json()
            if body["code"] == "ok":
                self.calls_left -= 1
                self.left -= Decimal(body["meta"]["billing"]["amount"])
                return body
            if body.get("charged"):  # a failure that reached the platform is billed too
                self.calls_left -= 1
                self.left -= Decimal(body["amount"])
            if body.get("retry") not in ("yes", "same_key"):
                raise RuntimeError(f"{body['code']}: {body['message']}")
            time.sleep(body.get("retry_after_seconds") or 2)
        raise RuntimeError("gave up after 3 tries")

budget = Budget("0.50", max_calls=40)
page = budget.get("/v1/xiaohongshu/search/notes", query="防晒霜", sort="latest")
```

Give the agent `budget.get` as its only way to fetch data. It can overshoot by one call at most, because the check runs before the call.

## The hard stop you already have

okdata is prepaid. When the balance reaches zero, calls fail with `insufficient_balance` and nothing is charged, so no loop can spend more than you topped up. Keep the balance near what a week of normal use needs, and check it any time with `GET /v1/account`. A new account usually starts with $0.20.

## Other layers worth adding

Agent frameworks have their own brakes: `max_iterations` on a LangChain agent, `recursion_limit` in LangGraph, a step limit in most others. Use them too; they stop runaway reasoning, which also costs model tokens. API gateways with spending rules help when several teams share one key. Billing dashboards and email alerts are useful, but they report after the money is gone. Prices for every endpoint are on the [pricing page](/pricing/), and every error code with its retry advice is on the [errors page](/docs/errors/).

## Endpoints used

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [Which pay-per-call APIs give an AI agent live data from Chinese social media?](https://okdata.online/answers/china-pay-per-call-social-data-ai-agents/)
- [What do view=compact and fields= do, and do they change the price?](https://okdata.online/answers/api-view-fields-params/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [What does it cost to pull 1,000 posts from X, TikTok, Weibo or Xiaohongshu through an API?](https://okdata.online/answers/social-media-posts-cost-per-1000/)
- [How do I get transcripts of Douyin and RedNote videos? (2026)](https://okdata.online/answers/douyin-xiaohongshu-video-to-text/)
- [Is there one API for Douyin, Xiaohongshu and WeChat Channels data?](https://okdata.online/answers/douyin-xiaohongshu-wechat-channels-one-api/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://community.openai.com/t/how-are-you-handling-runaway-agent-costs/1383593
- https://dev.to/dingdawg/how-an-ai-agent-ran-up-a-47000-bill-in-11-days-and-how-to-stop-it-1fk

Updated 2026-11-12
