# Danmaku

> 视频播放到某一刻时飘过的一条弹幕。

网页版：https://okdata.online/zh/docs/objects/danmaku/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 弹幕 ID。 |
| `video_id` | string | 视频 ID（BV 号）。 |
| `text` | string | 弹幕内容。 |
| `position_s` | number \| null | 出现在视频第几秒。 |
| `published_at` | string \| null | 发送时间。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 Danmaku 的接口

- [B站弹幕](https://okdata.online/zh/apis/bilibili/videos/danmaku/list/) (`bilibili.list.video_danmaku`): $0.075/次
- [抖音视频弹幕](https://okdata.online/zh/apis/douyin/videos/danmaku/list/) (`douyin.list.video_danmaku`): $0.0025/次 · 每页约 50 条结果
