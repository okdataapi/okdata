# Transcript

> Timed text of a video.

Canonical page: https://okdata.online/docs/objects/transcript/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `video_id` | string | ID of the video. |
| `lang` | string | Language of this transcript. |
| `segments` | Segment[] | Timed segments in order. |
| `text` | string | All segments joined as plain text. |

### Segment

| Field | Type | Description |
|---|---|---|
| `start` | number | Start, in seconds from the beginning. |
| `end` | number | End, in seconds from the beginning. |
| `text` | string | What is said in this segment. |

## Endpoints that return a Transcript

- [YouTube video transcript](https://okdata.online/apis/youtube/videos/transcript/get/) (`youtube.get.video_transcript`): $0.005 per call
- [Instagram reel transcript](https://okdata.online/apis/instagram/posts/transcript/get/) (`instagram.get.post_transcript`): $0.005 per call
- [Reddit video transcript](https://okdata.online/apis/reddit/posts/transcript/get/) (`reddit.get.post_transcript`): $0.005 per call
- [TikTok video transcript](https://okdata.online/apis/tiktok/videos/transcript/get/) (`tiktok.get.video_transcript`): $0.0025 per call
- [Bilibili video subtitles](https://okdata.online/apis/bilibili/videos/transcript/get/) (`bilibili.get.video_transcript`): $0.005 per call
- [Douyin video transcript](https://okdata.online/apis/douyin/videos/transcript/get/) (`douyin.get.video_transcript`): $0.06 per call
- [RedNote video transcript](https://okdata.online/apis/xiaohongshu/videos/transcript/get/) (`xiaohongshu.get.video_transcript`): $0.095 per call
- [Kuaishou video transcript](https://okdata.online/apis/kuaishou/videos/transcript/get/) (`kuaishou.get.video_transcript`): $0.06 per call
- [Weibo video transcript](https://okdata.online/apis/weibo/videos/transcript/get/) (`weibo.videos.transcript.get`): $0.06 per call
- [Toutiao video transcript](https://okdata.online/apis/toutiao/videos/transcript/get/) (`toutiao.videos.transcript.get`): $0.06 per call
- [Xigua video transcript](https://okdata.online/apis/xigua/videos/transcript/get/) (`xigua.videos.transcript.get`): $0.06 per call
- [Bilibili video speech to text](https://okdata.online/apis/bilibili/videos/asr/get/) (`bilibili.videos.asr.get`): $0.06 per call
- [TikTok video speech to text](https://okdata.online/apis/tiktok/videos/asr/get/) (`tiktok.videos.asr.get`): $0.06 per call
- [X video transcript](https://okdata.online/apis/x/posts/transcript/get/) (`x.get.post_transcript`): $0.06 per call
- [Xiaoyuzhou episode transcript](https://okdata.online/apis/xiaoyuzhou/episodes/transcript/get/) (`xiaoyuzhou.episodes.transcript.get`): $0.016 per started 10 minutes of audio · at most $0.288 per call
- [Apple Podcasts episode transcript](https://okdata.online/apis/apple_podcasts/episodes/transcript/get/) (`apple_podcasts.episodes.transcript.get`): $0.016 per started 10 minutes of audio · at most $0.288 per call
- [Spotify song lyrics](https://okdata.online/apis/spotify/tracks/lyrics/get/) (`spotify.get.track_lyrics`): $0.0025 per call
- [Facebook video transcript](https://okdata.online/apis/facebook/videos/transcript/get/) (`facebook.videos.transcript.get`): $0.005 per call
- [Meta ad video transcript](https://okdata.online/apis/meta/ads/transcript/get/) (`meta.get.ad_transcript`): $0.005 per call
- [LinkedIn video transcript](https://okdata.online/apis/linkedin/posts/transcript/get/) (`linkedin.get.post_transcript`): $0.005 per call
- [WeChat Channels video transcript](https://okdata.online/apis/wechat_channels/videos/transcript/get/) (`wechat_channels.get.video_transcript`): $0.19 per call
