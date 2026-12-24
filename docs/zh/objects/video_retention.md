# VideoRetention

> 一条抖音视频从头到尾分段的点赞和流失：每一段播放时收到的点赞数，以及在这一段停止观看的播放次数。

网页版：https://okdata.online/zh/docs/objects/video_retention/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `video_id` | string | 视频 ID。 |
| `url` | string | 视频在 douyin.com 的链接。 |
| `step` | integer \| null | 每个点覆盖的秒数：1、2 或 3（视频越长每段越长）。 |
| `points` | RetentionPoint[] | 从开头起按顺序的各段，每段一个点。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

### RetentionPoint

| 字段 | 类型 | 说明 |
|---|---|---|
| `second` | integer | 这一段的起点，距视频开头的秒数。 |
| `likes` | integer \| null | 这一段播放时收到的点赞数（没有点赞为 0）。 |
| `exits` | integer \| null | 在这一段停止观看的播放次数。最后一个点是看到结尾的播放次数；全部相加就是这条曲线统计的播放次数。 |

## 返回 VideoRetention 的接口

- [抖音视频逐秒留存](https://okdata.online/zh/apis/douyin/videos/retention/get/) (`douyin.get.video_retention`): $0.007/次
