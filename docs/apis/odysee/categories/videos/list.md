# Odysee videos by category API

> Videos from the channels Odysee features in one of its 15 categories (technology, news and politics, gaming, music…), in one of 9 language editions, trending first unless sort says otherwise, 20 a page: title, description, the channel as its @name (what odysee.list.channel_videos takes), reposts, length (ext.duration_seconds), languages, tags, whether it costs money to watch (ext.paid), thumbnail, time and link.

Canonical page: https://okdata.online/apis/odysee/categories/videos/list/

- **Endpoint**: `GET /v1/odysee/list/category_videos`
- **ID**: `odysee.list.category_videos`
- **Price**: $0.028 per call · about 20 videos per page
- **Returns**: a page of about 20 videos (`data.items`, Post objects)
- **Status**: preview
- **Good for**: Content research, Trend research

## Price

One call costs $0.028 and returns one page of about 20 videos. Collecting 1,000 videos takes about 50 calls, $1.40 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `category` | string: technology / news_and_politics / gaming / music / comedy / education / finance / lifestyle / pop_culture / sports / art / spirituality / spooky / universe / primary_content | yes |  | One of Odysee's 15 categories: technology, news_and_politics, gaming, music, comedy, education, finance, lifestyle, pop_culture, sports, art, spirituality, spooky, universe or primary_content. (e.g. `technology`) |
| `language` | string: en / es / fr / de / it / ru / hi / zh / pt | no | `en` | The category's language edition: en (the default), es, fr, de, it, ru, hi, zh or pt. |
| `sort` | string: trending / newest / popular | no | `trending` | Order: trending (the default), newest, or popular (most backed by viewers). |
| `cursor` | string | no |  | Opaque cursor from page.next_cursor of the previous call. Each page is a separate call. |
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
curl -G "https://api.okdata.online/v1/odysee/list/category_videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'category=technology'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/odysee/list/category_videos",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"category": "technology"},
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
const url = new URL('https://api.okdata.online/v1/odysee/list/category_videos');
url.searchParams.set('category', "technology");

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
    "capability": "odysee.list.category_videos",
    "category": "technology"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Odysee videos by category and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "7a416c44a6888d94fe045241bbac055c726332aa",
        "url": "https://odysee.com/@lbry:3f/odysee:7a",
        "type": "video",
        "title": "Introducing Odysee: A Short Video",
        "text": "",
        "lang": "en",
        "published_at": "2026-11-02T09:30:00Z",
        "author": {
          "id": "3fda836a92faaceedfe398225fb9b2ee2ed1f01a",
          "username": "@lbry",
          "name": "@lbry",
          "avatar_url": null,
          "followers": null,
          "verified": null
        },
        "metrics": {
          "views": 1250000,
          "likes": 48200,
          "comments": null,
          "shares": null,
          "favorites": null,
          "reposts": null
        },
        "images": null,
        "hashtags": [
          "media",
          "tech",
          "video"
        ]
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
    "capability": "odysee.list.category_videos",
    "result_status": "complete",
    "billing": {
      "amount": "0.028",
      "currency": "USD",
      "balance_after": "9.972"
    },
    "unavailable": {
      "metrics.comments": "platform",
      "metrics.shares": "platform",
      "metrics.favorites": "platform",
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

### How much does the Odysee videos by category API cost?

One call costs $0.028 and returns one page of about 20 videos. Collecting 1,000 videos takes about 50 calls, $1.40 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.028.

### Do I need a Odysee account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Odysee; nothing is fetched with your own Odysee account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Odysee does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Odysee endpoints

- [Odysee videos by tag](https://okdata.online/apis/odysee/tags/videos/list/): $0.0035 per call · about 20 videos per page
- [Odysee video search](https://okdata.online/apis/odysee/videos/search/): $0.0035 per call · about 20 videos per page
- [Odysee trending videos](https://okdata.online/apis/odysee/videos/trending/): $0.0035 per call · about 20 videos per page
- [An Odysee channel's videos](https://okdata.online/apis/odysee/channels/videos/list/): $0.075 per call · about 20 videos per page
- [Odysee channel search](https://okdata.online/apis/odysee/channels/search/): $0.028 per call · about 20 accounts per page
- [Odysee live now](https://okdata.online/apis/odysee/streams/trending/): $0.028 per call · about 20 results per page
- [Odysee related videos](https://okdata.online/apis/odysee/videos/related/): $0.045 per call · about 30 videos per page
- [Odysee video details](https://okdata.online/apis/odysee/videos/get/): $0.0025 per call
