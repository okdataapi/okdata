# Spotify artist albums API

> An artist's releases on Spotify, newest first, 50 a page: name, link, cover; ext has whether it is an album, single or compilation, the release date, how many tracks and the artist's total release count.

Canonical page: https://okdata.online/apis/spotify/artists/albums/list/

- **Endpoint**: `GET /v1/spotify/list/artist_albums`
- **ID**: `spotify.list.artist_albums`
- **Price**: $0.0035 per call · about 50 results per page
- **Returns**: a page of about 50 results (`data.items`, Music objects)
- **Status**: preview
- **Good for**: Content research, Competitor monitoring

## Price

One call costs $0.0035 and returns one page of about 50 results. Collecting 1,000 results takes about 20 calls, $0.07 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `url` | string | yes |  | The artist's Spotify link, https://open.spotify.com/artist/<id>. (e.g. `https://open.spotify.com/artist/06HL4z0CvFAxyc27GXpf02`) |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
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
curl -G "https://api.okdata.online/v1/spotify/list/artist_albums" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://open.spotify.com/artist/06HL4z0CvFAxyc27GXpf02'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/spotify/list/artist_albums",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://open.spotify.com/artist/06HL4z0CvFAxyc27GXpf02"},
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
const url = new URL('https://api.okdata.online/v1/spotify/list/artist_albums');
url.searchParams.set('url', "https://open.spotify.com/artist/06HL4z0CvFAxyc27GXpf02");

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
    "capability": "spotify.list.artist_albums",
    "url": "https://open.spotify.com/artist/06HL4z0CvFAxyc27GXpf02"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Spotify artist albums and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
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
    "capability": "spotify.list.artist_albums",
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

### How much does the Spotify artist albums API cost?

One call costs $0.0035 and returns one page of about 50 results. Collecting 1,000 results takes about 20 calls, $0.07 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0035.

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
- [Spotify podcast show](https://okdata.online/apis/spotify/shows/get/): $0.0025 per call
- [Spotify podcast episodes](https://okdata.online/apis/spotify/shows/episodes/list/): $0.0025 per call · about 50 posts per page
- [Spotify album](https://okdata.online/apis/spotify/albums/get/): $0.0035 per call
