# Banned-word check for Chinese post copy API

> Checks a Chinese text (a post, ad or product listing) against the words platforms ban or limit — absolute claims (最好, 第一), medical promises (根治), refund lures and the like: the banned words and the sensitive words found, in order. Check copy before posting on Xiaohongshu, Douyin and the rest.

Canonical page: https://okdata.online/apis/all/texts/check/

- **Endpoint**: `GET /v1/all/texts/check`
- **ID**: `all.texts.check`
- **Price**: $0.028 per call
- **Returns**: one TextCheck object (`data.item`)
- **Status**: preview
- **Good for**: Content research

## Price

One call costs $0.028 and returns one text_check. 1,000 lookups cost $28.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `text` | string | yes |  | The text to check, up to 2000 characters. (e.g. `这款面霜是全网最好用的，三天彻底根治痘痘`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [TextCheck](https://okdata.online/docs/objects/text_check/).

| Field | Type | Description |
|---|---|---|
| `text` | string | The text as sent. |
| `flagged` | boolean | True when it has any banned or sensitive word. |
| `banned_words` | string[] | Words platforms ban outright, in order of appearance. |
| `sensitive_words` | string[] | Words platforms may limit or review, in order of appearance. |
| `categories` | string[] | The kinds of word found, in Chinese, as the checker names them. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/all/texts/check" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'text=这款面霜是全网最好用的，三天彻底根治痘痘'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/all/texts/check",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"text": "这款面霜是全网最好用的，三天彻底根治痘痘"},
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
const url = new URL('https://api.okdata.online/v1/all/texts/check');
url.searchParams.set('text', "这款面霜是全网最好用的，三天彻底根治痘痘");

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
    "capability": "all.texts.check",
    "text": "这款面霜是全网最好用的，三天彻底根治痘痘"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Banned-word check for Chinese post copy and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "text": "这款面霜是全网最好用的，三天彻底根治痘痘",
      "flagged": true,
      "banned_words": [
        "最好",
        "彻底",
        "根治"
      ],
      "sensitive_words": [
        "全网"
      ],
      "categories": [
        "禁用词",
        "敏感词"
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "all.texts.check",
    "result_status": "complete",
    "billing": {
      "amount": "0.028",
      "currency": "USD",
      "balance_after": "9.972"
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

### How much does the Banned-word check for Chinese post copy API cost?

One call costs $0.028 and returns one text_check. 1,000 lookups cost $28.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a All platforms account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from All platforms; nothing is fetched with your own All platforms account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if All platforms does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More All platforms endpoints

- [All hot lists in one call](https://okdata.online/apis/all/trends/list/): $0.035 per call · about 400 board entries per page
- [Weather now in a Chinese city](https://okdata.online/apis/all/weather/get/): $0.0025 per call
- [7-day weather forecast for a Chinese city](https://okdata.online/apis/all/weather/forecast/): $0.0025 per call · about 7 results per page
- [Hourly weather for a Chinese city](https://okdata.online/apis/all/weather/hourly/): $0.0025 per call · about 25 results per page
- [Shanghai Gold Exchange prices](https://okdata.online/apis/all/gold/prices/): $0.0025 per call · about 11 results per page
- [Crude oil price: WTI or Brent](https://okdata.online/apis/all/crude_oil/get/): $0.0025 per call
- [A Chinese bank's exchange rates](https://okdata.online/apis/all/exchange_rates/list/): $0.0025 per call · about 50 results per page
- [Product by barcode](https://okdata.online/apis/all/barcodes/get/): $0.007 per call
- [Plate-number traffic restrictions in a Chinese city](https://okdata.online/apis/all/traffic_restrictions/list/): $0.007 per call · about 10 results per page
- [Search posts across Chinese platforms](https://okdata.online/apis/all/posts/search/): $0.06 per call · about 10 posts per page
