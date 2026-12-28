# Roblox avatar shop items API

> Items in the Roblox avatar shop (Marketplace), 20 a page and up to about 1,000 for one search, found by keywords or listed for a whole kind of item, in the order asked: name, link, picture and creator (a group or a user, with its profile link); ext has the price in Robux (price_robux, 0 when free or off sale), the lowest price it can be bought for now, the lowest resale price (0 when nobody resells it), favorites, whether it is a limited item, Roblox's marks on it (restrictions, such as Collectible or Limited), whether it is a single item (Asset) or a bundle (Bundle), when it was made, whether the creator is verified and the place in the results (rank). Sales counts are not shown.

Canonical page: https://okdata.online/apis/roblox/avatar_items/list/

- **Endpoint**: `GET /v1/roblox/list/avatar_items`
- **ID**: `roblox.list.avatar_items`
- **Price**: $0.016 per call · about 20 products per page
- **Returns**: a page of about 20 products (`data.items`, Product objects)
- **Status**: preview
- **Good for**: Product research, Trend research

## Price

One call costs $0.016 and returns one page of about 20 products. Collecting 1,000 products takes about 50 calls, $0.80 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | no |  | Keywords; English finds the most. Leave out to list a whole kind of item. (e.g. `hat`) |
| `category` | string: all / body / clothing / accessories / animations | no | `all` | The kind of item: all (the default), body, clothing, accessories or animations. |
| `sort` | string: relevance / favorites / bestselling / updated / price_asc / price_desc | no | `relevance` | The order: relevance (the default), favorites (most favorited first), bestselling, updated (latest update first), price_asc (cheapest first) or price_desc (dearest first). |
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
curl "https://api.okdata.online/v1/roblox/list/avatar_items" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/roblox/list/avatar_items",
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
const url = new URL('https://api.okdata.online/v1/roblox/list/avatar_items');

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
    "capability": "roblox.list.avatar_items"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Roblox avatar shop items and show the price range and the five best sellers, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "2753915549",
        "url": "https://www.roblox.com/games/2753915549/Blox-Fruits",
        "title": "Blox Fruits",
        "price": null,
        "original_price": null,
        "currency": null,
        "sold": null,
        "rating": null,
        "reviews": null,
        "images": [
          "https://tr.rbxcdn.com/180DAY-fe9d424e4ee9e6c60a6e9d81decaf758/512/512/Image/Png/noFilter"
        ],
        "shop": {
          "id": "4372130",
          "name": "Gamer Robot Inc",
          "url": "https://www.roblox.com/communities/4372130"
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
    "capability": "roblox.list.avatar_items",
    "result_status": "complete",
    "billing": {
      "amount": "0.016",
      "currency": "USD",
      "balance_after": "9.984"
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

### How much does the Roblox avatar shop items API cost?

One call costs $0.016 and returns one page of about 20 products. Collecting 1,000 products takes about 50 calls, $0.80 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.016.

### Do I need a Roblox account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Roblox; nothing is fetched with your own Roblox account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Roblox does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Roblox endpoints

- [Roblox game search](https://okdata.online/apis/roblox/games/search/): $0.022 per call · about 20 products per page
- [Roblox game details](https://okdata.online/apis/roblox/games/get/): $0.0025 per call
