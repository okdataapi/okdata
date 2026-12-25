# NetEase Cloud Music chart directory API

> Every official NetEase Cloud Music chart (about 66), or only those whose name has a word, in NetEase's order: each chart's ID, name (title), link and cover; ext has its description, plays, saves, number of songs, how often it changes, when it last changed and its first 3 songs. The ID goes to netease_music.charts.list for the chart's songs.

Canonical page: https://okdata.online/apis/netease_music/charts/directory/list/

- **Endpoint**: `GET /v1/netease_music/list/chart_directory`
- **ID**: `netease_music.list.chart_directory`
- **Price**: $0.06 per call · about 70 results per page
- **Returns**: a page of about 70 results (`data.items`, Music objects)
- **Status**: preview
- **Good for**: Trend research

## Price

One call costs $0.06 and returns one page of about 70 results. Collecting 1,000 results takes about 15 calls, $0.90 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `query` | string | no |  | Only charts whose name contains this, in Chinese, such as 说唱; every chart when left out. (e.g. `说唱`) |
| `view` | string: brief / compact / standard / full | no | `full` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Music](https://okdata.online/docs/objects/music/).

| Field | Type | Description |
|---|---|---|
| `id` | string | The music ID; douyin.music.get takes it. |
| `url` | string \| null | The music's page on the platform. |
| `title` | string | Title, as the platform shows it. |
| `artist` | string \| null | Who it is credited to: the singer, or the account an original sound comes from. |
| `album` | string \| null | Album, where given. |
| `duration_seconds` | integer \| null | Length in seconds. |
| `cover_url` | string \| null | Cover image; the link expires in hours. |
| `audio_url` | string \| null | The audio file; the link expires in hours, so download it soon. |
| `uses` | integer \| null | Posts made with it, as the platform counts them. |
| `original` | boolean \| null | true: an original sound from a user's own video; false: a licensed track. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl "https://api.okdata.online/v1/netease_music/list/chart_directory" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/netease_music/list/chart_directory",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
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
const url = new URL('https://api.okdata.online/v1/netease_music/list/chart_directory');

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
    "capability": "netease_music.list.chart_directory"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use NetEase Cloud Music chart directory and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "3460493895",
        "url": "https://music.163.com/song?id=3460493895",
        "title": "冬天又来临",
        "artist": "罗言",
        "album": "冬天又来临",
        "duration_seconds": 169,
        "cover_url": null,
        "audio_url": null,
        "uses": null,
        "original": null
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
    "capability": "netease_music.list.chart_directory",
    "result_status": "complete",
    "billing": {
      "amount": "0.06",
      "currency": "USD",
      "balance_after": "9.94"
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

### How much does the NetEase Cloud Music chart directory API cost?

One call costs $0.06 and returns one page of about 70 results. Collecting 1,000 results takes about 15 calls, $0.90 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.06.

### Do I need a NetEase Cloud Music account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from NetEase Cloud Music; nothing is fetched with your own NetEase Cloud Music account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if NetEase Cloud Music does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More NetEase Cloud Music endpoints

- [NetEase Cloud Music charts](https://okdata.online/apis/netease_music/charts/list/): $0.0025 per call · about 20 results per page
- [Random NetEase Cloud Music hot comment](https://okdata.online/apis/netease_music/hot_comments/random/): $0.0025 per call
- [NetEase Cloud Music song](https://okdata.online/apis/netease_music/songs/get/): $0.035 per call
- [NetEase Cloud Music song facts](https://okdata.online/apis/netease_music/songs/facts/list/): $0.035 per call · about 12 results per page
- [NetEase Cloud Music new songs](https://okdata.online/apis/netease_music/songs/new/list/): $0.028 per call · about 100 results per page
- [NetEase Cloud Music popular artists](https://okdata.online/apis/netease_music/artists/trending/): $0.06 per call · about 20 accounts per page
- [NetEase Cloud Music artist chart](https://okdata.online/apis/netease_music/artists/chart/list/): $0.06 per call · about 100 accounts per page
