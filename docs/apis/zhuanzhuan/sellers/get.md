# Zhuanzhuan seller API

> A Zhuanzhuan seller's public page by ID or link: name as the platform shows it, avatar, link, verified or not, followers, following and listings, and in ext the trades, positive and negative reviews, credit score, medals and days on Zhuanzhuan. Their listings: zhuanzhuan.list.seller_products.

Canonical page: https://okdata.online/apis/zhuanzhuan/sellers/get/

- **Endpoint**: `GET /v1/zhuanzhuan/get/seller`
- **ID**: `zhuanzhuan.get.seller`
- **Price**: $0.012 per call
- **Returns**: one Account object (`data.item`)
- **Status**: preview
- **Good for**: Competitor monitoring

## Price

One call costs $0.012 and returns one account. 1,000 lookups cost $12.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | The seller ID: the userUid in a seller page link, the shop.id of a zhuanzhuan.get.product answer. Give id or url. (e.g. `428519868712155904`) |
| `url` | string | no |  | A share link or page URL; the ID is read from it. (e.g. `https://act.zhuanzhuan.com/platform/zz-platform-pages/profilePage?userUid=428519868712155904`) |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

Give id or url; one of the two is enough. 
cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Account](https://okdata.online/docs/objects/account/).

| Field | Type | Description |
|---|---|---|
| `id` | string | Account ID on the platform. |
| `url` | string | Profile link. |
| `username` | string \| null | Handle, where the platform has one. |
| `name` | string | Display name. |
| `bio` | string \| null | Profile bio. |
| `avatar_url` | string \| null | Avatar image URL. |
| `verified` | boolean \| null | Whether the platform shows a verification badge. |
| `followers` | integer \| null | Followers. |
| `following` | integer \| null | Accounts it follows. |
| `posts` | integer \| null | Posts, videos, notes or articles published. |
| `likes` | integer \| null | Total likes received, where the platform shows it. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/zhuanzhuan/get/seller" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=428519868712155904'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/zhuanzhuan/get/seller",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "428519868712155904"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row["name"], row["followers"])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/zhuanzhuan/get/seller');
url.searchParams.set('id', "428519868712155904");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row.name, row.followers);
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "zhuanzhuan.get.seller",
    "id": "428519868712155904"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Zhuanzhuan seller and tell me the follower count and what the account posts about.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "428519868712155904",
      "url": "https://act.zhuanzhuan.com/platform/zz-platform-pages/profilePage?userUid=428519868712155904",
      "username": null,
      "name": "用户vAmwC8",
      "bio": null,
      "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
      "verified": true,
      "followers": 1,
      "following": 0,
      "posts": 86,
      "likes": null
    }
  },
  "warnings": [],
  "meta": {
    "capability": "zhuanzhuan.get.seller",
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

### How much does the Zhuanzhuan seller API cost?

One call costs $0.012 and returns one account. 1,000 lookups cost $12.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

### Do I need a Zhuanzhuan (转转) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Zhuanzhuan (转转); nothing is fetched with your own Zhuanzhuan (转转) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Zhuanzhuan (转转) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Zhuanzhuan (转转) endpoints

- [Zhuanzhuan inspected listing search](https://okdata.online/apis/zhuanzhuan/products/search/): $0.06 per call · about 16 products per page
- [Zhuanzhuan listing and inspection report](https://okdata.online/apis/zhuanzhuan/products/get/): $0.035 per call
- [Zhuanzhuan seller listings](https://okdata.online/apis/zhuanzhuan/sellers/products/list/): $0.06 per call · about 16 products per page
- [Zhuanzhuan trade-in model search](https://okdata.online/apis/zhuanzhuan/models/search/): $0.06 per call · about 50 results per page
- [Zhuanzhuan model resale prices](https://okdata.online/apis/zhuanzhuan/models/prices/history/): $0.035 per call · about 2 results per page
- [Zhuanzhuan model buyer reviews](https://okdata.online/apis/zhuanzhuan/models/reviews/list/): $0.035 per call · about 23 reviews per page
- [Zhuanzhuan gold trade-in price](https://okdata.online/apis/zhuanzhuan/gold/price/get/): $0.035 per call
- [Zhuanzhuan search hot words](https://okdata.online/apis/zhuanzhuan/trends/list/): $0.007 per call · about 20 board entries per page
- [Zhuanzhuan model purchases](https://okdata.online/apis/zhuanzhuan/models/deals/list/): $0.06 per call · about 40 results per page
- [Zhuanzhuan model inspection records](https://okdata.online/apis/zhuanzhuan/models/inspections/list/): $0.06 per call · about 40 results per page
- [Zhuanzhuan completed trade-ins](https://okdata.online/apis/zhuanzhuan/trade_in/deals/list/): $0.06 per call · about 10 results per page
- [Zhuanzhuan trade-in market](https://okdata.online/apis/zhuanzhuan/trade_in/market/list/): $0.06 per call · about 20 results per page
- [Zhuanzhuan trade-in price table](https://okdata.online/apis/zhuanzhuan/trade_in/prices/list/): $0.06 per call · about 4000 results per page
- [Zhuanzhuan model trade-in quote](https://okdata.online/apis/zhuanzhuan/trade_in/quote/get/): $0.035 per call
- [Zhuanzhuan hot trade-in models](https://okdata.online/apis/zhuanzhuan/trade_in/models/trending/): $0.06 per call · about 10 results per page
- [Zhuanzhuan faults that lower trade-in prices](https://okdata.online/apis/zhuanzhuan/trade_in/defects/list/): $0.06 per call · about 8 results per page
- [Zhuanzhuan best-selling models](https://okdata.online/apis/zhuanzhuan/bestsellers/list/): $0.06 per call · about 20 results per page
- [Zhuanzhuan new arrivals](https://okdata.online/apis/zhuanzhuan/products/new/list/): $0.06 per call · about 10 products per page
- [Zhuanzhuan same model on sale](https://okdata.online/apis/zhuanzhuan/products/offers/list/): $0.06 per call · about 10 products per page
- [Zhuanzhuan categories, brands and models](https://okdata.online/apis/zhuanzhuan/categories/list/): $0.007 per call · about 100 results per page
