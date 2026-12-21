# Website audience API

> Who visits a website: the split by gender and age, the other sites, topics and categories they visit, the technologies the site runs, and its organic versus paid search share.

Canonical page: https://okdata.online/apis/similarweb/sites/audience/get/

- **Endpoint**: `GET /v1/similarweb/sites/audience/get`
- **ID**: `similarweb.sites.audience.get`
- **Price**: $0.0035 per call
- **Returns**: one SiteTraffic object (`data.item`)
- **Status**: preview
- **Good for**: Competitor monitoring

## Price

One call costs $0.0035 and returns one site_traffic. 1,000 lookups cost $3.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `domain` | string | yes |  | The website's domain, without https:// or a path, e.g. notion.so. (e.g. `notion.so`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [SiteTraffic](https://okdata.online/docs/objects/site_traffic/).

| Field | Type | Description |
|---|---|---|
| `id` | string | The domain. |
| `url` | string \| null | The site's page on the analytics platform. |
| `category` | string \| null | The site's category, in the platform's words. |
| `global_rank` | integer \| null | Rank among all sites worldwide. |
| `country_rank` | integer \| null | Rank in its top country. |
| `category_rank` | integer \| null | Rank in its category. |
| `monthly_visits` | integer \| null | Estimated visits in the month of snapshot_date. |
| `bounce_rate` | number \| null | Share of visits that leave after one page, 0 to 1. |
| `pages_per_visit` | number \| null | Pages seen per visit. |
| `avg_visit_seconds` | integer \| null | Average visit length in seconds. |
| `top_countries` | object \| null | Share of visits by country (ISO code), 0 to 1, largest first. |
| `traffic_sources` | object \| null | Share of visits by source (direct, search, social, referrals, mail, paid), as given. |
| `top_keywords` | string[] \| null | Search keywords that bring visits, largest first. |
| `competitors` | string[] \| null | Similar sites, by domain. |
| `audience` | object \| null | Visitors by gender and age, and the sites, topics and categories they also visit; null outside the audience endpoint. |
| `snapshot_date` | string \| null | The month the estimate is for (ISO date). |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/similarweb/sites/audience/get" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'domain=notion.so'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/similarweb/sites/audience/get",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"domain": "notion.so"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row)
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/similarweb/sites/audience/get');
url.searchParams.set('domain', "notion.so");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row);
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "similarweb.sites.audience.get",
    "domain": "notion.so"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Website audience and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "notion.so",
      "url": "https://www.similarweb.com/website/notion.so",
      "category": "computers_electronics_and_technology/programming_and_developer_software",
      "global_rank": 152,
      "country_rank": 130,
      "category_rank": 9,
      "monthly_visits": 158000000,
      "bounce_rate": 0.41,
      "pages_per_visit": 4.2,
      "avg_visit_seconds": 348,
      "top_countries": {
        "US": 0.31,
        "IN": 0.08
      },
      "traffic_sources": {
        "direct": 0.54,
        "search": 0.33
      },
      "top_keywords": [
        "notion",
        "notion ai"
      ],
      "competitors": [
        "evernote.com",
        "coda.io"
      ],
      "audience": {
        "male_share": 0.43,
        "female_share": 0.57
      },
      "snapshot_date": "2026-10-01T00:00:00Z"
    }
  },
  "warnings": [],
  "meta": {
    "capability": "similarweb.sites.audience.get",
    "result_status": "complete",
    "billing": {
      "amount": "0.0035",
      "currency": "USD",
      "balance_after": "9.9965"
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

### How much does the Website audience API cost?

One call costs $0.0035 and returns one site_traffic. 1,000 lookups cost $3.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a Similarweb account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Similarweb; nothing is fetched with your own Similarweb account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Similarweb does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Similarweb endpoints

- [Website traffic](https://okdata.online/apis/similarweb/sites/get/): $0.0035 per call
- [Similar websites](https://okdata.online/apis/similarweb/sites/competitors/list/): $0.0035 per call · about 20 results per page
