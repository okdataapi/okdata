# Google Play data safety API

> What one Android app declares in its Google Play data safety section: whether it shares or collects data, each kind of data with its purposes and whether it is optional, its security practices (such as encryption in transit and data deletion) and its privacy policy link.

Canonical page: https://okdata.online/apis/google_play/apps/data_safety/get/

- **Endpoint**: `GET /v1/google_play/get/app_data_safety`
- **ID**: `google_play.get.app_data_safety`
- **Price**: $0.007 per call
- **Returns**: one Product object (`data.item`)
- **Status**: preview
- **Good for**: Competitor monitoring, Product research

## Price

One call costs $0.007 and returns one product. 1,000 lookups cost $7.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The package name: the id= in a Google Play link, e.g. com.spotify.music. (e.g. `com.spotify.music`) |
| `country` | string: us / gb / de / fr / jp / kr / in / br / id / mx / ca / au | no | `us` | The Google Play store, by country: us (the default), gb, de, jp and others. Prices and ratings follow it. |
| `language` | string: en / zh / ja / ko / de / fr / es / pt / id / ru / ar | no | `en` | The language of the store text: en (the default), zh, ja and others. |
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
curl -G "https://api.okdata.online/v1/google_play/get/app_data_safety" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=com.spotify.music'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/google_play/get/app_data_safety",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "com.spotify.music"},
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
const url = new URL('https://api.okdata.online/v1/google_play/get/app_data_safety');
url.searchParams.set('id', "com.spotify.music");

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
    "capability": "google_play.get.app_data_safety",
    "id": "com.spotify.music"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Google Play data safety and show the price range and the five best sellers, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "com.spotify.music",
      "url": "https://play.google.com/store/apps/details?id=com.spotify.music",
      "title": "Spotify: Music and Podcasts",
      "price": 0,
      "original_price": null,
      "currency": "USD",
      "sold": null,
      "rating": 4.35,
      "reviews": 1860036,
      "images": [
        "https://cdn.example.com/product/1.jpg"
      ],
      "shop": {
        "id": "Spotify AB",
        "name": "Spotify AB",
        "url": null
      }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "google_play.get.app_data_safety",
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

### How much does the Google Play data safety API cost?

One call costs $0.007 and returns one product. 1,000 lookups cost $7.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a Google Play account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Google Play; nothing is fetched with your own Google Play account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Google Play does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Google Play endpoints

- [Google Play app search](https://okdata.online/apis/google_play/apps/search/): $0.0035 per call · about 20 products per page
- [Google Play app details](https://okdata.online/apis/google_play/apps/get/): $0.0035 per call
- [Google Play reviews](https://okdata.online/apis/google_play/apps/reviews/list/): $0.0035 per call · about 40 reviews per page
- [Google Play top charts](https://okdata.online/apis/google_play/charts/apps/list/): $0.007 per call · about 200 products per page
- [Google Play similar apps](https://okdata.online/apis/google_play/apps/related/): $0.007 per call · about 50 products per page
- [Google Play developer's apps](https://okdata.online/apis/google_play/developers/apps/list/): $0.005 per call · about 50 products per page
- [Google Play app permissions](https://okdata.online/apis/google_play/apps/permissions/get/): $0.007 per call
- [Google Play book details](https://okdata.online/apis/google_play/books/get/): $0.007 per call
- [Google Play book reviews](https://okdata.online/apis/google_play/books/reviews/list/): $0.035 per call · about 1000 reviews per page
- [Google Play book categories](https://okdata.online/apis/google_play/books/categories/list/): $0.007 per call · about 70 results per page
- [Google Play books in a category](https://okdata.online/apis/google_play/categories/books/list/): $0.007 per call · about 100 products per page
- [Google Play search suggestions](https://okdata.online/apis/google_play/suggestions/list/): $0.016 per call · about 5 board entries per page
