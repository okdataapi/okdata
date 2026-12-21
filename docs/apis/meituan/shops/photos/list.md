# Meituan shop photos API

> The photo album of one Meituan shop, in one answer (Meituan shows visitors up to 20 photos of each kind): the full-size picture and its caption, usually the dish name; ext has the kind (dishes, the place, price list, other) and whether the shop posted it. Albums are mostly on food shops.

Canonical page: https://okdata.online/apis/meituan/shops/photos/list/

- **Endpoint**: `GET /v1/meituan/list/shop_photos`
- **ID**: `meituan.list.shop_photos`
- **Price**: $0.035 per call · about 72 results per page
- **Returns**: a page of about 72 results (`data.items`, ImageResult objects)
- **Status**: preview
- **Good for**: Competitor monitoring, Content research

## Price

One call costs $0.035 and returns one page of about 72 results. Collecting 1,000 results takes about 14 calls, $0.49 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | The Meituan shop ID. Give id or url. (e.g. `1948692`) |
| `url` | string | no |  | A share link or page URL; the ID is read from it. (e.g. `https://www.meituan.com/shop/1948692`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

Give id or url; one of the two is enough. 
cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [ImageResult](https://okdata.online/docs/objects/image_result/).

| Field | Type | Description |
|---|---|---|
| `rank` | integer | Place in the list, from 1. |
| `title` | string \| null | The image's title or caption. |
| `image_url` | string \| null | The full-size image on the site that hosts it. |
| `thumbnail_url` | string \| null | Google's small copy of it. |
| `page_url` | string \| null | The page the image is on. |
| `source` | string \| null | The site, by domain. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/meituan/list/shop_photos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=1948692'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/meituan/list/shop_photos",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "1948692"},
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
const url = new URL('https://api.okdata.online/v1/meituan/list/shop_photos');
url.searchParams.set('id', "1948692");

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
    "capability": "meituan.list.shop_photos",
    "id": "1948692"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Meituan shop photos and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "rank": 1,
        "title": "海胆刺身",
        "image_url": "https://img.meituan.net/msmerchant/example.jpg",
        "thumbnail_url": null,
        "page_url": "https://www.meituan.com/shop/1948692",
        "source": "meituan.com"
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
    "capability": "meituan.list.shop_photos",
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

### How much does the Meituan shop photos API cost?

One call costs $0.035 and returns one page of about 72 results. Collecting 1,000 results takes about 14 calls, $0.49 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.035.

### Do I need a Meituan (美团) account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Meituan (美团); nothing is fetched with your own Meituan (美团) account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Meituan (美团) does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Meituan (美团) endpoints

- [Meituan cities](https://okdata.online/apis/meituan/cities/list/): $0.009 per call · about 1212 results per page
- [Meituan districts and business areas](https://okdata.online/apis/meituan/areas/list/): $0.009 per call · about 279 results per page
- [Meituan food shops by area](https://okdata.online/apis/meituan/areas/food/list/): $0.007 per call · about 895 results per page
- [Meituan shop details](https://okdata.online/apis/meituan/shops/get/): $0.035 per call
- [Meituan Must-Eat List](https://okdata.online/apis/meituan/must_eat/shops/list/): $0.06 per call · about 85 results per page
- [Meituan Must-Eat List cities](https://okdata.online/apis/meituan/must_eat/cities/list/): $0.007 per call · about 264 results per page
- [Meituan Must-Play List](https://okdata.online/apis/meituan/must_play/places/list/): $0.06 per call · about 56 results per page
- [Meituan Must-Play List cities](https://okdata.online/apis/meituan/must_play/cities/list/): $0.007 per call · about 230 results per page
