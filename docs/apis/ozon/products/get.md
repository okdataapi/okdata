# Ozon product details API

> One Ozon product by its ID or link: title, link, all photos, the price in rubles that Ozon shows first (the Ozon Card price where there is one), the crossed-out price (original_price), the rating out of 5, the number of reviews (both shared by the product's variants), and the seller's ID, name and shop link; ext has the price without the card, the discount in percent, whether it is in stock, the number of buyer questions, the labels, brand, category and its path, the description and its titled sections, specifications, the variants on offer (colour, size, memory and so on, each with its product ID, price and stock), how buyers say the size fits (clothes and shoes), how many other sellers offer it and their lowest price, Ozon's estimate of the customs duty on an item sent from abroad, the seller's hashtags, the description's images, videos, and the seller's rating, number of orders and premium mark.

Canonical page: https://okdata.online/apis/ozon/products/get/

- **Endpoint**: `GET /v1/ozon/get/product`
- **ID**: `ozon.get.product`
- **Price**: $0.0035 per call
- **Returns**: one Product object (`data.item`)
- **Status**: preview
- **Good for**: Product research, Competitor monitoring

## Price

One call costs $0.0035 and returns one product. 1,000 lookups cost $3.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | The product ID (the number at the end of an ozon.ru/product/ link), as ozon.search.products gives it. Give id or url. (e.g. `1681720585`) |
| `url` | string | no |  | A share link or page URL; the ID is read from it. (e.g. `https://www.ozon.ru/product/1681720585/`) |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

Give id or url; one of the two is enough. 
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
curl -G "https://api.okdata.online/v1/ozon/get/product" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=1681720585'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/ozon/get/product",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "1681720585"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row["price"], row["currency"], row["sold"], row["title"][:60])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/ozon/get/product');
url.searchParams.set('id', "1681720585");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row.price, row.currency, row.sold, row.title.slice(0, 60));
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "ozon.get.product",
    "id": "1681720585"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Ozon product details and show the price range and the five best sellers, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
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
  },
  "warnings": [],
  "meta": {
    "capability": "ozon.get.product",
    "result_status": "complete",
    "billing": {
      "amount": "0.0035",
      "currency": "USD",
      "balance_after": "9.9965"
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

### How much does the Ozon product details API cost?

One call costs $0.0035 and returns one product. 1,000 lookups cost $3.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

### Do I need a Ozon account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Ozon; nothing is fetched with your own Ozon account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Ozon does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Ozon endpoints

- [Ozon product search](https://okdata.online/apis/ozon/products/search/): $0.035 per call · about 20 products per page
