# Zhuanzhuan trade-in market API

> Trade-in prices across the models of one category on Zhuanzhuan, most sought-after first, 20 a page: model ID and name, the reference price in yuan (price, the weighted average of the last four full weeks of trade-ins) and the daily price over about a week (history); ext has the latest day's average (latest_price, for the day in data_date), the price and heat changes (0.02 is up 2%), the heat index, when the latest trade-in closed and the picture. Phones when no category is given; filter by brand. Categories without a trade-in market, cameras among them, answer an empty list.

Canonical page: https://okdata.online/apis/zhuanzhuan/trade_in/market/list/

- **Endpoint**: `GET /v1/zhuanzhuan/list/trade_in_market`
- **ID**: `zhuanzhuan.list.trade_in_market`
- **Price**: $0.06 per call · about 20 results per page
- **Returns**: a page of about 20 results (`data.items`, PriceQuote objects)
- **Status**: preview
- **Good for**: Product research, Trend research

## Price

One call costs $0.06 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $3.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `category_id` | string | no |  | A category ID, such as 101 for phones (the default), 119 for tablets or 1100000016 for laptops. (e.g. `101`) |
| `brand` | string | no |  | Only one brand, by its ID, such as 10530 for Apple (the ext.brand_id of zhuanzhuan.list.trade_in_prices); every brand when left out. (e.g. `10530`) |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [PriceQuote](https://okdata.online/docs/objects/price_quote/).

| Field | Type | Description |
|---|---|---|
| `id` | string | What is priced: the model's ID (give it to the model endpoints), or gold. |
| `name` | string | Its name as the marketplace shows it. |
| `type` | string | deal: what it sold for; listing: what it is on sale for; trade_in: what the marketplace pays for it. |
| `currency` | string \| null | ISO 4217 currency code. |
| `unit` | string | What one price is for: an item, or a gram (gold). |
| `price` | number \| null | The latest price: the series' latest point, or the quote itself; for a model's trade-in, the most it pays, or on a quote and the trade-in market its reference price (the last four weeks' trade-ins, weighted). |
| `price_min` | number \| null | The lowest price over the period the series covers, where given. |
| `price_max` | number \| null | The highest price over the period the series covers, where given. |
| `quoted_at` | string \| null | When the price was quoted, ISO 8601 in UTC, where given. |
| `history` | QuotePoint[] | The price over time, oldest first: weekly for a model, daily for gold and on the trade-in market; empty where none is given. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl "https://api.okdata.online/v1/zhuanzhuan/list/trade_in_market" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/zhuanzhuan/list/trade_in_market",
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
const url = new URL('https://api.okdata.online/v1/zhuanzhuan/list/trade_in_market');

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
    "capability": "zhuanzhuan.list.trade_in_market"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Zhuanzhuan trade-in market and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "129387",
        "name": "iPhone 15",
        "type": "deal",
        "currency": "CNY",
        "unit": "item",
        "price": 2539,
        "price_min": 1200,
        "price_max": 6600,
        "quoted_at": null,
        "history": [
          {
            "date": "2026-12-14",
            "price": 2563,
            "price_min": 1935,
            "price_max": 5356
          }
        ]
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
    "capability": "zhuanzhuan.list.trade_in_market",
    "result_status": "complete",
    "billing": {
      "amount": "0.06",
      "currency": "USD",
      "balance_after": "9.94"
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

### How much does the Zhuanzhuan trade-in market API cost?

One call costs $0.06 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $3.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.06.

### Do I need a Zhuanzhuan (转转) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Zhuanzhuan (转转); nothing is fetched with your own Zhuanzhuan (转转) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Zhuanzhuan (转转) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Zhuanzhuan (转转) endpoints

- [Zhuanzhuan inspected listing search](https://okdata.online/apis/zhuanzhuan/products/search/): $0.06 per call · about 16 products per page
- [Zhuanzhuan listing and inspection report](https://okdata.online/apis/zhuanzhuan/products/get/): $0.035 per call
- [Zhuanzhuan seller](https://okdata.online/apis/zhuanzhuan/sellers/get/): $0.012 per call
- [Zhuanzhuan seller listings](https://okdata.online/apis/zhuanzhuan/sellers/products/list/): $0.06 per call · about 16 products per page
- [Zhuanzhuan trade-in model search](https://okdata.online/apis/zhuanzhuan/models/search/): $0.06 per call · about 50 results per page
- [Zhuanzhuan model resale prices](https://okdata.online/apis/zhuanzhuan/models/prices/history/): $0.035 per call · about 2 results per page
- [Zhuanzhuan model buyer reviews](https://okdata.online/apis/zhuanzhuan/models/reviews/list/): $0.035 per call · about 23 reviews per page
- [Zhuanzhuan gold trade-in price](https://okdata.online/apis/zhuanzhuan/gold/price/get/): $0.035 per call
- [Zhuanzhuan search hot words](https://okdata.online/apis/zhuanzhuan/trends/list/): $0.007 per call · about 20 board entries per page
- [Zhuanzhuan model purchases](https://okdata.online/apis/zhuanzhuan/models/deals/list/): $0.06 per call · about 40 results per page
- [Zhuanzhuan model inspection records](https://okdata.online/apis/zhuanzhuan/models/inspections/list/): $0.06 per call · about 40 results per page
- [Zhuanzhuan completed trade-ins](https://okdata.online/apis/zhuanzhuan/trade_in/deals/list/): $0.06 per call · about 10 results per page
- [Zhuanzhuan trade-in price table](https://okdata.online/apis/zhuanzhuan/trade_in/prices/list/): $0.06 per call · about 4000 results per page
- [Zhuanzhuan model trade-in quote](https://okdata.online/apis/zhuanzhuan/trade_in/quote/get/): $0.035 per call
- [Zhuanzhuan hot trade-in models](https://okdata.online/apis/zhuanzhuan/trade_in/models/trending/): $0.06 per call · about 10 results per page
- [Zhuanzhuan faults that lower trade-in prices](https://okdata.online/apis/zhuanzhuan/trade_in/defects/list/): $0.06 per call · about 8 results per page
- [Zhuanzhuan best-selling models](https://okdata.online/apis/zhuanzhuan/bestsellers/list/): $0.06 per call · about 20 results per page
- [Zhuanzhuan new arrivals](https://okdata.online/apis/zhuanzhuan/products/new/list/): $0.06 per call · about 10 products per page
- [Zhuanzhuan same model on sale](https://okdata.online/apis/zhuanzhuan/products/offers/list/): $0.06 per call · about 10 products per page
- [Zhuanzhuan categories, brands and models](https://okdata.online/apis/zhuanzhuan/categories/list/): $0.007 per call · about 100 results per page
