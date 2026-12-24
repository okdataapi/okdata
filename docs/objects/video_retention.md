# VideoRetention

> A Douyin video's likes and drop-off over its length, stretch by stretch: the likes given while each stretch played and the plays that stopped in it.

Canonical page: https://okdata.online/docs/objects/video_retention/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `video_id` | string | The video ID. |
| `url` | string | The video on douyin.com. |
| `step` | integer \| null | How many seconds each point covers: 1, 2 or 3 (longer videos get longer stretches). |
| `points` | RetentionPoint[] | The stretches in order from the start, one point each. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

### RetentionPoint

| Field | Type | Description |
|---|---|---|
| `second` | integer | Where the stretch starts, in seconds from the start of the video. |
| `likes` | integer \| null | Likes given while the stretch played (0 where none were). |
| `exits` | integer \| null | Plays that stopped in the stretch. The last point counts the plays that reached the end; all of them added up are the plays the curve covers. |

## Endpoints that return a VideoRetention

- [Douyin video retention by second](https://okdata.online/apis/douyin/videos/retention/get/) (`douyin.get.video_retention`): $0.007 per call
