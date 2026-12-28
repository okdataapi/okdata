# Plate-number traffic restrictions in a Chinese city API

> Plate-number traffic restrictions in a Chinese city on a day (today unless date is given), a rule a row: whether restrictions apply, the plate end digits kept off the roads (such as 1和6), which plate character counts, the hours, the zone and the rule in full, in the city's words. About 60 cities are on file, among them Beijing, Tianjin, Chengdu, Hangzhou, Wuhan, Xi'an and many in Hebei and Henan; any other city answers an error saying so.

Canonical page: https://okdata.online/apis/all/traffic_restrictions/list/

- **Endpoint**: `GET /v1/all/list/traffic_restrictions`
- **ID**: `all.list.traffic_restrictions`
- **Price**: $0.007 per call · about 10 results per page
- **Returns**: a page of about 10 results (`data.items`, TrafficRestriction objects)
- **Status**: preview
- **Good for**: Content research

## Price

One call costs $0.007 and returns one page of about 10 results. Collecting 1,000 results takes about 100 calls, $0.70 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `city` | string | yes |  | The city: its name (北京) or its 6-digit administrative code (110100). (e.g. `北京`) |
| `date` | string | no |  | The day, YYYY-MM-DD; today when left out. (e.g. `2026-12-23`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [TrafficRestriction](https://okdata.online/docs/objects/traffic_restriction/).

| Field | Type | Description |
|---|---|---|
| `city` | string | The city, as the source names it. |
| `city_code` | string | The city's 6-digit administrative code. |
| `date` | string | The day, YYYY-MM-DD in China time. |
| `weekday` | string \| null | The weekday, in Chinese (星期二). |
| `vehicle_type` | string \| null | Which vehicles the rule is for, in the city's words (通用 for all). |
| `restricted` | boolean \| null | Whether plate-number restrictions apply that day; false when the city says 不限行. |
| `plates` | string \| null | The plate end digits kept off the roads that day, as the city puts it (1和6); null when nothing is restricted. |
| `plate_rule` | string \| null | Which character of the plate counts, in the city's words. |
| `hours` | string[] \| null | When the restriction applies, as the city gives the hours (07:00-20:00), with the city's label in front where it gives one. |
| `zone` | string \| null | Where it applies, in the city's words. |
| `rule` | string \| null | The rule in full, in the city's words. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/all/list/traffic_restrictions" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'city=北京'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/all/list/traffic_restrictions",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"city": "北京"},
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
const url = new URL('https://api.okdata.online/v1/all/list/traffic_restrictions');
url.searchParams.set('city', "北京");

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
    "capability": "all.list.traffic_restrictions",
    "city": "北京"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Plate-number traffic restrictions in a Chinese city and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "city": "北京",
        "city_code": "110100",
        "date": "2026-12-22",
        "weekday": "星期二",
        "vehicle_type": "通用",
        "restricted": true,
        "plates": "1和6",
        "plate_rule": "车牌号码最后一位数字，尾号为字母的按0号处理",
        "hours": [
          "07:00-20:00"
        ],
        "zone": "五环路（不含）以内道路",
        "rule": "本市号牌尾号限行;外地号牌工作日(07:00-09:00、17:00-20:00)全部限行，禁止载客汽车进入五环路（含）以内道路行驶，其他限行时间内尾号限行;法定上班的周六周日不限行。"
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
    "capability": "all.list.traffic_restrictions",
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

### How much does the Plate-number traffic restrictions in a Chinese city API cost?

One call costs $0.007 and returns one page of about 10 results. Collecting 1,000 results takes about 100 calls, $0.70 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.007.

### Do I need a All platforms account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from All platforms; nothing is fetched with your own All platforms account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if All platforms does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More All platforms endpoints

- [Banned-word check for Chinese post copy](https://okdata.online/apis/all/texts/check/): $0.028 per call
- [All hot lists in one call](https://okdata.online/apis/all/trends/list/): $0.035 per call · about 400 board entries per page
- [Weather now in a Chinese city](https://okdata.online/apis/all/weather/get/): $0.0025 per call
- [7-day weather forecast for a Chinese city](https://okdata.online/apis/all/weather/forecast/): $0.0025 per call · about 7 results per page
- [Hourly weather for a Chinese city](https://okdata.online/apis/all/weather/hourly/): $0.0025 per call · about 25 results per page
- [Shanghai Gold Exchange prices](https://okdata.online/apis/all/gold/prices/): $0.0025 per call · about 11 results per page
- [Crude oil price: WTI or Brent](https://okdata.online/apis/all/crude_oil/get/): $0.0025 per call
- [A Chinese bank's exchange rates](https://okdata.online/apis/all/exchange_rates/list/): $0.0025 per call · about 50 results per page
- [Product by barcode](https://okdata.online/apis/all/barcodes/get/): $0.007 per call
- [Search posts across Chinese platforms](https://okdata.online/apis/all/posts/search/): $0.06 per call · about 10 posts per page
