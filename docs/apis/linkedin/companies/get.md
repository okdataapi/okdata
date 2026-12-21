# LinkedIn company page API

> A company's public LinkedIn page: name, description, industry, size, employees on LinkedIn, followers, headquarters, website and specialties. id is what linkedin.companies.jobs.list takes.

Canonical page: https://okdata.online/apis/linkedin/companies/get/

- **Endpoint**: `GET /v1/linkedin/get/company`
- **ID**: `linkedin.get.company`
- **Price**: $0.075 per call
- **Returns**: one Account object (`data.item`)
- **Status**: preview
- **Good for**: Competitor monitoring

## Price

One call costs $0.075 and returns one account. 1,000 lookups cost $75.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `company` | string | yes |  | The company: its vanity name (the part after linkedin.com/company/) or its page URL. (e.g. `microsoft`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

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
curl -G "https://api.okdata.online/v1/linkedin/get/company" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'company=microsoft'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/linkedin/get/company",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"company": "microsoft"},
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
const url = new URL('https://api.okdata.online/v1/linkedin/get/company');
url.searchParams.set('company', "microsoft");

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
    "capability": "linkedin.get.company",
    "company": "microsoft"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use LinkedIn company page and tell me the follower count and what the account posts about.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "trail-kit",
      "url": "https://www.linkedin.com/company/trail-kit/",
      "username": "trail-kit",
      "name": "Trail Kit",
      "bio": "Light packs, long walks.",
      "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
      "verified": true,
      "followers": 182300,
      "following": 312,
      "posts": 486,
      "likes": null
    }
  },
  "warnings": [],
  "meta": {
    "capability": "linkedin.get.company",
    "result_status": "complete",
    "billing": {
      "amount": "0.075",
      "currency": "USD",
      "balance_after": "9.925"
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

### How much does the LinkedIn company page API cost?

One call costs $0.075 and returns one account. 1,000 lookups cost $75.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a LinkedIn account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from LinkedIn; nothing is fetched with your own LinkedIn account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if LinkedIn does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More LinkedIn endpoints

- [LinkedIn job search](https://okdata.online/apis/linkedin/jobs/search/): $0.075 per call · about 10 results per page
- [LinkedIn job details](https://okdata.online/apis/linkedin/jobs/get/): $0.075 per call
- [LinkedIn company search](https://okdata.online/apis/linkedin/companies/search/): $0.009 per call · about 10 accounts per page
- [LinkedIn company jobs](https://okdata.online/apis/linkedin/companies/jobs/list/): $0.075 per call · about 10 results per page
- [LinkedIn company posts](https://okdata.online/apis/linkedin/companies/posts/list/): $0.12 per call · about 10 posts per page
- [LinkedIn post detail](https://okdata.online/apis/linkedin/posts/get/): $0.022 per call
- [LinkedIn post search](https://okdata.online/apis/linkedin/posts/search/): $0.005 per call · about 10 posts per page
- [LinkedIn post comments](https://okdata.online/apis/linkedin/posts/comments/list/): $0.12 per call · about 10 comments per page
- [LinkedIn Ad Library search](https://okdata.online/apis/linkedin/ads/search/): $0.005 per call · about 24 ads per page
- [LinkedIn ad detail](https://okdata.online/apis/linkedin/ads/get/): $0.005 per call
- [LinkedIn video transcript](https://okdata.online/apis/linkedin/posts/transcript/get/): $0.005 per call
- [LinkedIn member posts](https://okdata.online/apis/linkedin/users/posts/list/): $0.12 per call · about 20 posts per page
