# iQIYI search suggestions API

> Up to 20 suggestions iQIYI's search box shows for what has been typed, in iQIYI's order. Where one is a show or film, ext has its album ID, link, channel, poster, year, directors and cast; the others are plain search words.

Canonical page: https://okdata.online/apis/iqiyi/keywords/related/

- **Endpoint**: `GET /v1/iqiyi/related/keywords`
- **ID**: `iqiyi.related.keywords`
- **Price**: $0.007 per call · about 20 results per page
- **Returns**: a page of about 20 results (`data.items`, KeywordRelated objects)
- **Status**: preview
- **Good for**: Content research

## Price

One call costs $0.007 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $0.35 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `keyword` | string | yes |  | What someone has typed into the search box: a word, or just its first characters. (e.g. `狂飙`) |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [KeywordRelated](https://okdata.online/docs/objects/keyword_related/).

| Field | Type | Description |
|---|---|---|
| `keyword` | string | The related keyword. |
| `related_to` | string | The keyword asked about. |
| `relation` | string \| null | How it relates: searched together (query), appears together in content (posts), searched before (prior) or after (after), or suggested as you type (suggestion). |
| `rank` | integer \| null | Position among the keywords of the same relation, from 1. |
| `relevance` | number \| null | How closely it is related, 0 to 1. |
| `search_index` | integer \| null | Its search index (the platform's measure, not a count); null where the platform gives none. |
| `composite_index` | integer \| null | Its composite index (the platform's measure of attention, not a count). |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/iqiyi/related/keywords" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'keyword=狂飙'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/iqiyi/related/keywords",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"keyword": "狂飙"},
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
const url = new URL('https://api.okdata.online/v1/iqiyi/related/keywords');
url.searchParams.set('keyword', "狂飙");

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
    "capability": "iqiyi.related.keywords",
    "keyword": "狂飙"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use iQIYI search suggestions and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "keyword": null,
        "related_to": null,
        "relation": null,
        "rank": null,
        "relevance": null,
        "search_index": null,
        "composite_index": null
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
    "capability": "iqiyi.related.keywords",
    "result_status": "complete",
    "billing": {
      "amount": "0.007",
      "currency": "USD",
      "balance_after": "9.993"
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

### How much does the iQIYI search suggestions API cost?

One call costs $0.007 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $0.35 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.007.

### Do I need a iQiyi account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from iQiyi; nothing is fetched with your own iQiyi account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if iQiyi does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More iQiyi endpoints

- [iQiyi video search](https://okdata.online/apis/iqiyi/videos/search/): $0.0035 per call · about 20 videos per page
- [iQIYI International title search](https://okdata.online/apis/iqiyi/titles/search/): $0.0035 per call · about 10 results per page
- [iQIYI video details](https://okdata.online/apis/iqiyi/videos/get/): $0.0035 per call
- [iQIYI hot lists](https://okdata.online/apis/iqiyi/titles/trending/): $0.045 per call · about 20 results per page
- [iQIYI trending searches](https://okdata.online/apis/iqiyi/trends/list/): $0.007 per call · about 20 board entries per page
- [iQIYI catalog by category](https://okdata.online/apis/iqiyi/titles/list/): $0.095 per call · about 48 results per page
- [iQIYI episodes of a show](https://okdata.online/apis/iqiyi/titles/episodes/list/): $0.0035 per call · about 50 posts per page
