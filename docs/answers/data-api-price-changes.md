Canonical page: https://okdata.online/answers/data-api-price-changes/

# Can a pay-per-call data API change its prices in the middle of my project?

> Any data API can reprice, as X and several scraper vendors did. How to spot a change automatically and keep a pay-per-call budget for X or Douyin data safe.

**Short answer: **Yes. Any vendor can change prices, and several have, X among them. On okdata each call is charged the endpoint's price at the moment of the call (X post search is $0.006 today, Douyin search $0.022), the price book has a version number your script can watch, and every response states its exact charge, so a change shows up on the first call after it.

Price changes in data APIs are common enough to plan for. X replaced its $200-a-month Basic plan with [pay-per-use credits](https://opentermsarchive.org/en/memos/x-replaces-its-dollar200-entry-level-api-plan-with-a-pay-per-use-model/) in 2026. Scrapers sold per 1,000 results get repriced too, and their users ask about it in public. On V2EX, developers noticed [API resellers raising prices across the board](https://www.v2ex.com/t/1027802). None of this is unusual. What matters is whether you notice the same day, or at month end.

## What okdata gives you to notice

- **A versioned price book.** `https://okdata.online/prices.json` lists every endpoint's price and carries a `price_book` version. If it changes, something was repriced.
- **The charge on every response.** `meta.billing.amount` is the exact cost of that call: [X post search](/apis/x/posts/search/) at $0.006, [Douyin video search](/apis/douyin/videos/search/) at $0.022.
- **No commitment to unwind.** With a prepaid balance and no plan, you can stop or switch the day prices stop working for you.

There is no price lock for a fixed period. For a long contract-style project, ask hello@okdata.online in writing.

## Make your pipeline notice

```python
import json, os, pathlib, requests
from decimal import Decimal

book = requests.get("https://okdata.online/prices.json", timeout=30).json()
seen = pathlib.Path("price_book.json")
if seen.exists() and json.loads(seen.read_text())["price_book"] != book["price_book"]:
    print("Price book changed: review prices before this run")
seen.write_text(json.dumps({"price_book": book["price_book"]}))

expected = {e["id"]: Decimal(e["price"]) for e in book["endpoints"]}
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
body = requests.get("https://api.okdata.online/v1/x/search/posts", headers=H,
                    params={"query": "your brand", "sort": "latest"}, timeout=60).json()
charged = Decimal(body["meta"]["billing"]["amount"])
if charged > expected["x.posts.search"]:
    raise SystemExit(f"Charged {charged}, expected {expected['x.posts.search']}: stopping")
```

## Protect the budget itself

- **Prefer short commitments.** Annual prepayment buys a discount but makes a reprice painful. Pay-per-call with a modest balance limits exposure to what is already loaded.
- **Keep the vendor behind one function.** If your code calls `search_posts()` and not a vendor's URL directly, switching costs an afternoon instead of a rewrite.
- **Budget with headroom.** Price the plan at today's rates, then add 20 to 30 percent for re-runs and repricing.
- **Re-estimate before big pulls.** A two-minute check against the price book before a 50,000-call backfill is cheap insurance.

Current prices and the rules for what is never charged are on the [pricing page](/pricing/).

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
- [If my agent retries a tool call after a timeout, will I be charged twice?](https://okdata.online/answers/agent-retry-charged-twice/)
- [How do I give a LangChain or LangGraph agent social media data tools?](https://okdata.online/answers/langchain-mcp-social-data-tools/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [X (Twitter) data APIs: official pay-per-use, scraping or a third-party API (2026)](https://okdata.online/compare/x-twitter-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://www.v2ex.com/t/1027802

Updated 2026-11-12
