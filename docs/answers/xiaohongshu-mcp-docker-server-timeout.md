Canonical page: https://okdata.online/answers/xiaohongshu-mcp-docker-server-timeout/

# How do I run a Xiaohongshu MCP on a cloud server without a browser?

> Self-hosted Xiaohongshu MCP in Docker keeps timing out? Serve Xiaohongshu search to your agent from any server or serverless function, no Chrome or cookies. Costs, code.

**Short answer: **Point the agent at a hosted MCP server instead of running Chrome in your container: okdata at https://api.okdata.online/mcp takes an API key in a header and returns Xiaohongshu results as JSON, so the server needs no browser, no display and no login. A search page costs $0.045 and a full note $0.045, empty or failed answers from the platform included.

Take the browser out of the picture. Self-hosted Xiaohongshu MCP servers run a full Chrome inside the container, logged into your account, and that is where cloud deployments go wrong: searches that hang until a 60-second deadline, containers that shut down when idle, a login that has to be redone by QR code, and a datacenter IP that Xiaohongshu treats with more suspicion than a home connection. The project's issue tracker has reports of exactly these. With a hosted server, your machine makes one HTTPS request and gets JSON back. That runs fine on a 1 GB VPS, a cron job in GitHub Actions or a serverless function.

## Two ways to wire it

- **Your agent speaks MCP.** Add `https://api.okdata.online/mcp` as a remote server with an `Authorization: Bearer` header. The agent gets `find`, `describe`, `call`, `read_more` and `account`, and can reach every platform, not only Xiaohongshu. Client configs are on the [MCP page](/mcp/).
- **A scheduled job, no agent.** Call the HTTP endpoints directly: [Xiaohongshu note search](/apis/xiaohongshu/notes/search/) and [note detail](/apis/xiaohongshu/notes/get/). The script below is what you would put in cron.

```python
import os, time, uuid, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def search(query, sort="latest", tries=3):
    key = str(uuid.uuid4())  # same key on every retry: a finished call is never billed twice
    for _ in range(tries):
        r = requests.get(API + "/v1/xiaohongshu/search/notes",
                         headers={**H, "Idempotency-Key": key},
                         params={"query": query, "sort": sort,
                                 "fields": "id,url,title,metrics.likes,published_at"},
                         timeout=90)
        body = r.json()
        if body["code"] == "ok":
            return body["data"]["items"]
        if body["retry"] in ("yes", "same_key"):
            time.sleep(body.get("retry_after_seconds") or 5)
            continue
        raise RuntimeError(f"{body['code']}: {body['message']}")
    raise RuntimeError("gave up")

for note in search("露营装备"):
    print(note["metrics"]["likes"], note["title"], note["url"])
```

## What it costs to run on a schedule

| Job | Calls | Cost |
|---|---|---|
| 20 keywords, first page, once a day | 20 a day | $0.90 a day |
| Same job for 30 days | 600 | $27.00 |
| Plus full text of 10 new notes a day for 30 days | 300 | $13.50 |

There is nothing to pay for the server beyond what you already run, since it only waits on HTTP.

## Gotchas

- Set your HTTP timeout to 60 seconds or more. Most calls are quicker, but a slow platform response should not be cut off on your side.
- A timeout comes back as `timeout`. If the call reached the platform it is charged once, and the body says `charged: true` with the `amount`. Resend with the same `Idempotency-Key` and you get the stored result if there is one; otherwise it runs again as a new call, charged if it reaches the platform. The [errors page](/docs/errors/) lists every code.
- Watch `X-RateLimit-Remaining` if you run many keywords in parallel; a `rate_limited` reply says how many seconds to wait.
- Xiaohongshu hides view counts, so `metrics.views` is always null.

## When to keep the self-hosted MCP

If your agent has to publish notes or reply to comments as your account, the browser-based server is still the tool, and a machine on a home connection tends to behave better than a datacenter VM. Keep it for writing and move reading to an API key. For one-off research by hand, the Xiaohongshu app is still the cheapest way to look.

## Endpoints used

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Xiaohongshu note detail](https://okdata.online/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`: $0.045 per call

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How can a university outside China see what Chinese students say about it on Xiaohongshu (RedNote) and Zhihu?](https://okdata.online/answers/chinese-students-university-xiaohongshu-zhihu/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [How much does a Xiaohongshu (RedNote) note search API cost, per 1,000 notes and comments?](https://okdata.online/answers/xiaohongshu-note-search-api-price/)
- [Xiaohongshu returns error 300011 (account abnormal). How do I keep collecting notes?](https://okdata.online/answers/xiaohongshu-300011-account-abnormal/)
- [Is there a Xiaohongshu MCP server that doesn't need a QR code login?](https://okdata.online/answers/xiaohongshu-mcp-qr-login-expires/)
- [How do I export RedNote (Xiaohongshu) search results to Excel?](https://okdata.online/answers/xiaohongshu-search-export-excel/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/xpzouying/xiaohongshu-mcp/issues/515
- https://github.com/xpzouying/xiaohongshu-mcp/issues/836
- https://github.com/xpzouying/xiaohongshu-mcp/issues/874

Updated 2026-11-12
