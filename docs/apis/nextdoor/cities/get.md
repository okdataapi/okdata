# Nextdoor city profile API

> A city's profile on Nextdoor: description, state and country, residents, average age and household income, the share of homeowners, Nextdoor's affordability and friendliness scores, how many neighborhoods, local businesses, groups, listings, events and safety posts it has, and Nextdoor's answers to common questions about living there (ext.faqs). City level only.

Canonical page: https://okdata.online/apis/nextdoor/cities/get/

- **Endpoint**: `GET /v1/nextdoor/get/city`
- **ID**: `nextdoor.get.city`
- **Price**: $0.0035 per call
- **Returns**: one Community object (`data.item`)
- **Status**: preview
- **Good for**: Content research, Trend research

## Price

One call costs $0.0035 and returns one community. 1,000 lookups cost $3.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `url` | string | yes |  | A Nextdoor city page link, https://nextdoor.com/city/<city>--<state>/. Neighborhood, business and people's pages are not taken. (e.g. `https://nextdoor.com/city/san-francisco--ca/`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Community](https://okdata.online/docs/objects/community/).

| Field | Type | Description |
|---|---|---|
| `id` | string | ID; pass it as is to the endpoints that take one. |
| `name` | string | Name of the community. |
| `url` | string \| null | Link to the community. |
| `description` | string \| null | What the community says it is about. |
| `avatar_url` | string \| null | Icon of the community. |
| `nsfw` | boolean \| null | Whether it is marked as adult content. |
| `created_at` | string \| null | When the community was created. |
| `metrics` | CommunityMetrics | Counts at fetch time. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/nextdoor/get/city" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://nextdoor.com/city/san-francisco--ca/'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/nextdoor/get/city",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://nextdoor.com/city/san-francisco--ca/"},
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
const url = new URL('https://api.okdata.online/v1/nextdoor/get/city');
url.searchParams.set('url', "https://nextdoor.com/city/san-francisco--ca/");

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
    "capability": "nextdoor.get.city",
    "url": "https://nextdoor.com/city/san-francisco--ca/"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Nextdoor city profile and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "san-francisco--ca",
      "name": "San Francisco",
      "url": "https://nextdoor.com/city/san-francisco--ca/",
      "description": "San Francisco, CA, is a vibrant city known for its iconic Golden Gate Bridge, cable cars, and colorful Victorian houses.",
      "avatar_url": null,
      "nsfw": null,
      "created_at": null,
      "metrics": {
        "members": null
      }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "nextdoor.get.city",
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

### How much does the Nextdoor city profile API cost?

One call costs $0.0035 and returns one community. 1,000 lookups cost $3.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

### Do I need a Nextdoor account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Nextdoor; nothing is fetched with your own Nextdoor account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Nextdoor does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Nextdoor endpoints

- [Nextdoor neighborhoods in a city](https://okdata.online/apis/nextdoor/neighborhoods/list/): $0.0035 per call · about 25 results per page
