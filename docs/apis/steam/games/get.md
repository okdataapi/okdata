# Steam game details API

> One game's Steam store page by AppID or link: name, price and list price (when discounted) in the store's currency, user reviews, developer and cover; ext has the players online now, discount, Metacritic score, release date, description, genres, publishers and platforms.

Canonical page: https://okdata.online/apis/steam/games/get/

- **Endpoint**: `GET /v1/steam/get/game`
- **ID**: `steam.get.game`
- **Price**: $0.0025 per call
- **Returns**: one Product object (`data.item`)
- **Status**: preview
- **Good for**: Product research, Competitor monitoring

## Price

One call costs $0.0025 and returns one product. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | The game's AppID, the number in store.steampowered.com/app/<id>/. Give id or url. (e.g. `1245620`) |
| `url` | string | no |  | A share link or page URL; the ID is read from it. (e.g. `https://store.steampowered.com/app/1245620/ELDEN_RING/`) |
| `country` | string | no |  | The store's country or region, a two-letter code (US, JP, CN…), which sets the price and currency; CN (yuan) when left out. (e.g. `US`) |
| `lang` | string | no |  | The language of the text, as Steam names it, such as english, schinese or japanese; Simplified Chinese when left out. (e.g. `english`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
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
curl -G "https://api.okdata.online/v1/steam/get/game" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=1245620'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/steam/get/game",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "1245620"},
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
const url = new URL('https://api.okdata.online/v1/steam/get/game');
url.searchParams.set('id', "1245620");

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
    "capability": "steam.get.game",
    "id": "1245620"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Steam game details and show the price range and the five best sellers, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "1245620",
      "url": "https://store.steampowered.com/app/1245620/",
      "title": "ELDEN RING",
      "price": 38.99,
      "original_price": 59.99,
      "currency": "USD",
      "sold": null,
      "rating": null,
      "reviews": 844321,
      "images": [
        "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/1245620/header.jpg"
      ],
      "shop": {
        "id": null,
        "name": "FromSoftware, Inc.",
        "url": null
      }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "steam.get.game",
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

### How much does the Steam game details API cost?

One call costs $0.0025 and returns one product. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

### Do I need a Steam account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Steam; nothing is fetched with your own Steam account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Steam does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Steam endpoints

- [Steam game news](https://okdata.online/apis/steam/games/news/list/): $0.06 per call · about 20 posts per page
