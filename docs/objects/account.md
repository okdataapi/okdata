# Account

> A creator, brand or person.

Canonical page: https://okdata.online/docs/objects/account/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `id` | string | Account ID on the platform. |
| `url` | string | Profile link. |
| `username` | string \| null | Handle, where the platform has one. |
| `name` | string | Display name. |
| `bio` | string \| null | Profile bio. |
| `avatar_url` | string \| null | Avatar image URL. |
| `verified` | boolean \| null | Whether the platform shows a verification badge. |
| `followers` | integer \| null | Followers. |
| `following` | integer \| null | Accounts it follows. |
| `posts` | integer \| null | Posts, videos, notes or articles published. |
| `likes` | integer \| null | Total likes received, where the platform shows it. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Endpoints that return a Account

- [Douyin account profile](https://okdata.online/apis/douyin/users/get/) (`douyin.get.user`): $0.0025 per call
- [Xiaohongshu account profile](https://okdata.online/apis/xiaohongshu/users/get/) (`xiaohongshu.get.user`): $0.022 per call
- [Official Account search](https://okdata.online/apis/wechat_mp/accounts/search/) (`wechat_mp.search.accounts`): $0.064 per account · at most $0.64 per call
- [Weibo account profile](https://okdata.online/apis/weibo/users/get/) (`weibo.get.user`): $0.0025 per call
- [TikTok account profile](https://okdata.online/apis/tiktok/users/get/) (`tiktok.get.user`): $0.0025 per call
- [X account profile](https://okdata.online/apis/x/users/get/) (`x.get.user`): $0.0035 per account · at most $0.35 per call
- [Instagram account profile](https://okdata.online/apis/instagram/users/get/) (`instagram.get.user`): $0.005 per call
- [Instagram account search](https://okdata.online/apis/instagram/users/search/) (`instagram.search.users`): $0.0025 per call · about 20 accounts per page
- [Reddit community profile](https://okdata.online/apis/reddit/subreddits/get/) (`reddit.get.subreddit`): $0.0025 per call
- [Reddit user profile](https://okdata.online/apis/reddit/users/get/) (`reddit.get.user`): $0.0025 per call
- [Reddit user active communities](https://okdata.online/apis/reddit/users/subreddits/list/) (`reddit.list.user_subreddits`): $0.0025 per call · about 30 accounts per page
- [Kuaishou account profile](https://okdata.online/apis/kuaishou/users/get/) (`kuaishou.get.user`): $0.022 per call
- [Kuaishou account search](https://okdata.online/apis/kuaishou/users/search/) (`kuaishou.search.users`): $0.022 per call · about 20 accounts per page
- [Zhihu user profile](https://okdata.online/apis/zhihu/users/get/) (`zhihu.get.user`): $0.0025 per call
- [Zhihu user search](https://okdata.online/apis/zhihu/users/search/) (`zhihu.search.users`): $0.0025 per call · about 20 accounts per page
- [WeChat Channels account search](https://okdata.online/apis/wechat_channels/users/search/) (`wechat_channels.search.users`): $0.022 per call · about 1 accounts per page
- [WeChat Channels account profile](https://okdata.online/apis/wechat_channels/users/get/) (`wechat_channels.get.user`): $0.022 per call
- [Douyin account search](https://okdata.online/apis/douyin/users/search/) (`douyin.search.users`): $0.0025 per call · about 30 accounts per page
- [Xiaohongshu account search](https://okdata.online/apis/xiaohongshu/users/search/) (`xiaohongshu.search.users`): $0.035 per call · about 20 accounts per page
- [Weibo account search](https://okdata.online/apis/weibo/users/search/) (`weibo.search.users`): $0.0025 per call · about 20 accounts per page
- [Bilibili account profile](https://okdata.online/apis/bilibili/users/get/) (`bilibili.get.user`): $0.0025 per call
- [WeChat Official Account live search](https://okdata.online/apis/wechat/accounts/search/) (`wechat.search.accounts`): $0.022 per call · about 12 accounts per page
- [Official Account profile](https://okdata.online/apis/wechat_mp/accounts/get/) (`wechat_mp.get.account`): $0.022 per call
- [Telegram channel profile](https://okdata.online/apis/telegram/channels/get/) (`telegram.get.channel`): $0.0025 per call
- [YouTube channel profile](https://okdata.online/apis/youtube/channels/get/) (`youtube.get.channel`): $0.005 per call
- [YouTube channel search](https://okdata.online/apis/youtube/channels/search/) (`youtube.search.channels`): $0.005 per call · about 20 accounts per page
- [TikTok account search](https://okdata.online/apis/tiktok/users/search/) (`tiktok.search.users`): $0.0025 per call · about 30 accounts per page
- [TikTok similar accounts](https://okdata.online/apis/tiktok/users/related/) (`tiktok.related.users`): $0.0025 per call · about 30 accounts per page
- [X account search](https://okdata.online/apis/x/users/search/) (`x.search.users`): $0.00044 per account · at most $0.0088 per call
- [Facebook page ID lookup](https://okdata.online/apis/facebook/pages/get/) (`facebook.get.page`): $0.075 per call
- [LinkedIn company page](https://okdata.online/apis/linkedin/companies/get/) (`linkedin.get.company`): $0.075 per call
- [LinkedIn company search](https://okdata.online/apis/linkedin/companies/search/) (`linkedin.search.companies`): $0.009 per call · about 10 accounts per page
- [Youku creator account](https://okdata.online/apis/youku/users/get/) (`youku.users.get`): $0.035 per call
- [Dongchedi account search](https://okdata.online/apis/dongchedi/users/search/) (`dongchedi.users.search`): $0.028 per call · about 10 accounts per page
- [Yiche account search](https://okdata.online/apis/yiche/users/search/) (`yiche.users.search`): $0.028 per call · about 20 accounts per page
- [Baijiahao account search](https://okdata.online/apis/baijiahao/users/search/) (`baijiahao.users.search`): $0.028 per call · about 10 accounts per page
- [Baijiahao account](https://okdata.online/apis/baijiahao/users/get/) (`baijiahao.users.get`): $0.028 per call
- [Toutiao account profile](https://okdata.online/apis/toutiao/users/get/) (`toutiao.users.get`): $0.0025 per call
- [Xigua Video creator profile](https://okdata.online/apis/xigua/users/get/) (`xigua.users.get`): $0.0025 per call
- [Bluesky profile](https://okdata.online/apis/bluesky/users/get/) (`bluesky.users.get`): $0.0025 per call
- [Bluesky account search](https://okdata.online/apis/bluesky/users/search/) (`bluesky.users.search`): $0.0025 per call · about 25 accounts per page
- [Bilibili account search](https://okdata.online/apis/bilibili/users/search/) (`bilibili.search.users`): $0.0025 per call · about 20 accounts per page
- [Douyin hot accounts](https://okdata.online/apis/douyin/users/trending/) (`douyin.users.trending`): $0.0025 per call · about 20 accounts per page
- [Dailymotion channel profile](https://okdata.online/apis/dailymotion/channels/get/) (`dailymotion.channels.get`): $0.0035 per call
- [SoundCloud artist profile](https://okdata.online/apis/soundcloud/users/get/) (`soundcloud.users.get`): $0.0035 per call
- [Spotify artist profile](https://okdata.online/apis/spotify/artists/get/) (`spotify.artists.get`): $0.0035 per call
- [Spotify podcast show](https://okdata.online/apis/spotify/shows/get/) (`spotify.get.show`): $0.0025 per call
- [Substack newsletter search](https://okdata.online/apis/substack/publications/search/) (`substack.publications.search`): $0.0035 per call · about 10 accounts per page
- [Substack newsletter profile](https://okdata.online/apis/substack/publications/get/) (`substack.publications.get`): $0.0035 per call
- [Threads profile](https://okdata.online/apis/threads/users/get/) (`threads.get.user`): $0.005 per call
- [Threads account search](https://okdata.online/apis/threads/users/search/) (`threads.search.users`): $0.005 per call · about 20 accounts per page
- [Instagram related accounts](https://okdata.online/apis/instagram/users/related/) (`instagram.related.users`): $0.005 per call · about 80 accounts per page
- [Pinterest account](https://okdata.online/apis/pinterest/users/get/) (`pinterest.get.user`): $0.0035 per call
- [Pinterest account search](https://okdata.online/apis/pinterest/users/search/) (`pinterest.search.users`): $0.06 per call · about 50 accounts per page
- [TikTok account milestones](https://okdata.online/apis/tiktok/users/milestones/get/) (`tiktok.history.user_milestones`): $0.0025 per call
- [Reddit communities in a topic](https://okdata.online/apis/reddit/topics/subreddits/list/) (`reddit.list.topic_subreddits`): $0.0025 per call · about 100 accounts per page
- [Facebook Page search](https://okdata.online/apis/facebook/pages/search/) (`facebook.search.pages`): $0.0035 per call · about 10 accounts per page
- [Instagram account engagement](https://okdata.online/apis/instagram/users/metrics/) (`instagram.metrics.user`): $0.0025 per call
- [Threads account engagement](https://okdata.online/apis/threads/users/metrics/) (`threads.metrics.user`): $0.0025 per call
- [Telegram group profile](https://okdata.online/apis/telegram/groups/get/) (`telegram.get.group`): $0.0025 per call
- [Telegram similar channels](https://okdata.online/apis/telegram/channels/related/) (`telegram.related.channels`): $0.0025 per call · about 10 accounts per page
- [Threads communities](https://okdata.online/apis/threads/communities/list/) (`threads.list.communities`): $0.0025 per call · about 20 accounts per page
- [Truth Social account](https://okdata.online/apis/truthsocial/users/get/) (`truthsocial.get.user`): $0.0035 per call
- [Snapchat creator profile](https://okdata.online/apis/snapchat/users/get/) (`snapchat.get.user`): $0.0035 per call
- [Kick channel follower count](https://okdata.online/apis/kick/users/get/) (`kick.get.user`): $0.005 per call
- [Medium publication profile](https://okdata.online/apis/medium/publications/get/) (`medium.get.publication`): $0.012 per call
- [Medium publication search](https://okdata.online/apis/medium/publications/search/) (`medium.search.publications`): $0.06 per call · about 10 accounts per page
- [Accounts a Douyin account's fans also follow](https://okdata.online/apis/douyin/users/fans/interest_accounts/list/) (`douyin.list.user_fan_interest_accounts`): $0.0025 per call · about 20 accounts per page
- [WeChat Official Account: its Channels account](https://okdata.online/apis/wechat_mp/accounts/channel/get/) (`wechat_mp.get.account_channel`): $0.38 per call
- [Kuaishou hot people board](https://okdata.online/apis/kuaishou/users/trending/) (`kuaishou.trending.users`): $0.0025 per call · about 50 accounts per page
- [Toutiao account search](https://okdata.online/apis/toutiao/users/search/) (`toutiao.search.users`): $0.022 per call · about 10 accounts per page
- [WeChat accounts by headline read growth](https://okdata.online/apis/wechat_mp/accounts/trending/) (`wechat_mp.trending.accounts`): $0.012 per call · about 20 accounts per page
- [Xiaohongshu hot accounts board](https://okdata.online/apis/xiaohongshu/users/trending/) (`xiaohongshu.trending.users`): $0.022 per call · about 50 accounts per page
- [Douyin DOU+ creator search](https://okdata.online/apis/douyin/douplus/creators/search/) (`douyin.search.douplus_creators`): $0.0025 per call · about 20 accounts per page
- [Douyin account metrics](https://okdata.online/apis/douyin/users/metrics/) (`douyin.metrics.user`): $0.0035 per call
- [Zhuanzhuan seller](https://okdata.online/apis/zhuanzhuan/sellers/get/) (`zhuanzhuan.get.seller`): $0.012 per call
- [X top accounts board](https://okdata.online/apis/x/users/trending/) (`x.trending.users`): $0.022 per call · about 20 accounts per page
- [XING company page](https://okdata.online/apis/xing/companies/get/) (`xing.get.company`): $0.0035 per call
- [Rumble channel profile](https://okdata.online/apis/rumble/channels/get/) (`rumble.get.channel`): $0.0035 per call
- [Odysee channel search](https://okdata.online/apis/odysee/channels/search/) (`odysee.search.channels`): $0.028 per call · about 20 accounts per page
- [Popular Eventbrite organizers in a city](https://okdata.online/apis/eventbrite/organizers/trending/) (`eventbrite.trending.organizers`): $0.035 per call · about 8 accounts per page
- [Eventbrite organizer profile](https://okdata.online/apis/eventbrite/organizers/get/) (`eventbrite.get.organizer`): $0.005 per call
- [NetEase Cloud Music popular artists](https://okdata.online/apis/netease_music/artists/trending/) (`netease_music.trending.artists`): $0.06 per call · about 20 accounts per page
- [NetEase Cloud Music artist chart](https://okdata.online/apis/netease_music/artists/chart/list/) (`netease_music.list.artist_chart`): $0.06 per call · about 100 accounts per page
- [Pipixia creator profile](https://okdata.online/apis/pipixia/users/get/) (`pipixia.get.user`): $0.0025 per call
- [Lemon8 account](https://okdata.online/apis/lemon8/users/get/) (`lemon8.get.user`): $0.0025 per call
