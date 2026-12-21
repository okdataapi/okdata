# LinkedIn ad detail API

> One ad in LinkedIn's Ad Library: advertiser, headline, copy, image or video file, call to action, who paid for it and the targeting LinkedIn publishes (language, location, audience).

Canonical page: https://okdata.online/apis/linkedin/ads/get/

- **Endpoint**: `GET /v1/linkedin/get/ad`
- **ID**: `linkedin.get.ad`
- **Price**: $0.005 per call
- **Returns**: one Ad object (`data.item`)
- **Status**: preview
- **Good for**: Ad intelligence

## Price

One call costs $0.005 and returns one ad. 1,000 lookups cost $5.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | The ad's number, as in linkedin.com/ad-library/detail/<id>. Give id or url. (e.g. `1715052016`) |
| `url` | string | no |  | A share link or page URL; the ID is read from it. (e.g. `https://www.linkedin.com/ad-library/detail/1715052016`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

Give id or url; one of the two is enough. 
cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Ad](https://okdata.online/docs/objects/ad/).

| Field | Type | Description |
|---|---|---|
| `id` | string | Ad ID in the library. |
| `url` | string | Link to the ad in the library. |
| `advertiser` | AdvertiserRef | Who runs the ad. |
| `title` | string \| null | Headline, where the ad has one. |
| `text` | string | Ad copy as plain text; empty when the ad has none. |
| `format` | string \| null | Creative format; dynamic means the platform assembles it per viewer (catalog ads). |
| `images` | string[] \| null | Image URLs of the creative. |
| `videos` | string[] \| null | Video URLs of the creative. |
| `landing_url` | string \| null | Where the ad leads. |
| `cta` | string \| null | Call-to-action button text. |
| `platforms` | string[] \| null | Where it is delivered, e.g. facebook, instagram. |
| `active` | boolean \| null | Whether the ad is still running. |
| `first_shown_at` | string \| null | First time or day shown, ISO 8601 in UTC. |
| `last_shown_at` | string \| null | Last time or day shown, ISO 8601 in UTC. |
| `reach` | string \| null | People reached, as the library publishes it: a bracket such as 1K-10K, or a count (the EU reach of a Meta ad); null where none is published. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/linkedin/get/ad" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=1715052016'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/linkedin/get/ad",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "1715052016"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row["advertiser"]["name"], row["first_shown_at"], row["text"][:60])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/linkedin/get/ad');
url.searchParams.set('id', "1715052016");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row.advertiser.name, row.first_shown_at, row.text.slice(0, 60));
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "linkedin.get.ad",
    "id": "1715052016"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use LinkedIn ad detail and sum up what these ads promise, which offers they push and since when.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "1856995242318099",
      "url": "https://www.facebook.com/ads/library/?id=1856995242318099",
      "advertiser": {
        "id": "30147264485",
        "name": "Stanley 1913",
        "url": "https://www.facebook.com/Stanley1913/"
      },
      "title": "The Holiday Collection",
      "text": "Great gifts. Under $50. No compromise.",
      "format": "carousel",
      "images": [
        "https://cdn.example.com/ad/1.jpg"
      ],
      "videos": null,
      "landing_url": "https://www.stanley1913.com/collections/gifts-under-50",
      "cta": "Shop now",
      "platforms": [
        "facebook",
        "instagram"
      ],
      "active": true,
      "first_shown_at": "2026-11-10T08:00:00Z",
      "last_shown_at": "2026-11-11T08:00:00Z",
      "reach": null
    }
  },
  "warnings": [],
  "meta": {
    "capability": "linkedin.get.ad",
    "result_status": "complete",
    "billing": {
      "amount": "0.005",
      "currency": "USD",
      "balance_after": "9.995"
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

### How much does the LinkedIn ad detail API cost?

One call costs $0.005 and returns one ad. 1,000 lookups cost $5.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

### Do I need a LinkedIn account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from LinkedIn; nothing is fetched with your own LinkedIn account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if LinkedIn does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More LinkedIn endpoints

- [LinkedIn job search](https://okdata.online/apis/linkedin/jobs/search/): $0.075 per call · about 10 results per page
- [LinkedIn job details](https://okdata.online/apis/linkedin/jobs/get/): $0.075 per call
- [LinkedIn company page](https://okdata.online/apis/linkedin/companies/get/): $0.075 per call
- [LinkedIn company search](https://okdata.online/apis/linkedin/companies/search/): $0.009 per call · about 10 accounts per page
- [LinkedIn company jobs](https://okdata.online/apis/linkedin/companies/jobs/list/): $0.075 per call · about 10 results per page
- [LinkedIn company posts](https://okdata.online/apis/linkedin/companies/posts/list/): $0.12 per call · about 10 posts per page
- [LinkedIn post detail](https://okdata.online/apis/linkedin/posts/get/): $0.022 per call
- [LinkedIn post search](https://okdata.online/apis/linkedin/posts/search/): $0.005 per call · about 10 posts per page
- [LinkedIn post comments](https://okdata.online/apis/linkedin/posts/comments/list/): $0.12 per call · about 10 comments per page
- [LinkedIn Ad Library search](https://okdata.online/apis/linkedin/ads/search/): $0.005 per call · about 24 ads per page
- [LinkedIn video transcript](https://okdata.online/apis/linkedin/posts/transcript/get/): $0.005 per call
- [LinkedIn member posts](https://okdata.online/apis/linkedin/users/posts/list/): $0.12 per call · about 20 posts per page
