# Doubao product recommendations API

> The Douyin Shop products Doubao recommends for a shopping question, asked fresh, in the order it shows them (ext.rank with view=full): title, shop, sales shown and picture. Doubao shows only the first digit of a price (1??? is ¥1,000 to ¥1,999), so price is empty and ext.price_shown keeps what it shows. For checking which products and shops an AI shopping answer puts first (GEO for e-commerce). The answer text itself is ai_search.doubao.answers.get. An answer takes 20-90 seconds.

Canonical page: https://okdata.online/apis/ai_search/doubao/products/list/

- **Endpoint**: `GET /v1/ai_search/doubao/products/list`
- **ID**: `ai_search.doubao.products.list`
- **Price**: $0.06 per call
- **Returns**: a page of about ? products (`data.items`, Product objects)
- **Status**: preview
- **Good for**: AI search visibility, Product research, Competitor monitoring

## Price

One call costs $0.06 and returns one page of about 1 products. Collecting 1,000 products takes about 1000 calls, $60.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | The question or search, as a person would type it into the assistant (up to 200 characters). (e.g. `洗烘一体机推荐`) |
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
curl -G "https://api.okdata.online/v1/ai_search/doubao/products/list" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=洗烘一体机推荐'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/ai_search/doubao/products/list",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "洗烘一体机推荐"},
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
const url = new URL('https://api.okdata.online/v1/ai_search/doubao/products/list');
url.searchParams.set('query', "洗烘一体机推荐");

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
    "capability": "ai_search.doubao.products.list",
    "query": "洗烘一体机推荐"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Doubao product recommendations and show the price range and the five best sellers, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "1732296652516463425",
        "url": "https://www.tiktok.com/shop/pdp/1732296652516463425",
        "title": "Fanttik Cafein 11 Portable Espresso Machine",
        "price": 181.99,
        "original_price": 207.99,
        "currency": "USD",
        "sold": 2092,
        "rating": 4.7,
        "reviews": 214,
        "images": [
          "https://cdn.example.com/product/1.jpg"
        ],
        "shop": {
          "id": "7495128284160625473",
          "name": "Fanttik",
          "url": null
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
    "capability": "ai_search.doubao.products.list",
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

### How much does the Doubao product recommendations API cost?

One call costs $0.06 and returns one page of about 1 products. Collecting 1,000 products takes about 1000 calls, $60.00 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.06.

### Do I need a AI search account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from AI search; nothing is fetched with your own AI search account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if AI search does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More AI search endpoints

- [Doubao answer](https://okdata.online/apis/ai_search/doubao/answers/get/): $0.028 per call
- [DeepSeek answer](https://okdata.online/apis/ai_search/deepseek/answers/get/): $0.035 per call
- [Kimi answer](https://okdata.online/apis/ai_search/kimi/answers/get/): $0.028 per call
- [Yuanbao answer](https://okdata.online/apis/ai_search/yuanbao/answers/get/): $0.028 per call
- [Qwen answer](https://okdata.online/apis/ai_search/qwen/answers/get/): $0.028 per call
- [Qwen product recommendations](https://okdata.online/apis/ai_search/qwen/products/list/): $0.06 per call
- [Baidu AI answer](https://okdata.online/apis/ai_search/baidu/answers/get/): $0.028 per call
- [ChatGPT answer](https://okdata.online/apis/ai_search/chatgpt/answers/get/): $0.0025 per call
- [Gemini answer](https://okdata.online/apis/ai_search/gemini/answers/get/): $0.0025 per call
- [Perplexity answer](https://okdata.online/apis/ai_search/perplexity/answers/get/): $0.0025 per call
- [Microsoft Copilot answer](https://okdata.online/apis/ai_search/copilot/answers/get/): $0.0025 per call
- [Google AI Mode answer](https://okdata.online/apis/ai_search/google_ai_mode/answers/get/): $0.0025 per call
- [Google AI Overview for a search](https://okdata.online/apis/ai_search/google_ai_overview/answers/get/): $0.0025 per call
