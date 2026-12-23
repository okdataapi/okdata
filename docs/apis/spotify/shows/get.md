# Spotify podcast show API

> A podcast show on Spotify by link: name, description, cover, number of episodes as posts; ext has the publisher, star rating out of 5 and how many rated it, language, categories, explicit flag and whether it is audio, video or both.

Canonical page: https://okdata.online/apis/spotify/shows/get/

- **Endpoint**: `GET /v1/spotify/get/show`
- **ID**: `spotify.get.show`
- **Price**: $0.0025 per call
- **Returns**: one Account object (`data.item`)
- **Status**: preview
- **Good for**: Creator discovery, Competitor monitoring

## Price

One call costs $0.0025 and returns one account. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `url` | string | yes |  | The show's Spotify link, https://open.spotify.com/show/<id>. (e.g. `https://open.spotify.com/show/4rOoJ6Egrf8K2IrywzwOMk`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Account](https://okdata.online/docs/objects/account/).

| Field | Type | Description |
|---|---|---|
| `id` | string | Account ID on the platform. |
| `url` | string | Profile link. |
| `username` | string \| null | Handle, where the platform has one. |
| `name` | string | Display name. |
| `bio` | string \| null | Profile bio. |
| `avatar_url` | string \| null | Avatar image URL. |
| `verified` | boolean \| null | Whether the platform shows a verification badge. |
| `followers` | integer \| null | Followers. |
| `following` | integer \| null | Accounts it follows. |
| `posts` | integer \| null | Posts, videos, notes or articles published. |
| `likes` | integer \| null | Total likes received, where the platform shows it. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/spotify/get/show" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://open.spotify.com/show/4rOoJ6Egrf8K2IrywzwOMk'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/spotify/get/show",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://open.spotify.com/show/4rOoJ6Egrf8K2IrywzwOMk"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row["name"], row["followers"])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/spotify/get/show');
url.searchParams.set('url', "https://open.spotify.com/show/4rOoJ6Egrf8K2IrywzwOMk");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row.name, row.followers);
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "spotify.get.show",
    "url": "https://open.spotify.com/show/4rOoJ6Egrf8K2IrywzwOMk"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Spotify podcast show and tell me the follower count and what the account posts about.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "06HL4z0CvFAxyc27GXpf02",
      "url": "https://open.spotify.com/artist/06HL4z0CvFAxyc27GXpf02",
      "username": null,
      "name": "Taylor Swift",
      "bio": "Light packs, long walks.",
      "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
      "verified": true,
      "followers": 167517956,
      "following": null,
      "posts": 486,
      "likes": null
    }
  },
  "warnings": [],
  "meta": {
    "capability": "spotify.get.show",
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

### How much does the Spotify podcast show API cost?

One call costs $0.0025 and returns one account. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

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
- [Spotify podcast episodes](https://okdata.online/apis/spotify/shows/episodes/list/): $0.0025 per call · about 50 posts per page
- [Spotify album](https://okdata.online/apis/spotify/albums/get/): $0.0035 per call
