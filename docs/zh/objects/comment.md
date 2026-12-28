# Comment

> 内容下的一条评论或回复。

网页版：https://okdata.online/zh/docs/objects/comment/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 评论 ID。 |
| `post_id` | string | 所属内容的 ID。 |
| `parent_id` | string \| null | 回复的上级评论；一级评论为 null。 |
| `text` | string | 评论内容。 |
| `published_at` | string | 发布时间，ISO 8601，UTC。 |
| `author` | AccountRef | 评论者。 |
| `likes` | integer \| null | 评论点赞数。 |
| `replies` | integer \| null | 回复数。 |
| `ip_location` | string \| null | 平台显示的 IP 属地（有的话）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

### AccountRef

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 平台上的账号 ID。 |
| `username` | string \| null | 用户名（平台有的话）。 |
| `name` | string \| null | 昵称。 |
| `avatar_url` | string \| null | 头像图片地址。 |
| `followers` | integer \| null | 抓取时的粉丝数。 |
| `verified` | boolean \| null | 平台是否显示认证标识。 |

## 返回 Comment 的接口

- [抖音视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/) (`douyin.list.video_comments`): $0.0025/次 · 每页约 20 条评论
- [小红书笔记评论](https://okdata.online/zh/apis/xiaohongshu/notes/comments/list/) (`xiaohongshu.list.note_comments`): $0.06/次 · 每页约 10 条评论
- [B站视频评论](https://okdata.online/zh/apis/bilibili/videos/comments/list/) (`bilibili.list.video_comments`): $0.0025/次 · 每页约 20 条评论
- [B站动态评论](https://okdata.online/zh/apis/bilibili/dynamics/comments/list/) (`bilibili.list.dynamic_comments`): $0.0035/次 · 每页约 20 条评论
- [TikTok 视频评论](https://okdata.online/zh/apis/tiktok/videos/comments/list/) (`tiktok.list.video_comments`): $0.0025/次 · 每页约 50 条评论
- [YouTube 视频评论](https://okdata.online/zh/apis/youtube/videos/comments/list/) (`youtube.list.video_comments`): $0.0025/次 · 每页约 20 条评论
- [Instagram 帖子评论](https://okdata.online/zh/apis/instagram/posts/comments/list/) (`instagram.list.post_comments`): $0.005/次 · 每页约 15 条评论
- [Instagram 评论回复](https://okdata.online/zh/apis/instagram/comments/replies/list/) (`instagram.list.comment_replies`): $0.005/次 · 每页约 15 条评论
- [Reddit 帖子评论](https://okdata.online/zh/apis/reddit/posts/comments/list/) (`reddit.list.post_comments`): $0.0025/次 · 每页约 10 条评论
- [快手作品评论](https://okdata.online/zh/apis/kuaishou/videos/comments/list/) (`kuaishou.list.video_comments`): $0.0025/次 · 每页约 20 条评论
- [快手评论回复](https://okdata.online/zh/apis/kuaishou/comments/replies/list/) (`kuaishou.list.comment_replies`): $0.0025/次 · 每页约 20 条评论
- [知乎回答评论](https://okdata.online/zh/apis/zhihu/answers/comments/list/) (`zhihu.list.answer_comments`): $0.0025/次 · 每页约 10 条评论
- [知乎评论回复](https://okdata.online/zh/apis/zhihu/comments/replies/list/) (`zhihu.list.comment_replies`): $0.0025/次 · 每页约 20 条评论
- [视频号作品评论](https://okdata.online/zh/apis/wechat_channels/videos/comments/list/) (`wechat_channels.list.video_comments`): $0.022/次 · 每页约 25 条评论
- [视频号评论回复](https://okdata.online/zh/apis/wechat_channels/comments/replies/list/) (`wechat_channels.list.comment_replies`): $0.022/次 · 每页约 20 条评论
- [抖音评论回复](https://okdata.online/zh/apis/douyin/comments/replies/list/) (`douyin.list.comment_replies`): $0.0025/次 · 每页约 20 条评论
- [小红书评论回复](https://okdata.online/zh/apis/xiaohongshu/comments/replies/list/) (`xiaohongshu.list.comment_replies`): $0.035/次 · 每页约 5 条评论
- [微博评论](https://okdata.online/zh/apis/weibo/posts/comments/list/) (`weibo.list.post_comments`): $0.0025/次 · 每页约 20 条评论
- [微博评论回复](https://okdata.online/zh/apis/weibo/comments/replies/list/) (`weibo.list.comment_replies`): $0.0025/次 · 每页约 20 条评论
- [B站评论回复](https://okdata.online/zh/apis/bilibili/comments/replies/list/) (`bilibili.list.comment_replies`): $0.0025/次 · 每页约 20 条评论
- [公众号文章评论](https://okdata.online/zh/apis/wechat_mp/articles/comments/list/) (`wechat_mp.list.article_comments`): $0.035/次 · 每页约 20 条评论
- [公众号评论回复](https://okdata.online/zh/apis/wechat_mp/comments/replies/list/) (`wechat_mp.list.comment_replies`): $0.035/次 · 每页约 3 条评论
- [YouTube 评论回复](https://okdata.online/zh/apis/youtube/comments/replies/list/) (`youtube.list.comment_replies`): $0.0025/次 · 每页约 10 条评论
- [TikTok 评论回复](https://okdata.online/zh/apis/tiktok/comments/replies/list/) (`tiktok.list.comment_replies`): $0.0025/次 · 每页约 20 条评论
- [Facebook 帖子评论](https://okdata.online/zh/apis/facebook/posts/comments/list/) (`facebook.list.post_comments`): $0.075/次 · 每页约 10 条评论
- [皮皮虾作品评论](https://okdata.online/zh/apis/pipixia/posts/comments/list/) (`pipixia.posts.comments.list`): $0.0025/次 · 每页约 20 条评论
- [红果短剧单集评论](https://okdata.online/zh/apis/hongguo/episodes/comments/list/) (`hongguo.list.episode_comments`): $0.016/次 · 每页约 20 条评论
- [红果社区帖子评论](https://okdata.online/zh/apis/hongguo/community/posts/comments/list/) (`hongguo.list.community_post_comments`): $0.035/次 · 每页约 10 条评论
- [红果社区评论回复](https://okdata.online/zh/apis/hongguo/community/comments/replies/list/) (`hongguo.list.community_comment_replies`): $0.035/次 · 每页约 10 条评论
- [头条评论](https://okdata.online/zh/apis/toutiao/posts/comments/list/) (`toutiao.posts.comments.list`): $0.0025/次 · 每页约 20 条评论
- [西瓜视频评论](https://okdata.online/zh/apis/xigua/videos/comments/list/) (`xigua.videos.comments.list`): $0.0025/次 · 每页约 20 条评论
- [Bluesky 帖子回复](https://okdata.online/zh/apis/bluesky/posts/comments/list/) (`bluesky.posts.comments.list`): $0.0025/次 · 每页约 200 条评论
- [Lemon8 帖子评论](https://okdata.online/zh/apis/lemon8/posts/comments/list/) (`lemon8.posts.comments.list`): $0.005/次 · 每页约 20 条评论
- [Threads 帖子回复](https://okdata.online/zh/apis/threads/posts/comments/list/) (`threads.posts.comments.list`): $0.005/次 · 每页约 20 条评论
- [GitHub Issue 评论](https://okdata.online/zh/apis/github/issues/comments/list/) (`github.issues.comments.list`): $0.0025/次 · 每页约 30 条评论
- [Naver 博客评论](https://okdata.online/zh/apis/naver/posts/comments/list/) (`naver.posts.comments.list`): $0.06/次 · 每页约 20 条评论
- [LinkedIn 帖子评论](https://okdata.online/zh/apis/linkedin/posts/comments/list/) (`linkedin.list.post_comments`): $0.12/次 · 每页约 10 条评论
- [Reddit 用户评论](https://okdata.online/zh/apis/reddit/users/comments/list/) (`reddit.list.user_comments`): $0.0025/次 · 每页约 25 条评论
- [Hacker News 帖子评论](https://okdata.online/zh/apis/hackernews/stories/comments/list/) (`hackernews.list.story_comments`): $0.035/次 · 每页约 100 条评论
- [Discourse 论坛主题楼层](https://okdata.online/zh/apis/discourse/topics/posts/list/) (`discourse.list.topic_posts`): $0.007/次 · 每页约 20 条评论
- [虎扑帖子回复](https://okdata.online/zh/apis/hupu/threads/replies/list/) (`hupu.list.thread_replies`): $0.06/次 · 每页约 20 条评论
- [B站动态评论回复](https://okdata.online/zh/apis/bilibili/dynamics/comments/replies/list/) (`bilibili.list.dynamic_comment_replies`): $0.035/次 · 每页约 20 条评论
- [头条评论回复](https://okdata.online/zh/apis/toutiao/comments/replies/list/) (`toutiao.list.comment_replies`): $0.035/次 · 每页约 20 条评论
- [稀土掘金文章评论](https://okdata.online/zh/apis/juejin/articles/comments/list/) (`juejin.list.article_comments`): $0.035/次 · 每页约 10 条评论
- [Pinterest Pin 评论](https://okdata.online/zh/apis/pinterest/pins/comments/list/) (`pinterest.list.pin_comments`): $0.035/次 · 每页约 20 条评论
- [Pinterest 评论的回复](https://okdata.online/zh/apis/pinterest/comments/replies/list/) (`pinterest.list.comment_replies`): $0.075/次 · 每页约 20 条评论
- [Lobsters 帖子评论](https://okdata.online/zh/apis/lobsters/stories/comments/list/) (`lobsters.list.story_comments`): $0.0025/次 · 每页约 50 条评论
- [YouTube 频道帖子评论](https://okdata.online/zh/apis/youtube/posts/comments/list/) (`youtube.list.post_comments`): $0.0025/次 · 每页约 20 条评论
- [YouTube 频道帖子评论回复](https://okdata.online/zh/apis/youtube/posts/comments/replies/list/) (`youtube.list.post_comment_replies`): $0.0025/次 · 每页约 10 条评论
- [Reddit 评论回复](https://okdata.online/zh/apis/reddit/comments/replies/list/) (`reddit.list.comment_replies`): $0.0025/次 · 每页约 10 条评论
- [Telegram 消息评论](https://okdata.online/zh/apis/telegram/messages/comments/list/) (`telegram.list.message_comments`): $0.0025/次 · 每页约 50 条评论
- [Naver 新闻评论](https://okdata.online/zh/apis/naver/news/comments/list/) (`naver.list.news_comments`): $0.0025/次 · 每页约 50 条评论
- [PTT 帖子推文](https://okdata.online/zh/apis/ptt/posts/comments/list/) (`ptt.list.post_comments`): $0.0025/次 · 每页约 50 条评论
- [B 站番剧分集评论](https://okdata.online/zh/apis/bilibili/bangumi/comments/list/) (`bilibili.list.episode_comments`): $0.0025/次 · 每页约 20 条评论
- [B 站游戏评价的回复](https://okdata.online/zh/apis/bilibili/games/reviews/replies/list/) (`bilibili.list.game_review_replies`): $0.0025/次 · 每页约 10 条评论
- [知乎想法评论](https://okdata.online/zh/apis/zhihu/pins/comments/list/) (`zhihu.list.pin_comments`): $0.0025/次 · 每页约 20 条评论
- [知乎问题评论](https://okdata.online/zh/apis/zhihu/questions/comments/list/) (`zhihu.list.question_comments`): $0.0025/次 · 每页约 10 条评论
- [知乎文章评论](https://okdata.online/zh/apis/zhihu/articles/comments/list/) (`zhihu.list.article_comments`): $0.0025/次 · 每页约 20 条评论
- [京东商品问答](https://okdata.online/zh/apis/jd/products/questions/list/) (`jd.list.product_questions`): $0.005/次 · 每页约 10 条评论
- [京东问题的全部回答](https://okdata.online/zh/apis/jd/questions/answers/list/) (`jd.list.question_answers`): $0.005/次 · 每页约 10 条评论
- [豆瓣小组帖子回复](https://okdata.online/zh/apis/douban/groups/topics/replies/list/) (`douban.list.topic_replies`): $0.0035/次 · 每页约 100 条评论
- [红果短剧评论回复](https://okdata.online/zh/apis/hongguo/comments/replies/list/) (`hongguo.list.comment_replies`): $0.016/次 · 每页约 20 条评论
- [抖音评论搜索](https://okdata.online/zh/apis/douyin/comments/search/) (`douyin.search.comments`): $0.022/次 · 每页约 10 条评论
- [Lemmy 社区评论](https://okdata.online/zh/apis/lemmy/communities/comments/list/) (`lemmy.list.community_comments`): $0.0035/次 · 每页约 10 条评论
- [LowEndTalk 讨论回复](https://okdata.online/zh/apis/lowendtalk/posts/comments/list/) (`lowendtalk.list.post_comments`): $0.0025/次 · 每页约 30 条评论
- [NodeSeek 帖子回复](https://okdata.online/zh/apis/nodeseek/posts/comments/list/) (`nodeseek.list.post_comments`): $0.0025/次 · 每页约 10 条评论
- [Rumble 视频评论](https://okdata.online/zh/apis/rumble/videos/comments/list/) (`rumble.list.video_comments`): $0.0035/次 · 每页约 25 条评论
- [百度贴吧帖子楼层](https://okdata.online/zh/apis/tieba/posts/comments/list/) (`tieba.list.post_comments`): $0.035/次 · 每页约 20 条评论
