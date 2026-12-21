# Danmaku

> A bullet comment shown over a video at a moment of playback.

Canonical page: https://okdata.online/docs/objects/danmaku/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `id` | string | Danmaku ID. |
| `video_id` | string | The video (BV ID). |
| `text` | string | What it says. |
| `position_s` | number \| null | Seconds into the video when it shows. |
| `published_at` | string \| null | When it was sent. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a Danmaku

- [Bilibili danmaku](https://okdata.online/apis/bilibili/videos/danmaku/list/) (`bilibili.list.video_danmaku`): $0.075 per call
- [Douyin video bullet comments](https://okdata.online/apis/douyin/videos/danmaku/list/) (`douyin.list.video_danmaku`): $0.0025 per call · about 50 results per page
