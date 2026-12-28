# Dianping Must-Eat List cities API

> The cities, at home and abroad, that have a Dianping Must-Eat List in one year, in one answer: the city ID to pass as city_id to dianping.list.must_eat_shops and the name; ext has the pinyin, how many restaurants made the list and whether the city is new or hot on it. For 2025 there are only the cities and their restaurant counts: dianping.list.must_eat_shops has no 2025 list.

Canonical page: https://okdata.online/apis/dianping/must_eat/cities/list/

- **Endpoint**: `GET /v1/dianping/list/must_eat_cities`
- **ID**: `dianping.list.must_eat_cities`
- **Price**: $0.007 per call · about 264 results per page
- **Returns**: a page of about 264 results (`data.items`, SearchFilter objects)
- **Status**: preview
- **Good for**: Trend research

## Price

One call costs $0.007 and returns one page of about 264 results. Collecting 1,000 results takes about 4 calls, $0.028 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `year` | string: 2026 / 2025 / 2024 / 2022 / 2021 | no |  | Which year's list; this year's when left out. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [SearchFilter](https://okdata.online/docs/objects/search_filter/).

| Field | Type | Description |
|---|---|---|
| `id` | string | What to pass back: in the filters parameter, or in the parameter the endpoint names (such as city_id). |
| `label` | string | What the platform shows for it. |
| `group` | string \| null | The group it belongs to. |
| `parent` | string \| null | The option it sits under, such as a city's province. |
| `exclusive` | boolean \| null | Only one option of its group can be given at a time. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl "https://api.okdata.online/v1/dianping/list/must_eat_cities" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/dianping/list/must_eat_cities",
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
const url = new URL('https://api.okdata.online/v1/dianping/list/must_eat_cities');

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
    "capability": "dianping.list.must_eat_cities"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Dianping Must-Eat List cities and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "2",
        "label": "北京",
        "group": "城市",
        "parent": null,
        "exclusive": true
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
    "capability": "dianping.list.must_eat_cities",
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

### How much does the Dianping Must-Eat List cities API cost?

One call costs $0.007 and returns one page of about 264 results. Collecting 1,000 results takes about 4 calls, $0.028 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.007.

### Do I need a Dianping (大众点评) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Dianping (大众点评); nothing is fetched with your own Dianping (大众点评) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Dianping (大众点评) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Dianping (大众点评) endpoints

- [Dianping shop details](https://okdata.online/apis/dianping/shops/get/): $0.007 per call
- [Dianping shop search by name](https://okdata.online/apis/dianping/shops/search/): $0.06 per call · about 5 results per page
- [Dianping review note](https://okdata.online/apis/dianping/notes/get/): $0.035 per call
- [Dianping Must-Eat List](https://okdata.online/apis/dianping/must_eat/shops/list/): $0.06 per call · about 157 results per page
- [Dianping Must-Play List](https://okdata.online/apis/dianping/must_play/places/list/): $0.06 per call · about 101 results per page
- [Dianping Must-Play List cities](https://okdata.online/apis/dianping/must_play/cities/list/): $0.007 per call · about 230 results per page
- [Dianping Must-Stay List](https://okdata.online/apis/dianping/must_stay/hotels/list/): $0.06 per call · about 47 results per page
- [Dianping Must-Stay List cities](https://okdata.online/apis/dianping/must_stay/cities/list/): $0.007 per call · about 33 results per page
- [Dianping hot ranking](https://okdata.online/apis/dianping/rankings/shops/list/): $0.06 per call · about 18 results per page
- [Dianping hot ranking by area](https://okdata.online/apis/dianping/rankings/areas/list/): $0.007 per call · about 10 results per page
