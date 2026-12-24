# Huxuan Channels video metrics API

> Performance of one WeChat Channels video on Tencent Huxuan by export ID: plays, likes, comments, shares and favourites.

Canonical page: https://okdata.online/apis/wechat_channels/huxuan/videos/get/

- **Endpoint**: `GET /v1/wechat_channels/huxuan/videos/get`
- **ID**: `wechat_channels.huxuan.videos.get`
- **Price**: $0.095 per call
- **Returns**: one Post object (`data.item`)
- **Status**: preview
- **Good for**: Content research

## Price

One call costs $0.095 and returns one post. 1,000 lookups cost $95.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The video's export ID (export/…): id in Huxuan video lists. (e.g. `export/UzFfBgAAxJSGGAh2RWzck8zT4DCMWdmDLYrHxZWJo4koHYTtuw`) |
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
curl -G "https://api.okdata.online/v1/wechat_channels/huxuan/videos/get" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=export/UzFfBgAAxJSGGAh2RWzck8zT4DCMWdmDLYrHxZWJo4koHYTtuw'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/wechat_channels/huxuan/videos/get",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "export/UzFfBgAAxJSGGAh2RWzck8zT4DCMWdmDLYrHxZWJo4koHYTtuw"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row["id"], row["metrics"]["likes"], row["text"][:60])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/wechat_channels/huxuan/videos/get');
url.searchParams.set('id', "export/UzFfBgAAxJSGGAh2RWzck8zT4DCMWdmDLYrHxZWJo4koHYTtuw");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row.id, row.metrics.likes, row.text.slice(0, 60));
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "wechat_channels.huxuan.videos.get",
    "id": "export/UzFfBgAAxJSGGAh2RWzck8zT4DCMWdmDLYrHxZWJo4koHYTtuw"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Huxuan Channels video metrics and list the five posts with the most likes, with links.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "15051893554318805499",
      "url": "https://wxapp.tc.qq.com/251/20302/stodownload?encfilekey=example",
      "type": "video",
      "title": null,
      "text": "两晚山里露营，装备清单都在这了 #露营 #户外装备",
      "lang": "zh",
      "published_at": "2026-11-02T09:30:00Z",
      "author": {
        "id": "v2_060000231003b20faec8c6e4811dc1d4c602ee30b0771bbcf220c67926bb76ab7702ac335a53@finder",
        "username": null,
        "name": "轻装徒步",
        "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
        "followers": null,
        "verified": true
      },
      "metrics": {
        "views": null,
        "likes": 48200,
        "comments": 1312,
        "shares": 2210,
        "favorites": 9650,
        "reposts": null
      },
      "images": [
        "https://wxapp.tc.qq.com/251/20304/stodownload?encfilekey=cover"
      ],
      "hashtags": [
        "露营",
        "户外装备"
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "wechat_channels.huxuan.videos.get",
    "result_status": "complete",
    "billing": {
      "amount": "0.095",
      "currency": "USD",
      "balance_after": "9.905"
    },
    "unavailable": {
      "metrics.views": "platform",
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

### How much does the Huxuan Channels video metrics API cost?

One call costs $0.095 and returns one post. 1,000 lookups cost $95.00. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Do I need a WeChat Channels account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from WeChat Channels; nothing is fetched with your own WeChat Channels account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if WeChat Channels does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More WeChat Channels endpoints

- [WeChat Channels video search](https://okdata.online/apis/wechat_channels/videos/search/): $0.095 per call · about 10 videos per page
- [WeChat Channels account search](https://okdata.online/apis/wechat_channels/users/search/): $0.022 per call · about 1 accounts per page
- [WeChat Channels account profile](https://okdata.online/apis/wechat_channels/users/get/): $0.022 per call
- [WeChat Channels account videos](https://okdata.online/apis/wechat_channels/users/videos/list/): $0.045 per call · about 15 videos per page
- [WeChat Channels video detail](https://okdata.online/apis/wechat_channels/videos/get/): $0.022 per call
- [WeChat Channels video comments](https://okdata.online/apis/wechat_channels/videos/comments/list/): $0.022 per call · about 25 comments per page
- [WeChat Channels comment replies](https://okdata.online/apis/wechat_channels/comments/replies/list/): $0.022 per call · about 20 comments per page
- [WeChat Channels live replays](https://okdata.online/apis/wechat_channels/users/live_replays/list/): $0.022 per call · about 48 posts per page
- [WeChat Channels video share link](https://okdata.online/apis/wechat_channels/videos/share_link/get/): $0.022 per call
- [WeChat Channels account collections](https://okdata.online/apis/wechat_channels/users/collections/list/): $0.022 per call · about 7 results per page
- [WeChat Channels collection videos](https://okdata.online/apis/wechat_channels/collections/videos/list/): $0.022 per call · about 20 videos per page
- [WeChat Channels video stats](https://okdata.online/apis/wechat_channels/videos/metrics/): $0.022 per call
- [Huxuan Channels creator profile](https://okdata.online/apis/wechat_channels/huxuan/creators/get/): $0.095 per call
- [Huxuan Channels creator videos](https://okdata.online/apis/wechat_channels/huxuan/creators/videos/list/): $0.19 per call · about 20 videos per page
- [Huxuan hot Channels videos](https://okdata.online/apis/wechat_channels/huxuan/videos/trending/): $0.095 per call · about 48 videos per page
- [WeChat Channels account live status](https://okdata.online/apis/wechat_channels/live/users/get/): $0.022 per call
- [WeChat Channels live room](https://okdata.online/apis/wechat_channels/live/rooms/get/): $0.022 per call
- [WeChat Channels: search one account's videos](https://okdata.online/apis/wechat_channels/users/videos/search/): $0.022 per call · about 20 videos per page
- [WeChat Channels video file](https://okdata.online/apis/wechat_channels/videos/media/get/): $0.022 per call
- [WeChat Channels video transcript](https://okdata.online/apis/wechat_channels/videos/transcript/get/): $0.19 per call
