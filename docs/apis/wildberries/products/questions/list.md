# Wildberries product questions API

> The questions buyers asked about one Wildberries product and the seller's answers, newest first, 20 a page and up to 500: the question, the answer (answers), when it was asked, and in ext when it was answered (answered_at) and how many questions there are (total_questions). Askers are not named.

Canonical page: https://okdata.online/apis/wildberries/products/questions/list/

- **Endpoint**: `GET /v1/wildberries/list/product_questions`
- **ID**: `wildberries.list.product_questions`
- **Price**: $0.012 per call · about 20 results per page
- **Returns**: a page of about 20 results (`data.items`, Question objects)
- **Status**: preview
- **Good for**: Word of mouth, Product research

## Price

One call costs $0.012 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $0.60 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The product's number (the digits in wildberries.ru/catalog/<number>/detail.aspx), or its wildberries.ru link. (e.g. `146972802`) |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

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
curl -G "https://api.okdata.online/v1/wildberries/list/product_questions" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=146972802'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/wildberries/list/product_questions",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "146972802"},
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
const url = new URL('https://api.okdata.online/v1/wildberries/list/product_questions');
url.searchParams.set('id', "146972802");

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
    "capability": "wildberries.list.product_questions",
    "id": "146972802"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Wildberries product questions and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "Xg1y0ZYBtujQbPod0REH",
        "product_id": "146972802",
        "text": "Здравствуйте, когда будет этот товар в продаже?",
        "answers": [
          "Добрый день! Совсем скоро мы сможем вас приятно удивить и порадовать нужным ассортиментом."
        ],
        "answer_count": 1,
        "published_at": "2025-05-15T00:58:04Z",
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
    "capability": "wildberries.list.product_questions",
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

### How much does the Wildberries product questions API cost?

One call costs $0.012 and returns one page of about 20 results. Collecting 1,000 results takes about 50 calls, $0.60 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.012.

### Do I need a Wildberries account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Wildberries; nothing is fetched with your own Wildberries account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Wildberries does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Wildberries endpoints

- [Wildberries product details](https://okdata.online/apis/wildberries/products/get/): $0.0025 per call
- [Wildberries product reviews](https://okdata.online/apis/wildberries/products/reviews/list/): $0.012 per call · about 20 reviews per page
