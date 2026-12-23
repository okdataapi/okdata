# Company search by description API

> Up to 10 companies that fit a description in plain words, such as "payment infrastructure companies in Ireland": name, domain, description, founding year, headquarters, headcount and total funding raised (funding_usd), with the latest funding round in ext.latest_round.

Canonical page: https://okdata.online/apis/company_data/companies/search/

- **Endpoint**: `GET /v1/company_data/search/companies`
- **ID**: `company_data.search.companies`
- **Price**: $0.007 per call · about 10 results per page
- **Returns**: a page of about 10 results (`data.items`, CompanyProfile objects)
- **Status**: preview
- **Good for**: Competitor monitoring, Product research

## Price

One call costs $0.007 and returns one page of about 10 results. Collecting 1,000 results takes about 100 calls, $0.70 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | yes |  | One sentence describing the companies to find, up to 500 characters; English works best. (e.g. `payment infrastructure companies in Ireland`) |
| `country` | string | no |  | Only companies headquartered in this country, as a two-letter code (US, GB, IE…). (e.g. `IE`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [CompanyProfile](https://okdata.online/docs/objects/company_profile/).

| Field | Type | Description |
|---|---|---|
| `id` | string | What to pass to the platform's other endpoints: the company's domain. |
| `rank` | integer \| null | Position in a ranking or list, from 1; null for a lookup. |
| `name` | string | The company or brand name. |
| `domain` | string \| null | The company's website domain. |
| `description` | string \| null | What the company does, in its own words. |
| `industry` | string \| null | The industry, as the source names it. |
| `type` | string \| null | private, public…, as the source puts it. |
| `employees` | integer \| null | Headcount, where given. |
| `size` | string \| null | Headcount range as the source gives it, such as 1001-5000. |
| `founded` | integer \| null | Year founded. |
| `country` | string \| null | Country of the headquarters, as a two-letter code (US, IE…). |
| `city` | string \| null | City of the headquarters. |
| `address` | string \| null | Street address of the headquarters, where given. |
| `logo_url` | string \| null | Link to the company's logo, where given. |
| `links` | object \| null | The company's own pages on other sites, by site: linkedin, x, facebook, instagram, youtube, github, crunchbase… |
| `funding_usd` | number \| null | Total funding raised, in USD, where known. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/company_data/search/companies" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=payment infrastructure companies in Ireland'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/company_data/search/companies",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "payment infrastructure companies in Ireland"},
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
const url = new URL('https://api.okdata.online/v1/company_data/search/companies');
url.searchParams.set('query', "payment infrastructure companies in Ireland");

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
    "capability": "company_data.search.companies",
    "query": "payment infrastructure companies in Ireland"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Company search by description and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "stripe.com",
        "rank": null,
        "name": "Stripe",
        "domain": "stripe.com",
        "description": "Stripe provides financial infrastructure for businesses of all sizes.",
        "industry": "Finance",
        "type": "private",
        "employees": null,
        "size": "5001-10000",
        "founded": 2010,
        "country": "US",
        "city": "San Francisco",
        "address": null,
        "logo_url": null,
        "links": {
          "linkedin": "https://www.linkedin.com/company/stripe",
          "x": "https://twitter.com/stripe",
          "github": "https://github.com/stripe"
        },
        "funding_usd": null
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
    "capability": "company_data.search.companies",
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

### How much does the Company search by description API cost?

One call costs $0.007 and returns one page of about 10 results. Collecting 1,000 results takes about 100 calls, $0.70 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.007.

### Do I need a Company data account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Company data; nothing is fetched with your own Company data account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Company data does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Company data endpoints

- [Company profile by domain](https://okdata.online/apis/company_data/companies/get/): $0.022 per call
- [Peers and competitors of a company](https://okdata.online/apis/company_data/companies/related/): $0.045 per call · about 10 results per page
- [Brand lookup](https://okdata.online/apis/company_data/brands/search/): $0.0025 per call · about 10 results per page
