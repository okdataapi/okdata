# Xigua Video files API

> Where a Xigua video's files can be downloaded, by ID or link: each rendition it offers (such as 360p, 480p and 720p) with its width, height, bitrate and size, and the cover and length. The links expire, mostly within hours: download soon after asking.

Canonical page: https://okdata.online/apis/xigua/videos/media/get/

- **Endpoint**: `GET /v1/xigua/get/video_media`
- **ID**: `xigua.get.video_media`
- **Price**: $0.0025 per call
- **Returns**: one PostMedia object (`data.item`)
- **Status**: preview
- **Good for**: Content research

## Price

One call costs $0.0025 and returns one post_media. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `id` | string | no |  | The video ID: the digits in its ixigua.com link (the same ID as on Toutiao). Give id or url. (e.g. `7709330516603961894`) |
| `url` | string | no |  | Its ixigua.com link (or the same video's toutiao.com/video/ link); the ID is read from it. Short v.ixigua.com share links are not read. (e.g. `https://www.ixigua.com/7709330516603961894`) |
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
curl -G "https://api.okdata.online/v1/xigua/get/video_media" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=7709330516603961894'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/xigua/get/video_media",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "7709330516603961894"},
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
const url = new URL('https://api.okdata.online/v1/xigua/get/video_media');
url.searchParams.set('id', "7709330516603961894");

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
    "capability": "xigua.get.video_media",
    "id": "7709330516603961894"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use Xigua Video files and sum up what comes back.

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
    "capability": "xigua.get.video_media",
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

### How much does the Xigua Video files API cost?

One call costs $0.0025 and returns one post_media. 1,000 lookups cost $2.50. A lookup that reached the platform is charged even when it is not found or the platform fails; calls stopped before reaching the platform are free.

### Can I pass a share link instead of an ID?

Yes. Put the link in url and okdata reads the ID from it. Short share links work too.

### Do I need a Xigua Video account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from Xigua Video; nothing is fetched with your own Xigua Video account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if Xigua Video does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More Xigua Video endpoints

- [Xigua Video search](https://okdata.online/apis/xigua/videos/search/): $0.0025 per call · about 10 videos per page
- [Xigua Video detail](https://okdata.online/apis/xigua/videos/get/): $0.005 per call
- [Xigua Video comments](https://okdata.online/apis/xigua/videos/comments/list/): $0.0025 per call · about 20 comments per page
- [Xigua Video creator profile](https://okdata.online/apis/xigua/users/get/): $0.0025 per call
- [Xigua Video creator videos](https://okdata.online/apis/xigua/users/videos/list/): $0.0025 per call · about 30 videos per page
- [Xigua video transcript](https://okdata.online/apis/xigua/videos/transcript/get/): $0.06 per call
