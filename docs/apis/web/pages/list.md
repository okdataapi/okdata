# Several web pages as Markdown API

> Up to 20 public web pages read fresh in one call, each turned into Markdown: its address, title, description (ext.description), text and, after a redirect, the address it ended at (ext.final_url). The answer holds up to 200,000 characters of text in all: short pages are kept whole and long ones share the rest (ext.truncated when a page was cut). A page that cannot be read (an error page, or one behind a login) is left out, and the others are not affected.

Canonical page: https://okdata.online/apis/web/pages/list/

- **Endpoint**: `GET /v1/web/list/pages`
- **ID**: `web.list.pages`
- **Price**: $0.005 per call · about 20 posts per page
- **Returns**: a page of about 20 posts (`data.items`, Post objects)
- **Status**: preview
- **Good for**: Content research

## Price

One call costs $0.005 and returns one page of about 20 posts. Collecting 1,000 posts takes about 50 calls, $0.25 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `ids` | string[] | yes |  | The pages' addresses, 1 to 20, http or https: a JSON list in a POST, or comma-separated in a GET for addresses without commas. An address given twice is read once. (e.g. `https://docs.python.org/3/library/asyncio.html,https://peps.python.org/pep-0008/`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Post](https://okdata.online/docs/objects/post/).

| Field | Type | Description |
|---|---|---|
| `id` | string | Post ID on the platform. |
| `url` | string | Link to the post. |
| `type` | string | What kind of post it is. |
| `title` | string \| null | Title, where the platform has one (videos, notes, articles). |
| `text` | string | Caption, body or description as plain text; articles come as Markdown. |
| `lang` | string \| null | Language code, as reported or detected. |
| `published_at` | string \| null | When it was published, ISO 8601 in UTC; null only where the platform gives no time (wechat_mp.articles.metrics, wechat_channels.videos.metrics, youtube.channels.videos.list with type=short) or left it out of an answer (youtube.videos.get now and then), then listed in meta.unavailable. Never an empty string. |
| `author` | AccountRef | Who posted it. |
| `metrics` | Metrics | Counts at fetch time; a count the platform hides is null. |
| `images` | string[] \| null | Image URLs for image posts and notes. |
| `hashtags` | string[] \| null | Hashtags or topics, without the # sign. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/web/list/pages" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'ids=https://docs.python.org/3/library/asyncio.html,https://peps.python.org/pep-0008/'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/web/list/pages",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"ids": ["https://docs.python.org/3/library/asyncio.html","https://peps.python.org/pep-0008/"]},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["id"], row["metrics"]["likes"], row["text"][:60])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/web/list/pages');
url.searchParams.set('ids', "https://docs.python.org/3/library/asyncio.html,https://peps.python.org/pep-0008/");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.id, row.metrics.likes, row.text.slice(0, 60));
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "web.list.pages",
    "ids": [
      "https://docs.python.org/3/library/asyncio.html",
      "https://peps.python.org/pep-0008/"
    ]
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Several web pages as Markdown and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "https://docs.python.org/3/library/asyncio.html",
        "url": "https://docs.python.org/3/library/asyncio.html",
        "type": "article",
        "title": "asyncio — Asynchronous I/O",
        "text": "# asyncio — Asynchronous I/O\n\nasyncio is a library to write concurrent code using the async/await syntax.",
        "lang": null,
        "published_at": "2026-11-02T09:30:00Z",
        "author": {
          "id": "",
          "username": null,
          "name": null,
          "avatar_url": null,
          "followers": null,
          "verified": null
        },
        "metrics": {
          "views": null,
          "likes": null,
          "comments": null,
          "shares": null,
          "favorites": null,
          "reposts": null
        },
        "images": null,
        "hashtags": null
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "web.list.pages",
    "result_status": "complete",
    "billing": {
      "amount": "0.005",
      "currency": "USD",
      "balance_after": "9.995"
    },
    "unavailable": {
      "metrics.views": "platform",
      "metrics.likes": "platform",
      "metrics.comments": "platform",
      "metrics.shares": "platform",
      "metrics.favorites": "platform",
      "metrics.reposts": "platform"
    },
    "cached": false,
    "replayed": false,
    "fetched_at": "2026-11-11T08:00:00Z"
  }
}
```

## Errors

Errors share one shape: code, request_id, message and message_zh (a fixed sentence per code), charged, retry, retry_after_seconds, param and docs_url, with the specifics in problems. An error from a call that reached the platform (not found, a failure or a timeout on the platform's side) is charged once at this endpoint's price, with charged: true and amount; errors before that, such as bad parameters, are not charged. Only settlement_unknown is unknown until looked up. The full table: https://okdata.online/docs/errors/

## Questions

### How much does the Several web pages as Markdown API cost?

One call costs $0.005 and returns one page of about 20 posts. Collecting 1,000 posts takes about 50 calls, $0.25 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.005.

### Do I need a Web pages account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Web pages; nothing is fetched with your own Web pages account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Web pages does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Web pages endpoints

- [Web page as Markdown](https://okdata.online/apis/web/pages/markdown/get/): $0.005 per call
- [Web page HTML](https://okdata.online/apis/web/pages/html/get/): $0.005 per call
- [Website crawl as Markdown](https://okdata.online/apis/web/sites/pages/list/): $0.005 per call · about 10 posts per page
