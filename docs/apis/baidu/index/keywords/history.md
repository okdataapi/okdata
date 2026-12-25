# Baidu Index: keyword search index API

> A keyword's Baidu search index on one day (China time), for the whole country, a province or a city, and for PC, mobile or both. One day a call; call once per day for a series. An index is Baidu's score, not a count.

Canonical page: https://okdata.online/apis/baidu/index/keywords/history/

- **Endpoint**: `GET /v1/baidu/index/keywords/history`
- **ID**: `baidu.index.keywords.history`
- **Price**: $0.075 per call
- **Returns**: one KeywordHistory object (`data.item`)
- **Status**: preview
- **Good for**: Trend research

## Price

One call costs $0.075 and returns one keyword_history. 1,000 lookups cost $75.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `keyword` | string | yes |  | One keyword, up to 20 characters. (e.g. `露营`) |
| `date` | string | yes |  | The day, as YYYY-MM-DD in China time; a past day. (e.g. `2026-12-01`) |
| `region` | string | no |  | A province or city in Chinese, e.g. 广东 or 深圳; the whole country when left out. (e.g. `广东`) |
| `device` | string: all / pc / mobile | no | `all` | Which searches: all (the default), PC or mobile. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [KeywordHistory](https://okdata.online/docs/objects/keyword_history/).

| Field | Type | Description |
|---|---|---|
| `keyword` | string | The keyword. |
| `points` | KeywordPoint[] | One entry a period, oldest first: a day on the Chinese platforms' indexes; a day or a week on Google Trends, by the window asked. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/baidu/index/keywords/history" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'keyword=露营' \
  --data-urlencode 'date=2026-12-01'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/baidu/index/keywords/history",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"keyword": "露营", "date": "2026-12-01"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row)
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/baidu/index/keywords/history');
url.searchParams.set('keyword', "露营");
url.searchParams.set('date', "2026-12-01");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row);
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "baidu.index.keywords.history",
    "keyword": "露营",
    "date": "2026-12-01"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Baidu Index: keyword search index and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "keyword": null,
      "points": [
        {
          "date": null,
          "search_index": null,
          "composite_index": null,
          "notes": null,
          "impressions": null,
          "views": null,
          "engagements": null
        }
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "baidu.index.keywords.history",
    "result_status": "complete",
    "billing": {
      "amount": "0.075",
      "currency": "USD",
      "balance_after": "9.925"
    },
    "unavailable": {},
    "cached": false,
    "replayed": false,
    "fetched_at": "2026-11-11T08:00:00Z"
  }
}
```

## Errors

Errors share one shape: code, request_id, message and message_zh (a fixed sentence per code), charged, retry, retry_after_seconds, param and docs_url, with the specifics in problems. An error from a call that reached the platform (not found, a failure or a timeout on the platform's side) is charged once at this endpoint's price, with charged: true and amount; errors before that, such as bad parameters, are not charged; not_found here costs at least $0.075. Only settlement_unknown is unknown until looked up. The full table: https://okdata.online/docs/errors/

## Questions

### How much does the Baidu Index: keyword search index API cost?

One call costs $0.075 and returns one keyword_history. 1,000 lookups cost $75.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a Baidu account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Baidu; nothing is fetched with your own Baidu account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Baidu does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Baidu endpoints

- [Baidu Tieba hot list](https://okdata.online/apis/baidu/tieba/trends/list/): $0.035 per call · about 30 board entries per page
- [Baidu index count for a domain](https://okdata.online/apis/baidu/get/site_index/): $0.005 per call
- [Baidu hot search](https://okdata.online/apis/baidu/trends/list/): $0.0025 per call · about 50 board entries per page
- [Baidu Maps place search](https://okdata.online/apis/baidu/maps/places/search/): $0.012 per call · about 10 results per page
- [Baidu Maps place details](https://okdata.online/apis/baidu/maps/places/get/): $0.022 per call
