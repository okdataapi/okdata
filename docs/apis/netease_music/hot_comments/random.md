# Random NetEase Cloud Music hot comment API

> A highly liked NetEase Cloud Music comment, picked at random (a new pick every 15 minutes): the comment and the song it is under (now and then the artist, as the source gives it). No commenter, likes or link. The charts are netease_music.charts.list.

Canonical page: https://okdata.online/apis/netease_music/hot_comments/random/

- **Endpoint**: `GET /v1/netease_music/get/random_hot_comment`
- **ID**: `netease_music.get.random_hot_comment`
- **Price**: $0.0025 per call
- **Returns**: one Snippet object (`data.item`)
- **Status**: preview
- **Good for**: Content research

## Price

One call costs $0.0025 and returns one snippet. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Snippet](https://okdata.online/docs/objects/snippet/).

| Field | Type | Description |
|---|---|---|
| `rank` | integer \| null | Position in the list, from 1; null for a single text. |
| `title` | string \| null | The headline, where the text has one. |
| `text` | string | The text. |
| `source` | string \| null | Where the text comes from, in the source's words: the song a comment is under. |
| `date` | string \| null | The day the text is for, YYYY-MM-DD, where given. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl "https://api.okdata.online/v1/netease_music/get/random_hot_comment" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/netease_music/get/random_hot_comment",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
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
const url = new URL('https://api.okdata.online/v1/netease_music/get/random_hot_comment');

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
    "capability": "netease_music.get.random_hot_comment"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Random NetEase Cloud Music hot comment and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "rank": 1,
      "title": "DeepSeek包揽全球调用量前三",
      "text": "DeepSeek包揽全球调用量前三",
      "source": null,
      "date": "2026-12-22"
    }
  },
  "warnings": [],
  "meta": {
    "capability": "netease_music.get.random_hot_comment",
    "result_status": "complete",
    "billing": {
      "amount": "0.0025",
      "currency": "USD",
      "balance_after": "9.9975"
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

### How much does the Random NetEase Cloud Music hot comment API cost?

One call costs $0.0025 and returns one snippet. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a NetEase Cloud Music account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from NetEase Cloud Music; nothing is fetched with your own NetEase Cloud Music account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if NetEase Cloud Music does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More NetEase Cloud Music endpoints

- [NetEase Cloud Music charts](https://okdata.online/apis/netease_music/charts/list/): $0.0025 per call · about 20 results per page
- [NetEase Cloud Music song](https://okdata.online/apis/netease_music/songs/get/): $0.035 per call
- [NetEase Cloud Music song facts](https://okdata.online/apis/netease_music/songs/facts/list/): $0.035 per call · about 12 results per page
- [NetEase Cloud Music chart directory](https://okdata.online/apis/netease_music/charts/directory/list/): $0.06 per call · about 70 results per page
- [NetEase Cloud Music new songs](https://okdata.online/apis/netease_music/songs/new/list/): $0.028 per call · about 100 results per page
- [NetEase Cloud Music popular artists](https://okdata.online/apis/netease_music/artists/trending/): $0.06 per call · about 20 accounts per page
- [NetEase Cloud Music artist chart](https://okdata.online/apis/netease_music/artists/chart/list/): $0.06 per call · about 100 accounts per page
