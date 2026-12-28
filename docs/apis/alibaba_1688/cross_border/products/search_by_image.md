# 1688 cross-border image search API

> Find offers in 1688's cross-border catalog that look like a picture, titles in English or Chinese (the Chinese title in ext): price, dropshipping price, units sold, brand and the supplier (factory, years, location). Pictures from other sites: upload them with alibaba_1688.images.upload first and pass the image_url it returns.

Canonical page: https://okdata.online/apis/alibaba_1688/cross_border/products/search_by_image/

- **Endpoint**: `GET /v1/alibaba_1688/cross_border/products/search_by_image`
- **ID**: `alibaba_1688.cross_border.products.search_by_image`
- **Price**: $0.035 per call · about 20 products per page
- **Returns**: a page of about 20 products (`data.items`, Product objects)
- **Status**: preview
- **Good for**: Product research

## Price

One call costs $0.035 and returns one page of about 20 products. Collecting 1,000 products takes about 50 calls, $1.75 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `image_url` | string | yes |  | An alicdn.com picture link (1688, Alibaba, Taobao images), or the image_url returned by alibaba_1688.images.upload for a picture from another site. (e.g. `https://cbu01.alicdn.com/img/ibank/O1CN01yu4CHd1a38H3thOC_!!2222843280068-0-cib.jpg`) |
| `language` | string: en / zh | no | `en` | Language of the titles: en (the default) or zh (as listed). The Chinese title is in ext.title_original. |
| `sort` | string: default / sales / price_asc / price_desc | no | `default` | 1688's order (the default), best selling, or by price. |
| `price_min` | string | no |  | Lowest price in yuan, inclusive. (e.g. `50`) |
| `price_max` | string | no |  | Highest price in yuan, inclusive. (e.g. `300`) |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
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
curl -G "https://api.okdata.online/v1/alibaba_1688/cross_border/products/search_by_image" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'image_url=https://cbu01.alicdn.com/img/ibank/O1CN01yu4CHd1a38H3thOC_!!2222843280068-0-cib.jpg'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/alibaba_1688/cross_border/products/search_by_image",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"image_url": "https://cbu01.alicdn.com/img/ibank/O1CN01yu4CHd1a38H3thOC_!!2222843280068-0-cib.jpg"},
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
const url = new URL('https://api.okdata.online/v1/alibaba_1688/cross_border/products/search_by_image');
url.searchParams.set('image_url', "https://cbu01.alicdn.com/img/ibank/O1CN01yu4CHd1a38H3thOC_!!2222843280068-0-cib.jpg");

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
    "capability": "alibaba_1688.cross_border.products.search_by_image",
    "image_url": "https://cbu01.alicdn.com/img/ibank/O1CN01yu4CHd1a38H3thOC_!!2222843280068-0-cib.jpg"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use 1688 cross-border image search and show the price range and the five best sellers, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "1083411694147",
        "url": "https://detail.1688.com/offer/1083411694147.html",
        "title": "跨境户外露营迷你便携手摇咖啡研磨器",
        "price": 9.8,
        "original_price": null,
        "currency": "CNY",
        "sold": 100,
        "rating": 5,
        "reviews": null,
        "images": [
          "https://cdn.example.com/product/1.jpg"
        ],
        "shop": {
          "id": "b2b-2222843280068b7e78",
          "name": "徐州朗安玻璃制品有限公司",
          "url": "http://shop058381625t017.1688.com"
        }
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
    "capability": "alibaba_1688.cross_border.products.search_by_image",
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

### How much does the 1688 cross-border image search API cost?

One call costs $0.035 and returns one page of about 20 products. Collecting 1,000 products takes about 50 calls, $1.75 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.035.

### Do I need a 1688 account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from 1688; nothing is fetched with your own 1688 account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if 1688 does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More 1688 endpoints

- [1688 product search](https://okdata.online/apis/alibaba_1688/products/search/): $0.035 per call · about 20 products per page
- [1688 product details](https://okdata.online/apis/alibaba_1688/products/get/): $0.035 per call
- [1688 product reviews](https://okdata.online/apis/alibaba_1688/products/reviews/list/): $0.035 per call · about 10 reviews per page
- [1688 supplier products](https://okdata.online/apis/alibaba_1688/shops/products/list/): $0.035 per call · about 20 products per page
- [1688 image search](https://okdata.online/apis/alibaba_1688/products/search_by_image/): $0.035 per call · about 20 products per page
- [1688 cross-border product search](https://okdata.online/apis/alibaba_1688/cross_border/products/search/): $0.035 per call · about 20 products per page
- [1688 factory search](https://okdata.online/apis/alibaba_1688/factories/search/): $0.035 per call · about 20 results per page
- [1688 categories](https://okdata.online/apis/alibaba_1688/categories/list/): $0.035 per call · about 52 results per page
- [1688 category products](https://okdata.online/apis/alibaba_1688/categories/products/list/): $0.035 per call · about 20 products per page
- [1688 supplier profile](https://okdata.online/apis/alibaba_1688/shops/get/): $0.035 per call
- [1688 supplier categories](https://okdata.online/apis/alibaba_1688/shops/categories/list/): $0.035 per call · about 10 results per page
- [1688 shipping fee](https://okdata.online/apis/alibaba_1688/products/shipping/get/): $0.035 per call
- [1688 image upload (for image search)](https://okdata.online/apis/alibaba_1688/images/upload/): $0.035 per call
- [1688 product detail images](https://okdata.online/apis/alibaba_1688/products/detail_images/get/): $0.035 per call
- [1688 top seller rankings](https://okdata.online/apis/alibaba_1688/shops/rankings/list/): $0.06 per call · about 50 results per page
- [1688 top seller ranking categories](https://okdata.online/apis/alibaba_1688/shops/rankings/categories/list/): $0.007 per call · about 340 results per page
- [1688 dropshipping picks](https://okdata.online/apis/alibaba_1688/dropship/products/search/): $0.06 per call · about 50 products per page
- [1688 cross-border picks](https://okdata.online/apis/alibaba_1688/cross_border/products/list/): $0.028 per call · about 30 products per page
- [1688 cross-border feed](https://okdata.online/apis/alibaba_1688/cross_border/recommendations/list/): $0.06 per call · about 30 products per page
- [1688 dropshipping filters](https://okdata.online/apis/alibaba_1688/dropship/filters/list/): $0.007 per call · about 34 results per page
- [1688 dropshipping categories](https://okdata.online/apis/alibaba_1688/dropship/categories/list/): $0.007 per call · about 30 results per page
- [1688 wholesale picks](https://okdata.online/apis/alibaba_1688/wholesale/products/search/): $0.012 per call · about 50 products per page
- [1688 procurement mall categories](https://okdata.online/apis/alibaba_1688/mall/categories/list/): $0.007 per call · about 173 results per page
- [1688 procurement mall products](https://okdata.online/apis/alibaba_1688/mall/products/list/): $0.06 per call · about 20 products per page
- [1688 expert choice categories](https://okdata.online/apis/alibaba_1688/expert/categories/list/): $0.007 per call · about 1288 results per page
- [1688 expert choice](https://okdata.online/apis/alibaba_1688/expert/products/list/): $0.06 per call · about 10 products per page
- [1688 strict selection categories](https://okdata.online/apis/alibaba_1688/strict/categories/list/): $0.007 per call · about 24 results per page
- [1688 strict selection](https://okdata.online/apis/alibaba_1688/strict/products/list/): $0.06 per call · about 50 products per page
- [1688 flash sample deals](https://okdata.online/apis/alibaba_1688/samples/products/list/): $0.06 per call · about 10 products per page
- [1688 factory profile](https://okdata.online/apis/alibaba_1688/factories/get/): $0.0035 per call
- [1688 factory reviews](https://okdata.online/apis/alibaba_1688/factories/reviews/list/): $0.035 per call · about 10 reviews per page
- [1688 gold manufacturers](https://okdata.online/apis/alibaba_1688/factories/gold/list/): $0.06 per call · about 20 results per page
- [1688 gold manufacturer categories](https://okdata.online/apis/alibaba_1688/factories/gold/categories/list/): $0.007 per call · about 40 results per page
- [1688 factory rankings](https://okdata.online/apis/alibaba_1688/factories/rankings/list/): $0.06 per call · about 20 results per page
- [1688 factory ranking list](https://okdata.online/apis/alibaba_1688/factories/rankings/categories/list/): $0.007 per call · about 28 results per page
- [1688 recommended factories](https://okdata.online/apis/alibaba_1688/factories/recommended/list/): $0.06 per call · about 20 results per page
- [1688 factory filters](https://okdata.online/apis/alibaba_1688/factories/filters/list/): $0.007 per call · about 450 results per page
- [1688 similar factories](https://okdata.online/apis/alibaba_1688/factories/similar/list/): $0.06 per call · about 15 results per page
- [1688 must-buy shops](https://okdata.online/apis/alibaba_1688/shops/picks/list/): $0.06 per call · about 12 results per page
- [1688 must-buy shop categories](https://okdata.online/apis/alibaba_1688/shops/picks/categories/list/): $0.007 per call · about 2322 results per page
- [1688 product review summary](https://okdata.online/apis/alibaba_1688/products/review_summary/get/): $0.0035 per call
- [1688 custom-made categories](https://okdata.online/apis/alibaba_1688/custom/categories/list/): $0.007 per call · about 48 results per page
- [1688 custom-made goods](https://okdata.online/apis/alibaba_1688/custom/products/list/): $0.009 per call · about 20 products per page
- [1688 trending searches](https://okdata.online/apis/alibaba_1688/trends/list/): $0.007 per call · about 10 board entries per page
- [1688 search suggestions](https://okdata.online/apis/alibaba_1688/suggestions/list/): $0.012 per call · about 14 board entries per page
