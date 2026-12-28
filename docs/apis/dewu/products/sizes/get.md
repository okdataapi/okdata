# Dewu product details and size prices API

> One Dewu product on POIZON, Dewu's international site, by the ID dewu.search.products gives or its poizon.com link: English title, link, all photos, the lowest price across sizes in Korean won (KRW), and the rating out of 5 and number of reviews where the site shows them; ext.sizes has every size (or other option) with its SKU ID on Dewu China, its price in won, whether it can be bought now, labels such as Selling out and the delivery options (days and price), and one that cannot be bought now has no price. ext also has the highest price across sizes, the style number (货号), brand, category, release date, gender, how many saved it, the site's size advice, specifications, the IDs of the other colourways, the description's images and the product's SPU ID on Dewu China (spu_id), which dewu.get.product takes for the price in yuan.

Canonical page: https://okdata.online/apis/dewu/products/sizes/get/

- **Endpoint**: `GET /v1/dewu/get/product_sizes`
- **ID**: `dewu.get.product_sizes`
- **Price**: $0.0025 per call
- **Returns**: one Product object (`data.item`)
- **Status**: preview
- **Good for**: Product research, Competitor monitoring

## Price

One call costs $0.0025 and returns one product. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | The product's ID on POIZON, Dewu's international site, as dewu.search.products gives it (not the SPU ID of Dewu China). Give id or url. (e.g. `60400827`) |
| `url` | string | no |  | A share link or page URL; the ID is read from it. (e.g. `https://kr.poizon.com/product/60400827`) |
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
curl -G "https://api.okdata.online/v1/dewu/get/product_sizes" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=60400827'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/dewu/get/product_sizes",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "60400827"},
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
const url = new URL('https://api.okdata.online/v1/dewu/get/product_sizes');
url.searchParams.set('id', "60400827");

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
    "capability": "dewu.get.product_sizes",
    "id": "60400827"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Dewu product details and size prices and show the price range and the five best sellers, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "60400827",
      "url": "https://kr.poizon.com/product/60400827",
      "title": "Nike Air Force 1 Low Gore Tex Triple White",
      "price": 163900,
      "original_price": null,
      "currency": "KRW",
      "sold": null,
      "rating": null,
      "reviews": null,
      "images": [
        "https://cdn.poizon.com/pro-img/origin-img/20251206/f421158129854f0d9977a4f38eca68e9.jpg"
      ],
      "shop": {
        "id": null,
        "name": null,
        "url": null
      },
      "ext": {
        "article_number": "DJ7968-100",
        "brand": "Nike",
        "brand_id": "144",
        "category": "Sneakers",
        "released_at": "2021-02-01",
        "spu_id": "1456074",
        "highest_price": 396000,
        "in_stock": true,
        "gender": "unisex",
        "favorites": 13000,
        "size_advice": "Runs big, consider 0.5 size down.",
        "specs": [
          {
            "name": "Upper Material",
            "value": "Synthetic Leather"
          }
        ],
        "sizes": [
          {
            "sku_id": "602836543",
            "options": [
              {
                "name": "Size",
                "value": "265"
              }
            ],
            "price": 167200,
            "in_stock": true,
            "labels": [],
            "delivery": [
              {
                "type": "Local",
                "min_days": 7,
                "max_days": 10,
                "price": 167200
              }
            ]
          },
          {
            "sku_id": "602836550",
            "options": [
              {
                "name": "Size",
                "value": "310"
              }
            ],
            "price": 396000,
            "in_stock": true,
            "labels": [
              "Selling out"
            ],
            "delivery": [
              {
                "type": "Local",
                "min_days": 7,
                "max_days": 10,
                "price": 396000
              }
            ]
          }
        ]
      }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "dewu.get.product_sizes",
    "result_status": "complete",
    "billing": {
      "amount": "0.0025",
      "currency": "USD",
      "balance_after": "9.9975"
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

### How much does the Dewu product details and size prices API cost?

One call costs $0.0025 and returns one product. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

### Do I need a Dewu (得物, POIZON) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Dewu (得物, POIZON); nothing is fetched with your own Dewu (得物, POIZON) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Dewu (得物, POIZON) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Dewu (得物, POIZON) endpoints

- [Dewu product price summary](https://okdata.online/apis/dewu/products/get/): $0.012 per call
- [Dewu product search](https://okdata.online/apis/dewu/products/search/): $0.022 per call · about 20 products per page
