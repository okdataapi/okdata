# A Flickr group's photo pool API

> The 20 photos most recently added to a Flickr group's pool, in one answer: title, description, tags, the large image (ext.thumbnail_url for the square thumbnail), upload time, when it was taken (ext.taken_at, the camera's local time) and the account that posted it: its ID, the name in its links (author.username, what flickr.list.user_photos takes) and its screen name (author.name). There is no next page.

Canonical page: https://okdata.online/apis/flickr/groups/photos/list/

- **Endpoint**: `GET /v1/flickr/list/group_photos`
- **ID**: `flickr.list.group_photos`
- **Price**: $0.022 per call · about 20 posts per page
- **Returns**: a page of about 20 posts (`data.items`, Post objects)
- **Status**: preview
- **Good for**: Content research

## Price

One call costs $0.022 and returns one page of about 20 posts. Collecting 1,000 posts takes about 50 calls, $1.10 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `group_id` | string | yes |  | The group's ID, such as 34427469792@N01 (FlickrCentral), or a group link with it in (flickr.com/groups/34427469792@N01/). A link with the group's short name instead (flickr.com/groups/central/) can't be read: use the ID. (e.g. `34427469792@N01`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Post](https://okdata.online/docs/objects/post/).

| Field | Type | Description |
|---|---|---|
| `id` | string | Post ID on the platform. |
| `url` | string | Link to the post. |
| `type` | string | What kind of post it is. |
| `title` | string \| null | Title, where the platform has one (videos, notes, articles). |
| `text` | string | Caption, body or description as plain text; articles come as Markdown. |
| `lang` | string \| null | Language code, as reported or detected. |
| `published_at` | string \| null | When it was published, ISO 8601 in UTC; null only where the platform gives no time (wechat_mp.articles.metrics, wechat_channels.videos.metrics, youtube.channels.videos.list with type=short) or left it out of an answer (youtube.videos.get now and then), then listed in meta.unavailable. Never an empty string. |
| `author` | AccountRef | Who posted it. |
| `metrics` | Metrics | Counts at fetch time; a count the platform hides is null. |
| `images` | string[] \| null | Image URLs for image posts and notes. |
| `hashtags` | string[] \| null | Hashtags or topics, without the # sign. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/flickr/list/group_photos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'group_id=34427469792@N01'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/flickr/list/group_photos",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"group_id": "34427469792@N01"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["id"], row["metrics"]["likes"], row["text"][:60])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/flickr/list/group_photos');
url.searchParams.set('group_id', "34427469792@N01");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.id, row.metrics.likes, row.text.slice(0, 60));
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "flickr.list.group_photos",
    "group_id": "34427469792@N01"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use A Flickr group's photo pool and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "55703052260",
        "url": "https://www.flickr.com/photos/trailkit/55703052260/",
        "type": "image",
        "title": "First light over the ridge",
        "text": "Sunrise from the north col, handheld at 1/250.",
        "lang": null,
        "published_at": "2026-11-02T09:30:00Z",
        "author": {
          "id": "8623220@N02",
          "username": "trailkit",
          "name": "Trail Kit",
          "avatar_url": null,
          "followers": null,
          "verified": null
        },
        "metrics": {
          "views": 1250000,
          "likes": null,
          "comments": 1312,
          "shares": null,
          "favorites": 9650,
          "reposts": null
        },
        "images": [
          "https://live.staticflickr.com/65535/55703052260_example_b.jpg"
        ],
        "hashtags": [
          "sunrise",
          "mountains"
        ]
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
    "capability": "flickr.list.group_photos",
    "result_status": "complete",
    "billing": {
      "amount": "0.022",
      "currency": "USD",
      "balance_after": "9.978"
    },
    "unavailable": {
      "metrics.likes": "platform",
      "metrics.shares": "platform",
      "metrics.reposts": "platform"
    },
    "cached": false,
    "replayed": false,
    "fetched_at": "2026-11-11T08:00:00Z"
  }
}
```

## Errors

Errors share one shape: code, request_id, message and message_zh (a fixed sentence per code), charged, retry, retry_after_seconds, param and docs_url, with the specifics in problems. An error from a call that reached the platform (not found, a failure or a timeout on the platform's side) is charged once at this endpoint's price, with charged: true and amount; errors before that, such as bad parameters, are not charged. Only settlement_unknown is unknown until looked up. The full table: https://okdata.online/docs/errors/

## Questions

### How much does the A Flickr group's photo pool API cost?

One call costs $0.022 and returns one page of about 20 posts. Collecting 1,000 posts takes about 50 calls, $1.10 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.022.

### Do I need a Flickr account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Flickr; nothing is fetched with your own Flickr account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Flickr does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Flickr endpoints

- [Flickr photo search](https://okdata.online/apis/flickr/photos/search/): $0.005 per call · about 25 posts per page
- [Flickr photo detail](https://okdata.online/apis/flickr/photos/get/): $0.005 per call
- [Flickr account photos](https://okdata.online/apis/flickr/users/photos/list/): $0.005 per call · about 25 posts per page
- [Flickr photos by tag](https://okdata.online/apis/flickr/tags/photos/list/): $0.022 per call · about 20 posts per page
- [A Flickr group's discussions](https://okdata.online/apis/flickr/groups/discussions/list/): $0.035 per call · about 20 posts per page
