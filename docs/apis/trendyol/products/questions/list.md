# Trendyol product questions API

> What shoppers asked about one Trendyol product and the seller's answer, 20 a page: the question, the answer (answers), when it was asked, and in ext how fast it was answered as Trendyol words it (answered_label), the store that answered (shop_id, shop_name) and whether the asker bought the product (verified_purchase). Every row also carries how many questions the product has (total_questions) and the topics they are about, with counts (question_tags). Askers are not named.

Canonical page: https://okdata.online/apis/trendyol/products/questions/list/

- **Endpoint**: `GET /v1/trendyol/list/product_questions`
- **ID**: `trendyol.list.product_questions`
- **Price**: $0.012 per call · about 20 results per page
- **Returns**: a page of about 20 results (`data.items`, Question objects)
- **Status**: preview
- **Good for**: Word of mouth, Product research

## Price

One call costs $0.012 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $0.60 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | The product's number, the id on Trendyol product rows. Give id or url. (e.g. `33126417`) |
| `url` | string | no |  | The product's Trendyol link (…-p-<number>). (e.g. `https://www.trendyol.com/kiwi/kmx-3608-el-mikseri-p-33126417`) |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

Give id or url; one of the two is enough. 
cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Question](https://okdata.online/docs/objects/question/).

| Field | Type | Description |
|---|---|---|
| `id` | string | Question ID. |
| `product_id` | string | The product asked about. |
| `text` | string | The question. |
| `answers` | string[] | The answers shown with the question, text only: who answered is left out. |
| `answer_count` | integer \| null | All answers it has; answers can hold fewer. |
| `published_at` | string \| null | When it was asked. |
| `url` | string \| null | The question page. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/trendyol/list/product_questions" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=33126417'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/trendyol/list/product_questions",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "33126417"},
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
const url = new URL('https://api.okdata.online/v1/trendyol/list/product_questions');
url.searchParams.set('id', "33126417");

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
    "capability": "trendyol.list.product_questions",
    "id": "33126417"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Trendyol product questions and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "589733491170",
        "product_id": "708174321498",
        "text": "最细的能做意式有压力吗？",
        "answers": [
          "咨询客服会好些"
        ],
        "answer_count": 5,
        "published_at": "2026-11-15T10:12:08Z",
        "url": null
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
    "capability": "trendyol.list.product_questions",
    "result_status": "complete",
    "billing": {
      "amount": "0.012",
      "currency": "USD",
      "balance_after": "9.988"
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

### How much does the Trendyol product questions API cost?

One call costs $0.012 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $0.60 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.012.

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
- [Trendyol daily price history](https://okdata.online/apis/trendyol/products/prices/history/): $0.035 per call
- [Trendyol similar products](https://okdata.online/apis/trendyol/products/related/): $0.009 per call · about 20 products per page
- [Trendyol store service ratings](https://okdata.online/apis/trendyol/shops/reviews/list/): $0.007 per call · about 20 reviews per page
