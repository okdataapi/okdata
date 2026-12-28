# Kuaishou video files API

> Where a Kuaishou video's files can be downloaded, by ID or share link: each rendition with its size and bitrate, mirror links, the cover and length. The links expire, mostly within hours: download soon after asking.

Canonical page: https://okdata.online/apis/kuaishou/videos/media/get/

- **Endpoint**: `GET /v1/kuaishou/get/video_media`
- **ID**: `kuaishou.get.video_media`
- **Price**: $0.0025 per call
- **Returns**: one PostMedia object (`data.item`)
- **Status**: preview
- **Good for**: Content research

## Price

One call costs $0.0025 and returns one post_media. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | The video ID: the 3x… part of a kuaishou.com/short-video/<id> link. Give id or url. (e.g. `3xv88urbnic5abk`) |
| `url` | string | no |  | A share link or page URL; the ID is read from it. (e.g. `https://v.kuaishou.com/xxxxxx`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

Give id or url; one of the two is enough. 
cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [PostMedia](https://okdata.online/docs/objects/post_media/).

| Field | Type | Description |
|---|---|---|
| `post_id` | string | The post or video ID asked for. |
| `url` | string \| null | The post's page. |
| `type` | string | video: a video post; image: an image post (its images, and the clips of any live photos). |
| `title` | string \| null | The post's title or caption, as the platform gives it. |
| `duration_seconds` | number \| null | The video's length in seconds; null for image posts. |
| `cover_url` | string \| null | Cover image (it expires too). |
| `files` | MediaFile[] | The files: video renditions best first, then audio tracks, then images in the post's order. |
| `referer` | string \| null | Send this as the Referer header when downloading (the host refuses requests without it); null when none is needed. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/kuaishou/get/video_media" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=3xv88urbnic5abk'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/kuaishou/get/video_media",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "3xv88urbnic5abk"},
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
const url = new URL('https://api.okdata.online/v1/kuaishou/get/video_media');
url.searchParams.set('id', "3xv88urbnic5abk");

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
    "capability": "kuaishou.get.video_media",
    "id": "3xv88urbnic5abk"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Kuaishou video files and sum up what comes back.

## Response example

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "post_id": "7616698712974233253",
      "url": "https://www.douyin.com/video/7616698712974233253",
      "type": "video",
      "title": "三天两晚怎么收拾行李",
      "duration_seconds": 42.7,
      "cover_url": "https://p3-sign.douyinpic.com/cover.webp",
      "files": [
        {
          "kind": "video",
          "url": "https://v3-dy-o.zjcdn.com/video/tos/cn/video.mp4",
          "backup_urls": null,
          "width": 720,
          "height": 1280,
          "bitrate": 475143,
          "quality": "720p",
          "size_bytes": 2536195
        }
      ],
      "referer": "https://www.bilibili.com/"
    }
  },
  "warnings": [],
  "meta": {
    "capability": "kuaishou.get.video_media",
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

### How much does the Kuaishou video files API cost?

One call costs $0.0025 and returns one post_media. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

### Do I need a Kuaishou account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Kuaishou; nothing is fetched with your own Kuaishou account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Kuaishou does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Kuaishou endpoints

- [Kuaishou video search](https://okdata.online/apis/kuaishou/videos/search/): $0.022 per call · about 10 videos per page
- [Kuaishou video detail](https://okdata.online/apis/kuaishou/videos/get/): $0.0025 per call
- [Kuaishou video comments](https://okdata.online/apis/kuaishou/videos/comments/list/): $0.0025 per call · about 20 comments per page
- [Kuaishou comment replies](https://okdata.online/apis/kuaishou/comments/replies/list/): $0.0025 per call · about 20 comments per page
- [Kuaishou account profile](https://okdata.online/apis/kuaishou/users/get/): $0.022 per call
- [Kuaishou account search](https://okdata.online/apis/kuaishou/users/search/): $0.022 per call · about 20 accounts per page
- [Kuaishou account videos](https://okdata.online/apis/kuaishou/users/videos/list/): $0.022 per call · about 20 videos per page
- [Kuaishou hot list](https://okdata.online/apis/kuaishou/trends/list/): $0.0025 per call · about 51 board entries per page
- [Kuaishou account live status](https://okdata.online/apis/kuaishou/live/users/get/): $0.0025 per call
- [Kuaishou live boards](https://okdata.online/apis/kuaishou/live/rooms/trending/): $0.0025 per call · about 50 results per page
- [Kuaishou shopping board: hot products](https://okdata.online/apis/kuaishou/live/products/trending/): $0.0025 per call · about 50 products per page
- [Kuaishou video transcript](https://okdata.online/apis/kuaishou/videos/transcript/get/): $0.06 per call
- [Kuaishou themed hot boards](https://okdata.online/apis/kuaishou/hotspots/list/): $0.0025 per call · about 50 board entries per page
- [Kuaishou brand board](https://okdata.online/apis/kuaishou/brands/trending/): $0.0025 per call · about 50 board entries per page
- [Kuaishou music chart](https://okdata.online/apis/kuaishou/music/trending/): $0.0025 per call · about 25 results per page
- [Kuaishou live room search](https://okdata.online/apis/kuaishou/live/search/): $0.022 per call · about 10 results per page
- [Kuaishou hot people board](https://okdata.online/apis/kuaishou/users/trending/): $0.0025 per call · about 50 accounts per page
- [Kuaishou featured feed](https://okdata.online/apis/kuaishou/home/videos/list/): $0.0025 per call · about 4 videos per page
- [Kuaishou music search](https://okdata.online/apis/kuaishou/music/search/): $0.022 per call · about 48 results per page
- [Kuaishou picture post search](https://okdata.online/apis/kuaishou/images/search/): $0.022 per call · about 20 posts per page
- [Kuaishou shop product](https://okdata.online/apis/kuaishou/products/get/): $0.035 per call
- [Kuaishou product photo reviews](https://okdata.online/apis/kuaishou/products/reviews/list/): $0.035 per call · about 10 reviews per page
- [Kuaishou shop profile](https://okdata.online/apis/kuaishou/shops/get/): $0.012 per call
