# Google Play search suggestions API

> The searches Google Play suggests as someone types, about 5 in the store's order, for apps (the default) or books, each with its Google Play search link. For keyword research (ASO).

Canonical page: https://okdata.online/apis/google_play/suggestions/list/

- **Endpoint**: `GET /v1/google_play/list/search_suggestions`
- **ID**: `google_play.list.search_suggestions`
- **Price**: $0.016 per call · about 5 board entries per page
- **Returns**: a page of about 5 board entries (`data.items`, Trend objects)
- **Status**: preview
- **Good for**: Product research, Trend research

## Price

One call costs $0.016 and returns one page of about 5 board entries. Collecting 1,000 board entries takes about 200 calls, $3.20 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | What someone has typed so far, an app name or what it is for. (e.g. `note taking`) |
| `country` | string: us / gb / de / fr / jp / kr / in / br / id / mx / ca / au | no | `us` | The Google Play store, by country: us (the default), gb, de, jp and others. Prices and ratings follow it. |
| `language` | string: en / zh / ja / ko / de / fr / es / pt / id / ru / ar | no | `en` | The language of the store text: en (the default), zh, ja and others. |
| `type` | string: apps / books | no | `apps` | Suggestions for apps and games (the default) or for books. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Trend](https://okdata.online/docs/objects/trend/).

| Field | Type | Description |
|---|---|---|
| `rank` | integer | Position on the board, 1 is the top. |
| `name` | string | The topic or search term. |
| `heat` | number \| null | The heat score the platform shows; scales differ by platform. |
| `url` | string \| null | Link to the topic page, if there is one. |
| `platform` | string | The platform whose list the entry is on, e.g. weibo: what tells entries apart on all.trends.list. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/google_play/list/search_suggestions" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=note taking'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/google_play/list/search_suggestions",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "note taking"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["rank"], row["name"], row["heat"])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/google_play/list/search_suggestions');
url.searchParams.set('query', "note taking");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.rank, row.name, row.heat);
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "google_play.list.search_suggestions",
    "query": "note taking"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Google Play search suggestions and show me the top ten right now.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "rank": 1,
        "name": "first snow",
        "heat": 4821000,
        "url": "https://example.com/trend/first-snow",
        "platform": "google_play"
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
    "capability": "google_play.list.search_suggestions",
    "result_status": "complete",
    "billing": {
      "amount": "0.016",
      "currency": "USD",
      "balance_after": "9.984"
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

### How much does the Google Play search suggestions API cost?

One call costs $0.016 and returns one page of about 5 board entries. Collecting 1,000 board entries takes about 200 calls, $3.20 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.016.

### Do I need a Google Play account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Google Play; nothing is fetched with your own Google Play account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Google Play does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Google Play endpoints

- [Google Play app search](https://okdata.online/apis/google_play/apps/search/): $0.0035 per call · about 20 products per page
- [Google Play app details](https://okdata.online/apis/google_play/apps/get/): $0.0035 per call
- [Google Play reviews](https://okdata.online/apis/google_play/apps/reviews/list/): $0.0035 per call · about 40 reviews per page
- [Google Play top charts](https://okdata.online/apis/google_play/charts/apps/list/): $0.007 per call · about 200 products per page
- [Google Play similar apps](https://okdata.online/apis/google_play/apps/related/): $0.007 per call · about 50 products per page
- [Google Play developer's apps](https://okdata.online/apis/google_play/developers/apps/list/): $0.005 per call · about 50 products per page
- [Google Play data safety](https://okdata.online/apis/google_play/apps/data_safety/get/): $0.007 per call
- [Google Play app permissions](https://okdata.online/apis/google_play/apps/permissions/get/): $0.007 per call
- [Google Play book details](https://okdata.online/apis/google_play/books/get/): $0.007 per call
- [Google Play book reviews](https://okdata.online/apis/google_play/books/reviews/list/): $0.035 per call · about 1000 reviews per page
- [Google Play book categories](https://okdata.online/apis/google_play/books/categories/list/): $0.007 per call · about 70 results per page
- [Google Play books in a category](https://okdata.online/apis/google_play/categories/books/list/): $0.007 per call · about 100 products per page
