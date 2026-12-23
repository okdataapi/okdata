# Spotify album API

> A Spotify album, single or compilation: title, artists, cover, total length, and in ext the release date, label, copyright, album type and its tracks in order (ID, title, artists, length, link).

Canonical page: https://okdata.online/apis/spotify/albums/get/

- **Endpoint**: `GET /v1/spotify/get/album`
- **ID**: `spotify.get.album`
- **Price**: $0.0035 per call
- **Returns**: one Music object (`data.item`)
- **Status**: preview
- **Good for**: Content research

## Price

One call costs $0.0035 and returns one music. 1,000 lookups cost $3.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `url` | string | yes |  | The album's Spotify link, https://open.spotify.com/album/<id>. (e.g. `https://open.spotify.com/album/1XkGORuUX2QGOEIL4EbJKm`) |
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
curl -G "https://api.okdata.online/v1/spotify/get/album" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://open.spotify.com/album/1XkGORuUX2QGOEIL4EbJKm'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/spotify/get/album",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://open.spotify.com/album/1XkGORuUX2QGOEIL4EbJKm"},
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
const url = new URL('https://api.okdata.online/v1/spotify/get/album');
url.searchParams.set('url', "https://open.spotify.com/album/1XkGORuUX2QGOEIL4EbJKm");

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
    "capability": "spotify.get.album",
    "url": "https://open.spotify.com/album/1XkGORuUX2QGOEIL4EbJKm"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Spotify album and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "0V3wPSX9ygBnCm8psDIegu",
      "url": "https://open.spotify.com/track/0V3wPSX9ygBnCm8psDIegu",
      "title": "Anti-Hero",
      "artist": "Taylor Swift",
      "album": "Midnights",
      "duration_seconds": 201,
      "cover_url": null,
      "audio_url": null,
      "uses": null,
      "original": null
    }
  },
  "warnings": [],
  "meta": {
    "capability": "spotify.get.album",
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

### How much does the Spotify album API cost?

One call costs $0.0035 and returns one music. 1,000 lookups cost $3.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

### Do I need a Spotify account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Spotify; nothing is fetched with your own Spotify account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Spotify does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Spotify endpoints

- [Spotify track search](https://okdata.online/apis/spotify/tracks/search/): $0.0035 per call · about 20 results per page
- [Spotify track details](https://okdata.online/apis/spotify/tracks/get/): $0.0035 per call
- [Spotify song lyrics](https://okdata.online/apis/spotify/tracks/lyrics/get/): $0.0025 per call
- [Spotify artist profile](https://okdata.online/apis/spotify/artists/get/): $0.0035 per call
- [Spotify artist albums](https://okdata.online/apis/spotify/artists/albums/list/): $0.0035 per call · about 50 results per page
- [Spotify podcast show](https://okdata.online/apis/spotify/shows/get/): $0.0025 per call
- [Spotify podcast episodes](https://okdata.online/apis/spotify/shows/episodes/list/): $0.0025 per call · about 50 posts per page
