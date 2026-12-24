# Crypto news API

> The latest crypto news from 13 outlets in English and Chinese, newest first: headline, link, outlet and time, with the summary in ext.summary and the project it is about in ext.project where known. Up to 50 articles over the pages.

Canonical page: https://okdata.online/apis/crypto/news/list/

- **Endpoint**: `GET /v1/crypto/list/news`
- **ID**: `crypto.list.news`
- **Price**: $0.012 per call · about 20 results per page
- **Returns**: a page of about 20 results (`data.items`, NewsArticle objects)
- **Status**: preview
- **Good for**: Content research, Trend research

## Price

One call costs $0.012 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $0.60 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | no |  | Only articles whose headline or summary names one of these projects, comma-separated: bitcoin,ethereum. (e.g. `bitcoin,ethereum`) |
| `source` | string: coindesk / cointelegraph / theblock / decrypt / dlnews / bitcoincom / coinpedia / ambcrypto / cryptodaily / cryptopotato / odaily / chaincatcher / techflow | no |  | Only one outlet: coindesk, cointelegraph, theblock, decrypt, dlnews, bitcoincom, coinpedia, ambcrypto, cryptodaily, cryptopotato, odaily, chaincatcher or techflow; leave it out for all. |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [NewsArticle](https://okdata.online/docs/objects/news_article/).

| Field | Type | Description |
|---|---|---|
| `rank` | integer | Place in the list, from 1. |
| `title` | string | Headline. |
| `url` | string | The article. |
| `source` | string \| null | The publication's name. |
| `authors` | string[] \| null | Bylines, where Google lists them. |
| `published_at` | string \| null | When it was published, ISO 8601 in UTC. |
| `thumbnail_url` | string \| null | Thumbnail. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl "https://api.okdata.online/v1/crypto/list/news" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/crypto/list/news",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row)
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/crypto/list/news');

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row);
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "crypto.list.news"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Crypto news and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "rank": 1,
        "title": "Bitcoin holds near $45,000 as traders weigh year-end flows",
        "url": "https://example.com/news/bitcoin-year-end-flows",
        "source": "Example Wire",
        "authors": null,
        "published_at": "2026-12-22T06:37:43Z",
        "thumbnail_url": null
      }
    ]
  },
  "page": {
    "next_cursor": "c1.k3Vq9TzR0bYw2LmXe8NdPa",
    "cursor_expires_at": "2026-11-12T08:00:00Z",
    "has_more": true,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "crypto.list.news",
    "result_status": "complete",
    "billing": {
      "amount": "0.012",
      "currency": "USD",
      "balance_after": "9.988"
    },
    "unavailable": {},
    "cached": false,
    "replayed": false,
    "fetched_at": "2026-11-11T08:00:00Z"
  }
}
```

## Errors

Errors share one shape: code, request_id, message and message_zh (a fixed sentence per code), charged, retry, retry_after_seconds, param and docs_url, with the specifics in problems. An error from a call that reached the platform (not found, a failure or a timeout on the platform's side) is charged once at this endpoint's price, with charged: true and amount; errors before that, such as bad parameters, are not charged. Only settlement_unknown is unknown until looked up. The full table: https://okdata.online/docs/errors/

## Questions

### How much does the Crypto news API cost?

One call costs $0.012 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $0.60 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.012.

### Do I need a Crypto account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Crypto; nothing is fetched with your own Crypto account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Crypto does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Crypto endpoints

- [Token price](https://okdata.online/apis/crypto/quotes/get/): $0.0035 per call
- [Token price history](https://okdata.online/apis/crypto/prices/history/): $0.0035 per call · about 30 results per page
- [Token rankings](https://okdata.online/apis/crypto/tokens/trending/): $0.022 per call · about 20 results per page
- [Token supply](https://okdata.online/apis/crypto/supply/get/): $0.022 per call
- [Token exchange listings](https://okdata.online/apis/crypto/listings/get/): $0.022 per call
- [Token supply history](https://okdata.online/apis/crypto/supply/history/): $0.022 per call · about 90 results per page
