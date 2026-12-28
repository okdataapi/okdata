# Trendyol daily price history API

> One Trendyol product's price day by day up to today, in lira, from the seller Trendyol shows by default: the latest price, the lowest and highest over the period, and each day's price (history), over the last 11, 15 or 31 days, the window behind the lowest-price-in-10, 14 or 30-days label on the product page; ext.change_percent is the change over the period. Coupons and basket discounts are not taken off. Only products selling below their crossed-out price have a history; any other answers not_found.

Canonical page: https://okdata.online/apis/trendyol/products/prices/history/

- **Endpoint**: `GET /v1/trendyol/history/product_prices`
- **ID**: `trendyol.history.product_prices`
- **Price**: $0.035 per call
- **Returns**: one PriceQuote object (`data.item`)
- **Status**: preview
- **Good for**: Product research, Competitor monitoring

## Price

One call costs $0.035 and returns one price_quote. 1,000 lookups cost $35.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | The product's number, the id on Trendyol product rows. Give id or url. (e.g. `33126417`) |
| `url` | string | no |  | The product's Trendyol link (…-p-<number>). (e.g. `https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417`) |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

Give id or url; one of the two is enough. 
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
curl -G "https://api.okdata.online/v1/trendyol/history/product_prices" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=33126417'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/trendyol/history/product_prices",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "33126417"},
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
const url = new URL('https://api.okdata.online/v1/trendyol/history/product_prices');
url.searchParams.set('id', "33126417");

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
    "capability": "trendyol.history.product_prices",
    "id": "33126417"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Trendyol daily price history and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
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
  },
  "warnings": [],
  "meta": {
    "capability": "trendyol.history.product_prices",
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

### How much does the Trendyol daily price history API cost?

One call costs $0.035 and returns one price_quote. 1,000 lookups cost $35.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

### Do I need a Trendyol account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Trendyol; nothing is fetched with your own Trendyol account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Trendyol does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Trendyol endpoints

- [Trendyol product search](https://okdata.online/apis/trendyol/products/search/): $0.022 per call · about 36 products per page
- [Trendyol product details](https://okdata.online/apis/trendyol/products/get/): $0.0025 per call
- [Trendyol sellers of a product](https://okdata.online/apis/trendyol/products/offers/list/): $0.0025 per call · about 30 products per page
- [Trendyol product reviews](https://okdata.online/apis/trendyol/products/reviews/list/): $0.022 per call · about 30 reviews per page
- [Trendyol search filters](https://okdata.online/apis/trendyol/filters/list/): $0.007 per call · about 200 results per page
- [Trendyol store profile](https://okdata.online/apis/trendyol/shops/get/): $0.009 per call
- [Trendyol store products](https://okdata.online/apis/trendyol/shops/products/list/): $0.022 per call · about 36 products per page
- [Trendyol category and brand products](https://okdata.online/apis/trendyol/categories/products/list/): $0.022 per call · about 36 products per page
- [Trendyol trending searches](https://okdata.online/apis/trendyol/keywords/trending/): $0.007 per call · about 10 board entries per page
- [Trendyol bought together](https://okdata.online/apis/trendyol/products/bought_together/list/): $0.009 per call · about 20 products per page
- [Trendyol category top 100](https://okdata.online/apis/trendyol/categories/rankings/list/): $0.009 per call · about 20 products per page
- [Reviews of a Trendyol store's products](https://okdata.online/apis/trendyol/shops/product_reviews/list/): $0.007 per call · about 20 reviews per page
- [Trendyol categories](https://okdata.online/apis/trendyol/categories/list/): $0.007 per call · about 19 results per page
- [Trendyol product questions](https://okdata.online/apis/trendyol/products/questions/list/): $0.012 per call · about 20 results per page
- [Trendyol similar products](https://okdata.online/apis/trendyol/products/related/): $0.009 per call · about 20 products per page
- [Trendyol store service ratings](https://okdata.online/apis/trendyol/shops/reviews/list/): $0.007 per call · about 20 reviews per page
