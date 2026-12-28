Canonical page: https://okdata.online/answers/social-data-api-reliability-failover/

# What happens to a social data API when the platform changes or an endpoint breaks?

> How a social data API should behave when Douyin, X or YouTube changes or an endpoint breaks: retries, failure billing, status, stable fields, vendor questions.

**Short answer: **A good one absorbs the break so your code does not change: it retries on its side first, returns a clear, retryable error when that still fails, and keeps the same fields. On okdata, our retries behind one call do not multiply its price: a call that reached the platform is charged once at the normal price even when it fails, such as $0.006 for X search, and a retry is a new call at that price.

Platforms change constantly. Douyin rotates request signatures, endpoints get [retired without notice](https://github.com/jackwener/OpenCLI/issues/2197), and open-source tools stop working until someone fixes them. A paid data API does not make that go away. What you are paying for is someone else handling it, and the useful question for any vendor is what you see while they do.

## What okdata does when something breaks

- **Automatic retries.** A platform error, overload or timeout is retried on our side before you see anything.
- **Failures billed once.** If it still fails, you get `fetch_failed` (502) or `busy` (503) with `retry: "yes"`. A call that reached the platform is charged once at the endpoint's price, however many times we retried, and the error body says `charged: true` with the `amount`. A [Douyin search](/apis/douyin/videos/search/) that fails costs $0.022, and the retry is a new call at the same price.
- **The same fields.** Every platform maps onto the same objects. A field we cannot fill right now is null, and `meta.unavailable` says why, so your parser does not break.
- **Visible status.** `GET https://api.okdata.online/v1/catalog/status` needs no key. It says which endpoints are paused or degraded (at least half of their recent calls failed at the platform), lists incidents with a note on billing, and gives the share of calls served over the last 30 days; the same is on the [status page](/status/).

One limit: page cursors expire. If something breaks mid-listing, the next page may fail too; wait and retry, or start the listing again.

## A job that rides out an outage

```python
import os, time, requests

H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

status = requests.get("https://api.okdata.online/v1/catalog/status", timeout=30).json()["data"]
state = status["live"]["status"].get("x.posts.search")
if state == "paused":
    raise SystemExit("X search is paused right now; try later")
if state == "degraded":
    print("X search is degraded: expect retries")

def call(path, **params):
    for attempt in range(5):
        body = requests.get(f"https://api.okdata.online{path}", headers=H, params=params, timeout=90).json()
        if body["code"] == "ok":
            return body
        if body.get("retry") != "yes":          # not_found, invalid_params: stop
            raise RuntimeError(f"{body['code']}: {body['message']}")
        time.sleep(body.get("retry_after_seconds") or 2 ** attempt * 5)
    raise RuntimeError("still failing; check the status page")

posts = call("/v1/x/search/posts", query="your brand", sort="latest")
```

## What to ask any vendor

1. When a platform changes, how long are you usually down, and how do I find out?
2. Am I charged for calls that fail during an outage?
3. Do you retry failed calls for me, and do I pay for those retries?
4. Do field names stay the same after you fix an endpoint?

Endpoints such as [X post search](/apis/x/posts/search/) and [YouTube video comments](/apis/youtube/videos/comments/list/) sit behind the same rules. The full error table, with which codes are charged and which are worth retrying, is on the [errors page](/docs/errors/).

## Endpoints used

- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page
- [X post search](https://okdata.online/apis/x/posts/search/) `x.posts.search`: $0.006 per call · about 20 posts per page
- [YouTube video comments](https://okdata.online/apis/youtube/videos/comments/list/) `youtube.videos.comments.list`: $0.0025 per call · about 20 comments per page

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [How to search X (Twitter) posts by keyword and export them](https://okdata.online/guides/x-search-posts-by-keyword/)
- [How to export YouTube comments for every video on a topic](https://okdata.online/guides/youtube-comments-export/)
- [Should I use a platform's official API or a third-party social data API?](https://okdata.online/answers/official-api-vs-third-party-social-data/)
- [What does it cost to pull 1,000 posts from X, TikTok, Weibo or Xiaohongshu through an API?](https://okdata.online/answers/social-media-posts-cost-per-1000/)
- [If my agent retries a tool call after a timeout, will I be charged twice?](https://okdata.online/answers/agent-retry-charged-twice/)
- [Can a pay-per-call data API change its prices in the middle of my project?](https://okdata.online/answers/data-api-price-changes/)
- [Is it legal to scrape public social media data?](https://okdata.online/answers/is-scraping-public-social-media-data-legal/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [X (Twitter) data APIs: official pay-per-use, scraping or a third-party API (2026)](https://okdata.online/compare/x-twitter-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/jackwener/OpenCLI/issues/2197

Updated 2026-12-01
