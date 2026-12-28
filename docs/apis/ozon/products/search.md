# Ozon product search API

> Products on Ozon (ozon.ru), one of Russia's biggest online marketplaces, by keyword: the first 20 in Ozon's order or the one asked (newest, price or rating), with no further pages. Each has its product ID, title (in Russian, as Ozon shows it), link, photos, the price in rubles that Ozon shows first (the Ozon Card price where there is one), the crossed-out price before the discount (original_price), the rating out of 5 and the number of reviews (both shared by the product's variants, as on Ozon); ext has the discount in percent, how many are left where Ozon shows it (stock) and the labels on the product, such as Распродажа (sale). Russian words find the most; English and brand names work too. ozon.get.product takes the ID for the price without the card, stock, specifications, variants and the seller.

Canonical page: https://okdata.online/apis/ozon/products/search/

- **Endpoint**: `GET /v1/ozon/search/products`
- **ID**: `ozon.search.products`
- **Price**: $0.035 per call · about 20 products per page
- **Returns**: a page of about 20 products (`data.items`, Product objects)
- **Status**: preview
- **Good for**: Product research, Competitor monitoring

## Price

One call costs $0.035 and returns one page of about 20 products. Collecting 1,000 products takes about 50 calls, $1.75 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | Search words, 1 to 120 characters; Russian finds the most, English and brand names work too. (e.g. `кофемашина`) |
| `sort` | string: popular / newest / price_asc / price_desc / rating | no | `popular` | The order: popular (the default, Ozon's own order), newest, price_asc (cheapest first), price_desc (dearest first) or rating (best rated first). |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Product](https://okdata.online/docs/objects/product/).

| Field | Type | Description |
|---|---|---|
| `id` | string | Product ID in the shop. |
| `url` | string | Product page. |
| `title` | string | Product title. |
| `price` | number \| null | Current price (the lowest variant), in the currency given. |
| `original_price` | number \| null | List price before discount, where shown. |
| `currency` | string \| null | ISO 4217 currency code. |
| `sold` | integer \| null | Units sold, as the shop shows it. |
| `rating` | number \| null | Average stars, 0 to 5. |
| `reviews` | integer \| null | Number of reviews. |
| `images` | string[] \| null | Product image URLs. |
| `shop` | ShopRef | Who sells it. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/ozon/search/products" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=кофемашина'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/ozon/search/products",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "кофемашина"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["price"], row["currency"], row["sold"], row["title"][:60])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/ozon/search/products');
url.searchParams.set('query', "кофемашина");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.price, row.currency, row.sold, row.title.slice(0, 60));
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "ozon.search.products",
    "query": "кофемашина"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Ozon product search and show the price range and the five best sellers, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "1681720585",
        "url": "https://www.ozon.ru/product/apple-smartfon-iphone-15-sim-esim-novyy-global-6-128-gb-nano-sim-chernyy-1681720585/",
        "title": "Apple Смартфон iPhone 15 - SIM+eSIM - НОВЫЙ - Global 6/128 ГБ, Nano-SIM, черный",
        "price": 73972,
        "original_price": 125693,
        "currency": "RUB",
        "sold": null,
        "rating": 4.9,
        "reviews": 4002,
        "images": [
          "https://ir-20.ozone.ru/s3/multimedia-1-y/21063157738.jpg"
        ],
        "shop": {
          "id": "2090753",
          "name": "Дубайский Экспресс",
          "url": "https://www.ozon.ru/seller/dubaidutyfree/"
        }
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
    "capability": "ozon.search.products",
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

### How much does the Ozon product search API cost?

One call costs $0.035 and returns one page of about 20 products. Collecting 1,000 products takes about 50 calls, $1.75 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.035.

### Do I need a Ozon account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Ozon; nothing is fetched with your own Ozon account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Ozon does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Ozon endpoints

- [Ozon product details](https://okdata.online/apis/ozon/products/get/): $0.0035 per call
