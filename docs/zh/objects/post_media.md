# PostMedia

> 作品视频、音频和图片的下载地址：每个文件的链接、备用链接、尺寸和清晰度。链接会过期，多数几小时内失效。

网页版：https://okdata.online/zh/docs/objects/post_media/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `post_id` | string | 查询的作品 ID。 |
| `url` | string \| null | 作品页面地址。 |
| `type` | string | video：视频作品；image：图文作品（图片，以及实况图里的短视频）。 |
| `title` | string \| null | 作品标题或文案，平台原文。 |
| `duration_seconds` | number \| null | 视频时长（秒）；图文为 null。 |
| `cover_url` | string \| null | 封面图（同样会过期）。 |
| `files` | MediaFile[] | 文件列表：视频按清晰度从高到低，然后是单独音轨，再是按顺序排列的图片。 |
| `referer` | string \| null | 下载时把它作为 Referer 请求头发送（不带会被拒绝）；不需要时为 null。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

### MediaFile

| 字段 | 类型 | 说明 |
|---|---|---|
| `kind` | string | video：一个清晰度的视频（除非另有单独音轨，否则带声音）；audio：单独的音轨；image：一张图片。 |
| `url` | string | 文件地址。带签名，会过期，请尽快下载。 |
| `backup_urls` | string[] \| null | 同一文件的备用地址，url 打不开时依次尝试。 |
| `width` | integer \| null | 宽（像素）。 |
| `height` | integer \| null | 高（像素）。 |
| `bitrate` | integer \| null | 码率（比特每秒，有的话）。 |
| `quality` | string \| null | 平台给这个清晰度的名称（有的话）。 |
| `size_bytes` | integer \| null | 文件大小（字节，有的话）。 |

## 返回 PostMedia 的接口

- [抖音视频/图集文件地址](https://okdata.online/zh/apis/douyin/videos/media/get/) (`douyin.get.video_media`): $0.0025/次
- [快手视频文件地址](https://okdata.online/zh/apis/kuaishou/videos/media/get/) (`kuaishou.get.video_media`): $0.0025/次
- [微博视频/图片文件地址](https://okdata.online/zh/apis/weibo/posts/media/get/) (`weibo.get.post_media`): $0.0025/次
- [B站视频音频流地址](https://okdata.online/zh/apis/bilibili/videos/media/get/) (`bilibili.get.video_media`): $0.005/次
- [TikTok 视频文件地址](https://okdata.online/zh/apis/tiktok/videos/media/get/) (`tiktok.get.video_media`): $0.0025/次
- [Instagram 帖子/Reel 文件地址](https://okdata.online/zh/apis/instagram/posts/media/get/) (`instagram.get.post_media`): $0.005/次
- [小红书图文笔记图片地址](https://okdata.online/zh/apis/xiaohongshu/notes/media/get/) (`xiaohongshu.get.note_media`): $0.06/次
- [小红书视频笔记文件地址](https://okdata.online/zh/apis/xiaohongshu/videos/media/get/) (`xiaohongshu.get.video_media`): $0.06/次
- [视频号视频文件地址](https://okdata.online/zh/apis/wechat_channels/videos/media/get/) (`wechat_channels.get.video_media`): $0.022/次
- [西瓜视频文件地址](https://okdata.online/zh/apis/xigua/videos/media/get/) (`xigua.get.video_media`): $0.0025/次
