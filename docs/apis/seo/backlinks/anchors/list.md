# Anchor texts of links to a site API

> The anchor texts of the links to a domain, subdomain or one page, 100 a page, highest authority first: for each text, the links and linking domains that use it, an authority and spam estimate, and when it was first seen.

Canonical page: https://okdata.online/apis/seo/backlinks/anchors/list/

- **Endpoint**: `GET /v1/seo/list/backlink_anchors`
- **ID**: `seo.list.backlink_anchors`
- **Price**: $0.095 per call · about 100 results per page
- **Returns**: a page of about 100 results (`data.items`, LinkProfile objects)
- **Status**: preview
- **Good for**: Competitor monitoring, Content research

## Price

One call costs $0.095 and returns one page of about 100 results. Collecting 1,000 results takes about 10 calls, $0.95 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `domain` | string | no |  | A domain or subdomain, such as python.org or docs.python.org (https://, www. and any path are dropped). Give domain or url. (e.g. `python.org`) |
| `url` | string | no |  | One page's full link, for that page alone. Give domain or url. (e.g. `https://www.python.org/downloads/`) |
| `status` | string: live / lost / all | no | `live` | live (the default): links found at the last check; lost: links gone since; all: both. |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [LinkProfile](https://okdata.online/docs/objects/link_profile/).

| Field | Type | Description |
|---|---|---|
| `target` | string | What the figures are for: the site or page asked about, one of its pages, a domain linking to it, an anchor text ('' for links without text) or a competing domain. |
| `date` | string \| null | In a month-by-month history, the month's last day (YYYY-MM-DD); null otherwise. |
| `backlinks` | integer \| null | Links pointing at it. |
| `referring_domains` | integer \| null | Domains linking to it. |
| `referring_pages` | integer \| null | Pages linking to it. |
| `broken_backlinks` | integer \| null | Links that point at pages that no longer answer. |
| `rank` | integer \| null | Authority estimate, 0 to 100. |
| `spam_score` | integer \| null | How spammy the links look, 0 to 100 (an estimate). |
| `first_seen` | string \| null | When a link to it was first seen (ISO). |
| `lost_at` | string \| null | When its links were last seen, if they are all gone (ISO); null while any is live. |
| `new_backlinks` | integer \| null | In a history: links found that month; null otherwise. |
| `lost_backlinks` | integer \| null | In a history: links lost that month; null otherwise. |
| `new_referring_domains` | integer \| null | In a history: linking domains gained that month; null otherwise. |
| `lost_referring_domains` | integer \| null | In a history: linking domains lost that month; null otherwise. |
| `shared_referring_domains` | integer \| null | For a competing domain: linking domains it shares with the site asked about; null otherwise. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/seo/list/backlink_anchors" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'domain=python.org'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/seo/list/backlink_anchors",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"domain": "python.org"},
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
const url = new URL('https://api.okdata.online/v1/seo/list/backlink_anchors');
url.searchParams.set('domain', "python.org");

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
    "capability": "seo.list.backlink_anchors",
    "domain": "python.org"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Anchor texts of links to a site and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "target": "python.org",
        "date": null,
        "backlinks": 147492201,
        "referring_domains": 169171,
        "referring_pages": 104363762,
        "broken_backlinks": 25301527,
        "rank": 87,
        "spam_score": 16,
        "first_seen": "2019-01-15T22:56:32Z",
        "lost_at": null,
        "new_backlinks": null,
        "lost_backlinks": null,
        "new_referring_domains": null,
        "lost_referring_domains": null,
        "shared_referring_domains": null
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
    "capability": "seo.list.backlink_anchors",
    "result_status": "complete",
    "billing": {
      "amount": "0.095",
      "currency": "USD",
      "balance_after": "9.905"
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

### How much does the Anchor texts of links to a site API cost?

One call costs $0.095 and returns one page of about 100 results. Collecting 1,000 results takes about 10 calls, $0.95 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.095.

### Do I need a SEO data account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from SEO data; nothing is fetched with your own SEO data account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if SEO data does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More SEO data endpoints

- [Google keyword metrics](https://okdata.online/apis/seo/keywords/metrics/list/): $0.38 per call · about 100 results per page
- [Google keyword ideas](https://okdata.online/apis/seo/keywords/related/): $0.095 per call · about 100 results per page
- [Google search volume by month](https://okdata.online/apis/seo/keywords/volume/history/): $0.38 per call · about 100 results per page
- [A domain's Google rankings](https://okdata.online/apis/seo/domains/get/): $0.045 per call
- [Search competitors of a domain](https://okdata.online/apis/seo/domains/competitors/list/): $0.095 per call · about 100 results per page
- [Keywords a domain ranks for](https://okdata.online/apis/seo/domains/keywords/list/): $0.095 per call · about 100 results per page
- [Keywords two domains share](https://okdata.online/apis/seo/keywords/intersections/list/): $0.095 per call · about 100 results per page
- [Backlink summary of a site](https://okdata.online/apis/seo/backlinks/summary/get/): $0.095 per call
- [Backlink history by month](https://okdata.online/apis/seo/backlinks/history/): $0.12 per call · about 100 results per page
- [Domains linking to a site](https://okdata.online/apis/seo/backlinks/referring_domains/list/): $0.095 per call · about 100 results per page
- [Most-linked pages of a site](https://okdata.online/apis/seo/backlinks/pages/list/): $0.095 per call · about 100 results per page
- [Backlink competitors of a site](https://okdata.online/apis/seo/backlinks/competitors/list/): $0.095 per call · about 100 results per page
- [Backlink counts of many sites](https://okdata.online/apis/seo/backlinks/counts/list/): $0.24 per call · about 1000 results per page
- [Backlinks of a site](https://okdata.online/apis/seo/backlinks/list/): $0.095 per call · about 100 results per page
