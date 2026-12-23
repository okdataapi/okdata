# Apple Podcasts episode transcript API

> What is said in an Apple Podcasts episode, by its episode link: the whole text and timed segments, transcribed from the show's own audio by speech recognition, with the episode title (title), show name (show) and length in seconds (duration_seconds). Charged per started 10 minutes of audio. Any of a show's latest 200 episodes, up to 3 hours each; Chinese and English. Asking again for the same episode returns the transcript already made.

Canonical page: https://okdata.online/apis/apple_podcasts/episodes/transcript/get/

- **Endpoint**: `GET /v1/apple_podcasts/episodes/transcript/get`
- **ID**: `apple_podcasts.episodes.transcript.get`
- **Price**: $0.016 per started 10 minutes of audio · at most $0.288 per call
- **Returns**: one Transcript object (`data.item`)
- **Status**: preview
- **Good for**: Transcripts, Content research

## Price

One call costs $0.016 and returns one transcript. 1,000 lookups cost $16.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `url` | string | yes |  | The episode's Apple Podcasts link (Share > Copy Link): podcasts.apple.com/<country>/podcast/<show>/id<show ID>?i=<episode ID>. (e.g. `https://podcasts.apple.com/us/podcast/npr-news-now/id121493675?i=1000804328690`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Transcript](https://okdata.online/docs/objects/transcript/).

| Field | Type | Description |
|---|---|---|
| `video_id` | string | ID of the video. |
| `lang` | string | Language of this transcript. |
| `segments` | Segment[] | Timed segments in order. |
| `text` | string | All segments joined as plain text. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/apple_podcasts/episodes/transcript/get" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://podcasts.apple.com/us/podcast/npr-news-now/id121493675?i=1000804328690'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/apple_podcasts/episodes/transcript/get",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://podcasts.apple.com/us/podcast/npr-news-now/id121493675?i=1000804328690"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row["text"][:200])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/apple_podcasts/episodes/transcript/get');
url.searchParams.set('url', "https://podcasts.apple.com/us/podcast/npr-news-now/id121493675?i=1000804328690");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row.text.slice(0, 200));
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "apple_podcasts.episodes.transcript.get",
    "url": "https://podcasts.apple.com/us/podcast/npr-news-now/id121493675?i=1000804328690"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Apple Podcasts episode transcript and summarise what the video says in five bullet points.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "video_id": "1000804328690",
      "lang": "en",
      "segments": [
        {
          "start": 0,
          "end": 4.2,
          "text": "Here is what I pack for a two-night trip."
        }
      ],
      "text": "Welcome back. Today we talk about what to pack for a winter hike."
    }
  },
  "warnings": [],
  "meta": {
    "capability": "apple_podcasts.episodes.transcript.get",
    "result_status": "complete",
    "billing": {
      "amount": "0.016",
      "currency": "USD",
      "balance_after": "9.984"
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

### How much does the Apple Podcasts episode transcript API cost?

One call costs $0.016 and returns one transcript. 1,000 lookups cost $16.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

### Do I need a Apple Podcasts account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Apple Podcasts; nothing is fetched with your own Apple Podcasts account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Apple Podcasts does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).
