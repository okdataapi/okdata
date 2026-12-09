# B站 API

> 视频、评论、直播和热门榜。

网页版：https://okdata.online/zh/apis/bilibili/

20 个接口，每次 $0.002 到 $0.058。地区：中国大陆。不需要B站账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [B站视频搜索](https://okdata.online/zh/apis/bilibili/videos/search/) | `bilibili.videos.search` | Post[] | $0.002/次 · 每页约 20 条视频 |
| [B站视频详情](https://okdata.online/zh/apis/bilibili/videos/get/) | `bilibili.videos.get` | Post | $0.002/次 |
| [B站视频评论](https://okdata.online/zh/apis/bilibili/videos/comments/list/) | `bilibili.videos.comments.list` | Comment[] | $0.002/次 · 每页约 20 条评论 |
| [B站热搜榜](https://okdata.online/zh/apis/bilibili/trends/list/) | `bilibili.trends.list` | Trend[] | $0.002/次 · 每页约 50 条榜单 |
| [B站用户资料](https://okdata.online/zh/apis/bilibili/users/get/) | `bilibili.users.get` | Account | $0.002/次 |
| [B站用户投稿](https://okdata.online/zh/apis/bilibili/users/videos/list/) | `bilibili.users.videos.list` | Post[] | $0.002/次 · 每页约 30 条视频 |
| [B站评论回复](https://okdata.online/zh/apis/bilibili/comments/replies/list/) | `bilibili.comments.replies.list` | Comment[] | $0.002/次 · 每页约 20 条评论 |
| [B站综合热门](https://okdata.online/zh/apis/bilibili/videos/trending/) | `bilibili.videos.trending` | Post[] | $0.002/次 · 每页约 20 条视频 |
| [B 站花火 UP 主搜索](https://okdata.online/zh/apis/bilibili/huahuo/creators/search/) | `bilibili.huahuo.creators.search` | Creator[] | $0.024/次 · 每页约 20 位达人 |
| [B 站花火 UP 主商业资料](https://okdata.online/zh/apis/bilibili/huahuo/creators/get/) | `bilibili.huahuo.creators.get` | Creator | $0.012/次 |
| [B 站花火 UP 主粉丝趋势](https://okdata.online/zh/apis/bilibili/huahuo/creators/followers/history/) | `bilibili.huahuo.creators.followers.history` | FollowerHistory | $0.012/次 |
| [B 站花火相似 UP 主](https://okdata.online/zh/apis/bilibili/huahuo/creators/similar/) | `bilibili.huahuo.creators.similar` | Creator[] | $0.012/次 · 每页约 20 位达人 |
| [B 站花火 UP 主榜单](https://okdata.online/zh/apis/bilibili/huahuo/creators/rankings/) | `bilibili.huahuo.creators.rankings` | Creator[] | $0.012/次 · 每页约 50 位达人 |
| [B站直播间信息](https://okdata.online/zh/apis/bilibili/live/rooms/get/) | `bilibili.live.rooms.get` | LiveRoom | $0.002/次 |
| [B站用户开播状态](https://okdata.online/zh/apis/bilibili/live/users/get/) | `bilibili.live.users.get` | LiveRoom | $0.002/次 |
| [B站弹幕](https://okdata.online/zh/apis/bilibili/videos/danmaku/list/) | `bilibili.videos.danmaku.list` | Danmaku[] | $0.058/次 · 每页约 20 条结果 |
| [B站视频字幕](https://okdata.online/zh/apis/bilibili/videos/transcript/get/) | `bilibili.videos.transcript.get` | Transcript | $0.004/次 |
| [B站视频语音转文字](https://okdata.online/zh/apis/bilibili/videos/asr/get/) | `bilibili.videos.asr.get` | Transcript | $0.046/次 |
| [B站用户搜索](https://okdata.online/zh/apis/bilibili/users/search/) | `bilibili.users.search` | Account[] | $0.002/次 · 每页约 20 个账号 |
| [B站视频音频流地址](https://okdata.online/zh/apis/bilibili/videos/media/get/) | `bilibili.videos.media.get` | PostMedia | $0.004/次 |

## 适合做什么

- 内容调研: `bilibili.videos.search`, `bilibili.users.videos.list`, `bilibili.videos.trending`, `bilibili.videos.danmaku.list`, `bilibili.videos.transcript.get`, `bilibili.videos.asr.get`, `bilibili.videos.media.get`
- 竞品监控: `bilibili.videos.get`, `bilibili.users.get`, `bilibili.users.videos.list`, `bilibili.huahuo.creators.followers.history`, `bilibili.live.rooms.get`, `bilibili.live.users.get`, `bilibili.users.search`
- 口碑分析: `bilibili.videos.comments.list`, `bilibili.comments.replies.list`, `bilibili.videos.danmaku.list`
- 热点研究: `bilibili.trends.list`, `bilibili.videos.trending`
- 找博主: `bilibili.users.get`, `bilibili.huahuo.creators.search`, `bilibili.huahuo.creators.get`, `bilibili.huahuo.creators.followers.history`, `bilibili.huahuo.creators.similar`, `bilibili.huahuo.creators.rankings`, `bilibili.users.search`
- 视频转文字: `bilibili.videos.transcript.get`, `bilibili.videos.asr.get`
