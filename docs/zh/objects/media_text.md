# MediaText

> 从内容画面里读出的文字：图文笔记每张图上的字，或视频画面上出现的字（带时间）。

网页版：https://okdata.online/zh/docs/objects/media_text/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `post_id` | string | 查询的笔记或视频 ID。 |
| `source` | string | images：图文笔记，每张有字的图一段。frames：视频，画面上同一段文字连续出现的时间算一段。 |
| `title` | string \| null | 内容自带的标题，平台原文。 |
| `description` | string \| null | 内容自带的正文/文案，平台原文。 |
| `blocks` | TextBlock[] | 逐张图或按时间读出的文字；没有字的图和画面不列出。 |
| `text` | string | 全部文字段用换行拼起来。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

### TextBlock

| 字段 | 类型 | 说明 |
|---|---|---|
| `index` | integer \| null | 第几张图，从 0 开始，按笔记里的顺序；视频画面为 null。 |
| `image_url` | string \| null | 被读取的图片；视频画面为 null。 |
| `start` | number \| null | 文字在视频里出现的秒数；图片为 null。 |
| `end` | number \| null | 文字最后一次出现的秒数；图片为 null。 |
| `text` | string | 读出的文字，保留换行。 |

## 返回 MediaText 的接口

- [小红书图文笔记图片取文字](https://okdata.online/zh/apis/xiaohongshu/notes/text/get/) (`xiaohongshu.notes.text.get`): $0.059/次
- [抖音图文作品图片取文字](https://okdata.online/zh/apis/douyin/notes/text/get/) (`douyin.notes.text.get`): $0.007/次
- [小红书视频画面文字](https://okdata.online/zh/apis/xiaohongshu/videos/screen_text/get/) (`xiaohongshu.videos.screen_text.get`): $0.052/次
- [抖音视频画面文字](https://okdata.online/zh/apis/douyin/videos/screen_text/get/) (`douyin.videos.screen_text.get`): $0.011/次
