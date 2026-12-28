# Account

> 博主、品牌或个人账号。

网页版：https://okdata.online/zh/docs/objects/account/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 账号在平台上的 ID。 |
| `url` | string | 主页链接。 |
| `username` | string \| null | 用户名（平台有的话）。 |
| `name` | string | 昵称。 |
| `bio` | string \| null | 简介。 |
| `avatar_url` | string \| null | 头像图片地址。 |
| `verified` | boolean \| null | 平台是否显示认证标识。 |
| `followers` | integer \| null | 粉丝数。 |
| `following` | integer \| null | 关注数。 |
| `posts` | integer \| null | 发布的作品、笔记或文章数。 |
| `likes` | integer \| null | 累计获赞（平台展示的话）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 返回 Account 的接口

- [抖音账号信息](https://okdata.online/zh/apis/douyin/users/get/) (`douyin.get.user`): $0.0025/次
- [小红书博主信息](https://okdata.online/zh/apis/xiaohongshu/users/get/) (`xiaohongshu.get.user`): $0.022/次
- [公众号搜索](https://okdata.online/zh/apis/wechat_mp/accounts/search/) (`wechat_mp.search.accounts`): $0.064/条 · 每次最多 $0.64
- [微博账号信息](https://okdata.online/zh/apis/weibo/users/get/) (`weibo.get.user`): $0.0025/次
- [TikTok 账号信息](https://okdata.online/zh/apis/tiktok/users/get/) (`tiktok.get.user`): $0.0025/次
- [X 账号信息](https://okdata.online/zh/apis/x/users/get/) (`x.get.user`): $0.0035/条 · 每次最多 $0.35
- [Instagram 账号信息](https://okdata.online/zh/apis/instagram/users/get/) (`instagram.get.user`): $0.005/次
- [Instagram 账号搜索](https://okdata.online/zh/apis/instagram/users/search/) (`instagram.search.users`): $0.0025/次 · 每页约 20 个账号
- [Reddit 社区资料](https://okdata.online/zh/apis/reddit/subreddits/get/) (`reddit.get.subreddit`): $0.0025/次
- [Reddit 用户资料](https://okdata.online/zh/apis/reddit/users/get/) (`reddit.get.user`): $0.0025/次
- [Reddit 用户活跃社区](https://okdata.online/zh/apis/reddit/users/subreddits/list/) (`reddit.list.user_subreddits`): $0.0025/次 · 每页约 30 个账号
- [快手账号信息](https://okdata.online/zh/apis/kuaishou/users/get/) (`kuaishou.get.user`): $0.022/次
- [快手账号搜索](https://okdata.online/zh/apis/kuaishou/users/search/) (`kuaishou.search.users`): $0.022/次 · 每页约 20 个账号
- [知乎用户资料](https://okdata.online/zh/apis/zhihu/users/get/) (`zhihu.get.user`): $0.0025/次
- [知乎用户搜索](https://okdata.online/zh/apis/zhihu/users/search/) (`zhihu.search.users`): $0.0025/次 · 每页约 20 个账号
- [视频号账号搜索](https://okdata.online/zh/apis/wechat_channels/users/search/) (`wechat_channels.search.users`): $0.022/次 · 每页约 1 个账号
- [视频号账号信息](https://okdata.online/zh/apis/wechat_channels/users/get/) (`wechat_channels.get.user`): $0.022/次
- [抖音账号搜索](https://okdata.online/zh/apis/douyin/users/search/) (`douyin.search.users`): $0.0025/次 · 每页约 30 个账号
- [小红书账号搜索](https://okdata.online/zh/apis/xiaohongshu/users/search/) (`xiaohongshu.search.users`): $0.035/次 · 每页约 20 个账号
- [微博用户搜索](https://okdata.online/zh/apis/weibo/users/search/) (`weibo.search.users`): $0.0025/次 · 每页约 20 个账号
- [B站用户资料](https://okdata.online/zh/apis/bilibili/users/get/) (`bilibili.get.user`): $0.0025/次
- [微信公众号实时查找](https://okdata.online/zh/apis/wechat/accounts/search/) (`wechat.search.accounts`): $0.022/次 · 每页约 12 个账号
- [公众号资料](https://okdata.online/zh/apis/wechat_mp/accounts/get/) (`wechat_mp.get.account`): $0.022/次
- [Telegram 频道资料](https://okdata.online/zh/apis/telegram/channels/get/) (`telegram.get.channel`): $0.0025/次
- [YouTube 频道资料](https://okdata.online/zh/apis/youtube/channels/get/) (`youtube.get.channel`): $0.005/次
- [YouTube 频道搜索](https://okdata.online/zh/apis/youtube/channels/search/) (`youtube.search.channels`): $0.005/次 · 每页约 20 个账号
- [TikTok 账号搜索](https://okdata.online/zh/apis/tiktok/users/search/) (`tiktok.search.users`): $0.0025/次 · 每页约 30 个账号
- [TikTok 相似账号](https://okdata.online/zh/apis/tiktok/users/related/) (`tiktok.related.users`): $0.0025/次 · 每页约 30 个账号
- [X 账号搜索](https://okdata.online/zh/apis/x/users/search/) (`x.search.users`): $0.00044/条 · 每次最多 $0.0088
- [Facebook 主页 ID 查询](https://okdata.online/zh/apis/facebook/pages/get/) (`facebook.get.page`): $0.075/次
- [LinkedIn 公司主页](https://okdata.online/zh/apis/linkedin/companies/get/) (`linkedin.get.company`): $0.075/次
- [LinkedIn 公司搜索](https://okdata.online/zh/apis/linkedin/companies/search/) (`linkedin.search.companies`): $0.009/次 · 每页约 10 个账号
- [优酷创作者账号](https://okdata.online/zh/apis/youku/users/get/) (`youku.users.get`): $0.035/次
- [懂车帝账号搜索](https://okdata.online/zh/apis/dongchedi/users/search/) (`dongchedi.users.search`): $0.028/次 · 每页约 10 个账号
- [易车账号搜索](https://okdata.online/zh/apis/yiche/users/search/) (`yiche.users.search`): $0.028/次 · 每页约 20 个账号
- [百家号账号搜索](https://okdata.online/zh/apis/baijiahao/users/search/) (`baijiahao.users.search`): $0.028/次 · 每页约 10 个账号
- [百家号账号资料](https://okdata.online/zh/apis/baijiahao/users/get/) (`baijiahao.users.get`): $0.028/次
- [头条号资料](https://okdata.online/zh/apis/toutiao/users/get/) (`toutiao.users.get`): $0.0025/次
- [西瓜视频创作者资料](https://okdata.online/zh/apis/xigua/users/get/) (`xigua.users.get`): $0.0025/次
- [Bluesky 账号资料](https://okdata.online/zh/apis/bluesky/users/get/) (`bluesky.users.get`): $0.0025/次
- [Bluesky 找账号](https://okdata.online/zh/apis/bluesky/users/search/) (`bluesky.users.search`): $0.0025/次 · 每页约 25 个账号
- [B站用户搜索](https://okdata.online/zh/apis/bilibili/users/search/) (`bilibili.search.users`): $0.0025/次 · 每页约 20 个账号
- [抖音热门账号榜](https://okdata.online/zh/apis/douyin/users/trending/) (`douyin.users.trending`): $0.0025/次 · 每页约 20 个账号
- [Dailymotion 频道资料](https://okdata.online/zh/apis/dailymotion/channels/get/) (`dailymotion.channels.get`): $0.0035/次
- [SoundCloud 创作者资料](https://okdata.online/zh/apis/soundcloud/users/get/) (`soundcloud.users.get`): $0.0035/次
- [Spotify 歌手资料](https://okdata.online/zh/apis/spotify/artists/get/) (`spotify.artists.get`): $0.0035/次
- [Spotify 播客节目](https://okdata.online/zh/apis/spotify/shows/get/) (`spotify.get.show`): $0.0025/次
- [Substack 通讯搜索](https://okdata.online/zh/apis/substack/publications/search/) (`substack.publications.search`): $0.0035/次 · 每页约 10 个账号
- [Substack 通讯资料](https://okdata.online/zh/apis/substack/publications/get/) (`substack.publications.get`): $0.0035/次
- [Threads 账号资料](https://okdata.online/zh/apis/threads/users/get/) (`threads.get.user`): $0.005/次
- [Threads 账号搜索](https://okdata.online/zh/apis/threads/users/search/) (`threads.search.users`): $0.005/次 · 每页约 20 个账号
- [Instagram 相似账号](https://okdata.online/zh/apis/instagram/users/related/) (`instagram.related.users`): $0.005/次 · 每页约 80 个账号
- [Pinterest 账号资料](https://okdata.online/zh/apis/pinterest/users/get/) (`pinterest.get.user`): $0.0035/次
- [Pinterest 账号搜索](https://okdata.online/zh/apis/pinterest/users/search/) (`pinterest.search.users`): $0.06/次 · 每页约 50 个账号
- [TikTok 账号涨粉节点](https://okdata.online/zh/apis/tiktok/users/milestones/get/) (`tiktok.history.user_milestones`): $0.0025/次
- [Reddit 分类下的社区](https://okdata.online/zh/apis/reddit/topics/subreddits/list/) (`reddit.list.topic_subreddits`): $0.0025/次 · 每页约 100 个账号
- [Facebook 公共主页搜索](https://okdata.online/zh/apis/facebook/pages/search/) (`facebook.search.pages`): $0.0035/次 · 每页约 10 个账号
- [Instagram 账号互动数据](https://okdata.online/zh/apis/instagram/users/metrics/) (`instagram.metrics.user`): $0.0025/次
- [Threads 账号互动数据](https://okdata.online/zh/apis/threads/users/metrics/) (`threads.metrics.user`): $0.0025/次
- [Telegram 群组资料](https://okdata.online/zh/apis/telegram/groups/get/) (`telegram.get.group`): $0.0025/次
- [Telegram 相似频道](https://okdata.online/zh/apis/telegram/channels/related/) (`telegram.related.channels`): $0.0025/次 · 每页约 10 个账号
- [Threads 社区](https://okdata.online/zh/apis/threads/communities/list/) (`threads.list.communities`): $0.0025/次 · 每页约 20 个账号
- [Truth Social 账号资料](https://okdata.online/zh/apis/truthsocial/users/get/) (`truthsocial.get.user`): $0.0035/次
- [Snapchat 创作者资料](https://okdata.online/zh/apis/snapchat/users/get/) (`snapchat.get.user`): $0.0035/次
- [Kick 频道粉丝数](https://okdata.online/zh/apis/kick/users/get/) (`kick.get.user`): $0.005/次
- [Medium 专栏资料](https://okdata.online/zh/apis/medium/publications/get/) (`medium.get.publication`): $0.012/次
- [Medium 专栏搜索](https://okdata.online/zh/apis/medium/publications/search/) (`medium.search.publications`): $0.06/次 · 每页约 10 个账号
- [抖音账号粉丝还关注的账号](https://okdata.online/zh/apis/douyin/users/fans/interest_accounts/list/) (`douyin.list.user_fan_interest_accounts`): $0.0025/次 · 每页约 20 个账号
- [公众号绑定的视频号](https://okdata.online/zh/apis/wechat_mp/accounts/channel/get/) (`wechat_mp.get.account_channel`): $0.38/次
- [快手热搜人物榜](https://okdata.online/zh/apis/kuaishou/users/trending/) (`kuaishou.trending.users`): $0.0025/次 · 每页约 50 个账号
- [头条号搜索](https://okdata.online/zh/apis/toutiao/users/search/) (`toutiao.search.users`): $0.022/次 · 每页约 10 个账号
- [公众号头条阅读增长榜](https://okdata.online/zh/apis/wechat_mp/accounts/trending/) (`wechat_mp.trending.accounts`): $0.012/次 · 每页约 20 个账号
- [小红书热门账号榜](https://okdata.online/zh/apis/xiaohongshu/users/trending/) (`xiaohongshu.trending.users`): $0.022/次 · 每页约 50 个账号
- [抖音 DOU+ 达人搜索](https://okdata.online/zh/apis/douyin/douplus/creators/search/) (`douyin.search.douplus_creators`): $0.0025/次 · 每页约 20 个账号
- [抖音账号数据概览](https://okdata.online/zh/apis/douyin/users/metrics/) (`douyin.metrics.user`): $0.0035/次
- [转转卖家主页](https://okdata.online/zh/apis/zhuanzhuan/sellers/get/) (`zhuanzhuan.get.seller`): $0.012/次
- [X 热门账号榜](https://okdata.online/zh/apis/x/users/trending/) (`x.trending.users`): $0.022/次 · 每页约 20 个账号
- [XING 公司主页](https://okdata.online/zh/apis/xing/companies/get/) (`xing.get.company`): $0.0035/次
- [Rumble 频道主页](https://okdata.online/zh/apis/rumble/channels/get/) (`rumble.get.channel`): $0.0035/次
- [Odysee 频道搜索](https://okdata.online/zh/apis/odysee/channels/search/) (`odysee.search.channels`): $0.028/次 · 每页约 20 个账号
- [Eventbrite 城市热门主办方](https://okdata.online/zh/apis/eventbrite/organizers/trending/) (`eventbrite.trending.organizers`): $0.035/次 · 每页约 8 个账号
- [Eventbrite 主办方主页](https://okdata.online/zh/apis/eventbrite/organizers/get/) (`eventbrite.get.organizer`): $0.005/次
- [网易云音乐热门歌手](https://okdata.online/zh/apis/netease_music/artists/trending/) (`netease_music.trending.artists`): $0.06/次 · 每页约 20 个账号
- [网易云音乐歌手榜](https://okdata.online/zh/apis/netease_music/artists/chart/list/) (`netease_music.list.artist_chart`): $0.06/次 · 每页约 100 个账号
- [皮皮虾用户资料](https://okdata.online/zh/apis/pipixia/users/get/) (`pipixia.get.user`): $0.0025/次
- [Lemon8 账号信息](https://okdata.online/zh/apis/lemon8/users/get/) (`lemon8.get.user`): $0.0025/次
