# A domain's Google rankings API

> How a domain does in Google in one country: how many keywords it ranks for, how many sit at position 1, 2 to 3, 4 to 10 and on to 100, the organic visits a month they are estimated to bring and what those visits would cost as ads, and how many keywords it runs search ads for. Traffic figures are estimates. The keywords themselves: seo.list.ranked_keywords.

Canonical page: https://okdata.online/apis/seo/domains/get/

- **Endpoint**: `GET /v1/seo/get/domain_ranking`
- **ID**: `seo.get.domain_ranking`
- **Price**: $0.045 per call
- **Returns**: one DomainRanking object (`data.item`)
- **Status**: preview
- **Good for**: Competitor monitoring, Content research

## Price

One call costs $0.045 and returns one domain_ranking. 1,000 lookups cost $45.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `domain` | string | yes |  | The domain, such as python.org (https://, www. and any path are dropped). (e.g. `python.org`) |
| `country` | string: US / AE / AR / AT / AU / BE / BR / CA / CH / CL / CO / CZ / DE / DK / EG / ES / FI / FR / GB / GR / HU / ID / IE / IN / IT / JP / KR / MX / MY / NL / NO / NZ / PH / PL / PT / RO / SA / SE / SG / TH / TR / UA / VN / ZA | no | `US` | The Google market, as a two-letter code: US (the default), GB, DE, JP and 40 more. |
| `language` | string: ar / cs / da / de / el / en / es / fi / fr / hu / id / it / ja / ko / ms / nl / no / pl / pt / ro / ru / sv / th / tr / uk / vi | no |  | The search language, as a two-letter code (en, de, ja…); the country's main language when left out. Not every country has figures in every language. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [DomainRanking](https://okdata.online/docs/objects/domain_ranking/).

| Field | Type | Description |
|---|---|---|
| `domain` | string | The domain. |
| `country` | string \| null | The search market, as a two-letter code (US, GB, DE…). |
| `language` | string \| null | The search language, as a two-letter code (en, de…). |
| `keywords` | integer \| null | Keywords it ranks for in Google's organic results. |
| `est_traffic` | number \| null | Estimated organic visits a month from those keywords. |
| `est_traffic_cost` | number \| null | What those visits would cost as search ads, in US dollars a month (an estimate). |
| `positions` | object \| null | Keywords by position band in the organic results: "1", "2-3", "4-10", "11-20" and on to "91-100". |
| `paid_keywords` | integer \| null | Keywords it shows search ads for. |
| `shared_keywords` | integer \| null | For a competing domain: keywords both it and the domain asked about rank for; null otherwise. |
| `avg_position` | number \| null | For a competing domain: its average position on those shared keywords; null otherwise. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/seo/get/domain_ranking" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'domain=python.org'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/seo/get/domain_ranking",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"domain": "python.org"},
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
const url = new URL('https://api.okdata.online/v1/seo/get/domain_ranking');
url.searchParams.set('domain', "python.org");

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
    "capability": "seo.get.domain_ranking",
    "domain": "python.org"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use A domain's Google rankings and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "domain": "python.org",
      "country": "US",
      "language": "en",
      "keywords": 59064,
      "est_traffic": 528541.79,
      "est_traffic_cost": 2841736.82,
      "positions": {
        "1": 9276,
        "2-3": 8996,
        "4-10": 17473,
        "11-20": 11696
      },
      "paid_keywords": 0,
      "shared_keywords": null,
      "avg_position": null
    }
  },
  "warnings": [],
  "meta": {
    "capability": "seo.get.domain_ranking",
    "result_status": "complete",
    "billing": {
      "amount": "0.045",
      "currency": "USD",
      "balance_after": "9.955"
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

### How much does the A domain's Google rankings API cost?

One call costs $0.045 and returns one domain_ranking. 1,000 lookups cost $45.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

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
- [Search competitors of a domain](https://okdata.online/apis/seo/domains/competitors/list/): $0.095 per call · about 100 results per page
- [Keywords a domain ranks for](https://okdata.online/apis/seo/domains/keywords/list/): $0.095 per call · about 100 results per page
- [Keywords two domains share](https://okdata.online/apis/seo/keywords/intersections/list/): $0.095 per call · about 100 results per page
- [Backlink summary of a site](https://okdata.online/apis/seo/backlinks/summary/get/): $0.095 per call
- [Backlink history by month](https://okdata.online/apis/seo/backlinks/history/): $0.12 per call · about 100 results per page
- [Domains linking to a site](https://okdata.online/apis/seo/backlinks/referring_domains/list/): $0.095 per call · about 100 results per page
- [Anchor texts of links to a site](https://okdata.online/apis/seo/backlinks/anchors/list/): $0.095 per call · about 100 results per page
- [Most-linked pages of a site](https://okdata.online/apis/seo/backlinks/pages/list/): $0.095 per call · about 100 results per page
- [Backlink competitors of a site](https://okdata.online/apis/seo/backlinks/competitors/list/): $0.095 per call · about 100 results per page
- [Backlink counts of many sites](https://okdata.online/apis/seo/backlinks/counts/list/): $0.24 per call · about 1000 results per page
- [Backlinks of a site](https://okdata.online/apis/seo/backlinks/list/): $0.095 per call · about 100 results per page
