# Transcript

> 带时间戳的视频文字。

网页版：https://okdata.online/zh/docs/objects/transcript/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `video_id` | string | 视频 ID。 |
| `lang` | string | 字幕语言。 |
| `segments` | Segment[] | 按时间排列的字幕段。 |
| `text` | string | 全部字幕拼成的纯文本。 |

### Segment

| 字段 | 类型 | 说明 |
|---|---|---|
| `start` | number | 开始时间，单位秒。 |
| `end` | number | 结束时间，单位秒。 |
| `text` | string | 这一段说的话。 |

## 返回 Transcript 的接口

- [YouTube 视频字幕](https://okdata.online/zh/apis/youtube/videos/transcript/get/) (`youtube.get.video_transcript`): $0.005/次
- [Instagram 视频字幕](https://okdata.online/zh/apis/instagram/posts/transcript/get/) (`instagram.get.post_transcript`): $0.005/次
- [Reddit 视频字幕](https://okdata.online/zh/apis/reddit/posts/transcript/get/) (`reddit.get.post_transcript`): $0.005/次
- [TikTok 视频字幕](https://okdata.online/zh/apis/tiktok/videos/transcript/get/) (`tiktok.get.video_transcript`): $0.0025/次
- [B站视频字幕](https://okdata.online/zh/apis/bilibili/videos/transcript/get/) (`bilibili.get.video_transcript`): $0.005/次
- [抖音视频转文字](https://okdata.online/zh/apis/douyin/videos/transcript/get/) (`douyin.get.video_transcript`): $0.06/次
- [小红书视频转文字](https://okdata.online/zh/apis/xiaohongshu/videos/transcript/get/) (`xiaohongshu.get.video_transcript`): $0.095/次
- [快手视频转文字](https://okdata.online/zh/apis/kuaishou/videos/transcript/get/) (`kuaishou.get.video_transcript`): $0.06/次
- [微博视频转文字](https://okdata.online/zh/apis/weibo/videos/transcript/get/) (`weibo.videos.transcript.get`): $0.06/次
- [今日头条视频转文字](https://okdata.online/zh/apis/toutiao/videos/transcript/get/) (`toutiao.videos.transcript.get`): $0.06/次
- [西瓜视频转文字](https://okdata.online/zh/apis/xigua/videos/transcript/get/) (`xigua.videos.transcript.get`): $0.06/次
- [B站视频语音转文字](https://okdata.online/zh/apis/bilibili/videos/asr/get/) (`bilibili.videos.asr.get`): $0.06/次
- [TikTok 视频语音转文字](https://okdata.online/zh/apis/tiktok/videos/asr/get/) (`tiktok.videos.asr.get`): $0.06/次
- [X 视频转文字](https://okdata.online/zh/apis/x/posts/transcript/get/) (`x.get.post_transcript`): $0.06/次
- [小宇宙单集转文字](https://okdata.online/zh/apis/xiaoyuzhou/episodes/transcript/get/) (`xiaoyuzhou.episodes.transcript.get`): 每开始 10 分钟 $0.016 · 每次最多 $0.288
- [Apple 播客单集转文字](https://okdata.online/zh/apis/apple_podcasts/episodes/transcript/get/) (`apple_podcasts.episodes.transcript.get`): 每开始 10 分钟 $0.016 · 每次最多 $0.288
- [Spotify 歌词](https://okdata.online/zh/apis/spotify/tracks/lyrics/get/) (`spotify.get.track_lyrics`): $0.0025/次
- [Facebook 视频字幕](https://okdata.online/zh/apis/facebook/videos/transcript/get/) (`facebook.videos.transcript.get`): $0.005/次
- [Meta 广告视频字幕](https://okdata.online/zh/apis/meta/ads/transcript/get/) (`meta.get.ad_transcript`): $0.005/次
- [LinkedIn 视频字幕](https://okdata.online/zh/apis/linkedin/posts/transcript/get/) (`linkedin.get.post_transcript`): $0.005/次
- [视频号视频转文字](https://okdata.online/zh/apis/wechat_channels/videos/transcript/get/) (`wechat_channels.get.video_transcript`): $0.19/次
