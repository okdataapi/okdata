# App Store privacy labels API

> The App Privacy section of an app's App Store page (its privacy labels): in ext.privacy, each part Apple shows (data used to track you, data linked to you, data not linked to you, or data not collected) with Apple's wording and the kinds of data in it (contact info, location, identifiers…). The answer names the app by its ID.

Canonical page: https://okdata.online/apis/app_store/apps/privacy/get/

- **Endpoint**: `GET /v1/app_store/get/app_privacy`
- **ID**: `app_store.get.app_privacy`
- **Price**: $0.035 per call
- **Returns**: one Product object (`data.item`)
- **Status**: preview
- **Good for**: Competitor monitoring, Product research

## Price

One call costs $0.035 and returns one product. 1,000 lookups cost $35.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | The app's App Store ID: the digits after id in its apps.apple.com link. Give id or url. (e.g. `6448311069`) |
| `url` | string | no |  | The app's apps.apple.com link; the ID is read from it, and so is the store's country unless country is given. (e.g. `https://apps.apple.com/us/app/chatgpt/id6448311069`) |
| `country` | string | no |  | The store, by two-letter country code (US, GB, JP, CN…): price, ratings and reviews are that store's. Default: the country in url, else US. (e.g. `US`) |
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
curl -G "https://api.okdata.online/v1/app_store/get/app_privacy" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=6448311069'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/app_store/get/app_privacy",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "6448311069"},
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
const url = new URL('https://api.okdata.online/v1/app_store/get/app_privacy');
url.searchParams.set('id', "6448311069");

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
    "capability": "app_store.get.app_privacy",
    "id": "6448311069"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use App Store privacy labels and show the price range and the five best sellers, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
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
  },
  "warnings": [],
  "meta": {
    "capability": "app_store.get.app_privacy",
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

### How much does the App Store privacy labels API cost?

One call costs $0.035 and returns one product. 1,000 lookups cost $35.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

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
- [App Store top charts](https://okdata.online/apis/app_store/charts/apps/list/): $0.007 per call · about 100 products per page
- [App Store similar apps](https://okdata.online/apis/app_store/apps/related/): $0.007 per call · about 10 products per page
- [An App Store developer's apps](https://okdata.online/apis/app_store/developers/apps/list/): $0.007 per call · about 50 products per page
