# App Store top charts API

> An App Store top chart in any country's store, the top 100 in one answer: top free (the default), top paid or top grossing, for all apps or one category (6014 games, 6005 social networking, 6015 finance…), for iPhone (the default), iPad or Mac. Each app in chart order: name, developer, price, stars and number of ratings; ext has the rank, category, version, age rating, release and update dates.

Canonical page: https://okdata.online/apis/app_store/charts/apps/list/

- **Endpoint**: `GET /v1/app_store/list/chart_apps`
- **ID**: `app_store.list.chart_apps`
- **Price**: $0.007 per call · about 100 products per page
- **Returns**: a page of about 100 products (`data.items`, Product objects)
- **Status**: preview
- **Good for**: Trend research, Competitor monitoring, Product research

## Price

One call costs $0.007 and returns one page of about 100 products. Collecting 1,000 products takes about 10 calls, $0.07 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `chart` | string: top_free / top_paid / top_grossing | no | `top_free` | Top free (the default), top paid or top grossing. |
| `category` | string | no |  | An App Store category number, such as 6014 for games, 6005 for social networking or 6015 for finance; all apps when left out. (e.g. `6014`) |
| `country` | string | no |  | Which country's store, as a two-letter code (US, GB, JP, CN…); US when left out. (e.g. `US`) |
| `device` | string: iphone / ipad / mac | no | `iphone` | iPhone apps (the default), iPad apps or Mac apps. |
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
curl "https://api.okdata.online/v1/app_store/list/chart_apps" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/app_store/list/chart_apps",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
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
const url = new URL('https://api.okdata.online/v1/app_store/list/chart_apps');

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
    "capability": "app_store.list.chart_apps"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use App Store top charts and show the price range and the five best sellers, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "6448311069",
        "url": "https://apps.apple.com/us/app/chatgpt/id6448311069",
        "title": "ChatGPT",
        "price": 0,
        "original_price": null,
        "currency": "USD",
        "sold": null,
        "rating": 4.82,
        "reviews": 12324645,
        "images": [
          "https://is1-ssl.mzstatic.com/image/thumb/example/392x696bb.png"
        ],
        "shop": {
          "id": "1684349733",
          "name": "OpenAI OpCo, LLC",
          "url": "https://apps.apple.com/us/developer/openai-opco-llc/id1684349733"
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
    "capability": "app_store.list.chart_apps",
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

### How much does the App Store top charts API cost?

One call costs $0.007 and returns one page of about 100 products. Collecting 1,000 products takes about 10 calls, $0.07 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.007.

### Do I need a App Store account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from App Store; nothing is fetched with your own App Store account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if App Store does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More App Store endpoints

- [App Store app details](https://okdata.online/apis/app_store/apps/get/): $0.0025 per call
- [App Store reviews](https://okdata.online/apis/app_store/apps/reviews/list/): $0.0025 per call · about 50 reviews per page
- [App Store app search](https://okdata.online/apis/app_store/apps/search/): $0.0025 per call · about 20 products per page
- [App Store search suggestions](https://okdata.online/apis/app_store/suggestions/list/): $0.016 per call · about 10 board entries per page
- [App Store version history](https://okdata.online/apis/app_store/apps/versions/list/): $0.06 per call · about 25 posts per page
- [App Store privacy labels](https://okdata.online/apis/app_store/apps/privacy/get/): $0.035 per call
- [App Store similar apps](https://okdata.online/apis/app_store/apps/related/): $0.007 per call · about 10 products per page
- [An App Store developer's apps](https://okdata.online/apis/app_store/developers/apps/list/): $0.007 per call · about 50 products per page
