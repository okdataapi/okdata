# Trendyol search filters API

> The filters Trendyol offers for one search word and how many products each covers, up to 200: brands, categories, ratings, seller types, colours, tags and more, in Trendyol's words. A category or brand row's id goes to trendyol.list.category_products as category_id or brand.

Canonical page: https://okdata.online/apis/trendyol/filters/list/

- **Endpoint**: `GET /v1/trendyol/list/search_filters`
- **ID**: `trendyol.list.search_filters`
- **Price**: $0.007 per call · about 200 results per page
- **Returns**: a page of about 200 results (`data.items`, SearchFilter objects)
- **Status**: preview
- **Good for**: Product research, Competitor monitoring

## Price

One call costs $0.007 and returns one page of about 200 results. Collecting 1,000 results takes about 5 calls, $0.035 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | Keywords, as a person would type them into the platform search box. (e.g. `iphone`) |
| `type` | string: all / brand / category / price / rating / seller / color / tag | no | `all` | Keep one kind of filter: all (the default), brand, category, price, rating, seller, color or tag. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [SearchFilter](https://okdata.online/docs/objects/search_filter/).

| Field | Type | Description |
|---|---|---|
| `id` | string | What to pass back: in the filters parameter, or in the parameter the endpoint names (such as city_id). |
| `label` | string | What the platform shows for it. |
| `group` | string \| null | The group it belongs to. |
| `parent` | string \| null | The option it sits under, such as a city's province. |
| `exclusive` | boolean \| null | Only one option of its group can be given at a time. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/trendyol/list/search_filters" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=iphone'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/trendyol/list/search_filters",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "iphone"},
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
const url = new URL('https://api.okdata.online/v1/trendyol/list/search_filters');
url.searchParams.set('query', "iphone");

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
    "capability": "trendyol.list.search_filters",
    "query": "iphone"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Trendyol search filters and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "101470",
        "label": "Apple",
        "group": "Marka",
        "parent": null,
        "exclusive": null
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
    "capability": "trendyol.list.search_filters",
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

### How much does the Trendyol search filters API cost?

One call costs $0.007 and returns one page of about 200 results. Collecting 1,000 results takes about 5 calls, $0.035 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.007.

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
- [Trendyol store profile](https://okdata.online/apis/trendyol/shops/get/): $0.009 per call
- [Trendyol store products](https://okdata.online/apis/trendyol/shops/products/list/): $0.022 per call · about 36 products per page
- [Trendyol category and brand products](https://okdata.online/apis/trendyol/categories/products/list/): $0.022 per call · about 36 products per page
- [Trendyol trending searches](https://okdata.online/apis/trendyol/keywords/trending/): $0.007 per call · about 10 board entries per page
- [Trendyol bought together](https://okdata.online/apis/trendyol/products/bought_together/list/): $0.009 per call · about 20 products per page
- [Trendyol category top 100](https://okdata.online/apis/trendyol/categories/rankings/list/): $0.009 per call · about 20 products per page
- [Reviews of a Trendyol store's products](https://okdata.online/apis/trendyol/shops/product_reviews/list/): $0.007 per call · about 20 reviews per page
- [Trendyol categories](https://okdata.online/apis/trendyol/categories/list/): $0.007 per call · about 19 results per page
- [Trendyol daily price history](https://okdata.online/apis/trendyol/products/prices/history/): $0.035 per call
- [Trendyol product questions](https://okdata.online/apis/trendyol/products/questions/list/): $0.012 per call · about 20 results per page
- [Trendyol similar products](https://okdata.online/apis/trendyol/products/related/): $0.009 per call · about 20 products per page
- [Trendyol store service ratings](https://okdata.online/apis/trendyol/shops/reviews/list/): $0.007 per call · about 20 reviews per page
