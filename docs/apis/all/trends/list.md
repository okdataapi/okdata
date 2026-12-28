# All hot lists in one call API

> The hot lists of Weibo, Zhihu, Baidu, Toutiao, Douyin, Bilibili, Xiaohongshu and Kuaishou in one call: rank, entry, heat and link, each marked with its platform. Ask for some platforms only, and cap how many entries each gives.

Canonical page: https://okdata.online/apis/all/trends/list/

- **Endpoint**: `GET /v1/all/trends/list`
- **ID**: `all.trends.list`
- **Price**: $0.035 per call · about 400 board entries per page
- **Returns**: a page of about 400 board entries (`data.items`, Trend objects)
- **Status**: preview
- **Good for**: Trend research

## Price

One call costs $0.035 and returns one page of about 400 board entries. Collecting 1,000 board entries takes about 3 calls, $0.105 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `platforms` | string | no |  | Comma-separated platforms to include, any of weibo, zhihu, baidu, toutiao, douyin, bilibili, xiaohongshu, kuaishou; all of them when left out. (e.g. `weibo,zhihu,douyin`) |
| `limit` | integer | no | `10` | Entries per platform, from its top (1 to 50; 10 by default). (e.g. `10`) |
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
curl "https://api.okdata.online/v1/all/trends/list" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/all/trends/list",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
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
const url = new URL('https://api.okdata.online/v1/all/trends/list');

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
    "capability": "all.trends.list"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use All hot lists in one call and show me the top ten right now.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "rank": 1,
        "name": "#初雪#",
        "heat": 1203423,
        "url": "https://s.weibo.com/weibo?q=%23%E5%88%9D%E9%9B%AA%23",
        "platform": "weibo"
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
    "capability": "all.trends.list",
    "result_status": "complete",
    "billing": {
      "amount": "0.035",
      "currency": "USD",
      "balance_after": "9.965"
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

### How much does the All hot lists in one call API cost?

One call costs $0.035 and returns one page of about 400 board entries. Collecting 1,000 board entries takes about 3 calls, $0.105 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.035.

### Do I need a All platforms account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from All platforms; nothing is fetched with your own All platforms account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if All platforms does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More All platforms endpoints

- [Banned-word check for Chinese post copy](https://okdata.online/apis/all/texts/check/): $0.028 per call
- [Weather now in a Chinese city](https://okdata.online/apis/all/weather/get/): $0.0025 per call
- [7-day weather forecast for a Chinese city](https://okdata.online/apis/all/weather/forecast/): $0.0025 per call · about 7 results per page
- [Hourly weather for a Chinese city](https://okdata.online/apis/all/weather/hourly/): $0.0025 per call · about 25 results per page
- [Shanghai Gold Exchange prices](https://okdata.online/apis/all/gold/prices/): $0.0025 per call · about 11 results per page
- [Crude oil price: WTI or Brent](https://okdata.online/apis/all/crude_oil/get/): $0.0025 per call
- [A Chinese bank's exchange rates](https://okdata.online/apis/all/exchange_rates/list/): $0.0025 per call · about 50 results per page
- [Product by barcode](https://okdata.online/apis/all/barcodes/get/): $0.007 per call
- [Plate-number traffic restrictions in a Chinese city](https://okdata.online/apis/all/traffic_restrictions/list/): $0.007 per call · about 10 results per page
- [Search posts across Chinese platforms](https://okdata.online/apis/all/posts/search/): $0.06 per call · about 10 posts per page
