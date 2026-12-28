# Comment

> A comment or reply under a post.

Canonical page: https://okdata.online/docs/objects/comment/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

| Field | Type | Description |
|---|---|---|
| `id` | string | Comment ID. |
| `post_id` | string | ID of the post it is under. |
| `parent_id` | string \| null | The comment it replies to; null for top-level comments. |
| `text` | string | Comment text. |
| `published_at` | string | When it was posted, ISO 8601 in UTC. |
| `author` | AccountRef | Who wrote it. |
| `likes` | integer \| null | Likes on the comment. |
| `replies` | integer \| null | Replies under it. |
| `ip_location` | string \| null | Region label the platform shows next to the comment, if any. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

### AccountRef

| Field | Type | Description |
|---|---|---|
| `id` | string | Account ID on the platform. |
| `username` | string \| null | Handle, where the platform has one. |
| `name` | string \| null | Display name. |
| `avatar_url` | string \| null | Avatar image URL. |
| `followers` | integer \| null | Follower count at fetch time. |
| `verified` | boolean \| null | Whether the platform shows a verification badge. |

## Endpoints that return a Comment

- [Douyin video comments](https://okdata.online/apis/douyin/videos/comments/list/) (`douyin.list.video_comments`): $0.0025 per call · about 20 comments per page
- [Xiaohongshu note comments](https://okdata.online/apis/xiaohongshu/notes/comments/list/) (`xiaohongshu.list.note_comments`): $0.06 per call · about 10 comments per page
- [Bilibili video comments](https://okdata.online/apis/bilibili/videos/comments/list/) (`bilibili.list.video_comments`): $0.0025 per call · about 20 comments per page
- [Bilibili dynamic comments](https://okdata.online/apis/bilibili/dynamics/comments/list/) (`bilibili.list.dynamic_comments`): $0.0035 per call · about 20 comments per page
- [TikTok video comments](https://okdata.online/apis/tiktok/videos/comments/list/) (`tiktok.list.video_comments`): $0.0025 per call · about 50 comments per page
- [YouTube video comments](https://okdata.online/apis/youtube/videos/comments/list/) (`youtube.list.video_comments`): $0.0025 per call · about 20 comments per page
- [Instagram post comments](https://okdata.online/apis/instagram/posts/comments/list/) (`instagram.list.post_comments`): $0.005 per call · about 15 comments per page
- [Instagram comment replies](https://okdata.online/apis/instagram/comments/replies/list/) (`instagram.list.comment_replies`): $0.005 per call · about 15 comments per page
- [Reddit post comments](https://okdata.online/apis/reddit/posts/comments/list/) (`reddit.list.post_comments`): $0.0025 per call · about 10 comments per page
- [Kuaishou video comments](https://okdata.online/apis/kuaishou/videos/comments/list/) (`kuaishou.list.video_comments`): $0.0025 per call · about 20 comments per page
- [Kuaishou comment replies](https://okdata.online/apis/kuaishou/comments/replies/list/) (`kuaishou.list.comment_replies`): $0.0025 per call · about 20 comments per page
- [Zhihu answer comments](https://okdata.online/apis/zhihu/answers/comments/list/) (`zhihu.list.answer_comments`): $0.0025 per call · about 10 comments per page
- [Zhihu comment replies](https://okdata.online/apis/zhihu/comments/replies/list/) (`zhihu.list.comment_replies`): $0.0025 per call · about 20 comments per page
- [WeChat Channels video comments](https://okdata.online/apis/wechat_channels/videos/comments/list/) (`wechat_channels.list.video_comments`): $0.022 per call · about 25 comments per page
- [WeChat Channels comment replies](https://okdata.online/apis/wechat_channels/comments/replies/list/) (`wechat_channels.list.comment_replies`): $0.022 per call · about 20 comments per page
- [Douyin comment replies](https://okdata.online/apis/douyin/comments/replies/list/) (`douyin.list.comment_replies`): $0.0025 per call · about 20 comments per page
- [Xiaohongshu comment replies](https://okdata.online/apis/xiaohongshu/comments/replies/list/) (`xiaohongshu.list.comment_replies`): $0.035 per call · about 5 comments per page
- [Weibo post comments](https://okdata.online/apis/weibo/posts/comments/list/) (`weibo.list.post_comments`): $0.0025 per call · about 20 comments per page
- [Weibo comment replies](https://okdata.online/apis/weibo/comments/replies/list/) (`weibo.list.comment_replies`): $0.0025 per call · about 20 comments per page
- [Bilibili comment replies](https://okdata.online/apis/bilibili/comments/replies/list/) (`bilibili.list.comment_replies`): $0.0025 per call · about 20 comments per page
- [Official Account article comments](https://okdata.online/apis/wechat_mp/articles/comments/list/) (`wechat_mp.list.article_comments`): $0.035 per call · about 20 comments per page
- [Official Account comment replies](https://okdata.online/apis/wechat_mp/comments/replies/list/) (`wechat_mp.list.comment_replies`): $0.035 per call · about 3 comments per page
- [YouTube comment replies](https://okdata.online/apis/youtube/comments/replies/list/) (`youtube.list.comment_replies`): $0.0025 per call · about 10 comments per page
- [TikTok comment replies](https://okdata.online/apis/tiktok/comments/replies/list/) (`tiktok.list.comment_replies`): $0.0025 per call · about 20 comments per page
- [Facebook post comments](https://okdata.online/apis/facebook/posts/comments/list/) (`facebook.list.post_comments`): $0.075 per call · about 10 comments per page
- [Pipixia post comments](https://okdata.online/apis/pipixia/posts/comments/list/) (`pipixia.posts.comments.list`): $0.0025 per call · about 20 comments per page
- [Hongguo episode comments](https://okdata.online/apis/hongguo/episodes/comments/list/) (`hongguo.list.episode_comments`): $0.016 per call · about 20 comments per page
- [Hongguo community comments](https://okdata.online/apis/hongguo/community/posts/comments/list/) (`hongguo.list.community_post_comments`): $0.035 per call · about 10 comments per page
- [Hongguo community comment replies](https://okdata.online/apis/hongguo/community/comments/replies/list/) (`hongguo.list.community_comment_replies`): $0.035 per call · about 10 comments per page
- [Toutiao comments](https://okdata.online/apis/toutiao/posts/comments/list/) (`toutiao.posts.comments.list`): $0.0025 per call · about 20 comments per page
- [Xigua Video comments](https://okdata.online/apis/xigua/videos/comments/list/) (`xigua.videos.comments.list`): $0.0025 per call · about 20 comments per page
- [Bluesky post replies](https://okdata.online/apis/bluesky/posts/comments/list/) (`bluesky.posts.comments.list`): $0.0025 per call · about 200 comments per page
- [Lemon8 post comments](https://okdata.online/apis/lemon8/posts/comments/list/) (`lemon8.posts.comments.list`): $0.005 per call · about 20 comments per page
- [Threads post replies](https://okdata.online/apis/threads/posts/comments/list/) (`threads.posts.comments.list`): $0.005 per call · about 20 comments per page
- [GitHub issue comments](https://okdata.online/apis/github/issues/comments/list/) (`github.issues.comments.list`): $0.0025 per call · about 30 comments per page
- [Naver blog post comments](https://okdata.online/apis/naver/posts/comments/list/) (`naver.posts.comments.list`): $0.06 per call · about 20 comments per page
- [LinkedIn post comments](https://okdata.online/apis/linkedin/posts/comments/list/) (`linkedin.list.post_comments`): $0.12 per call · about 10 comments per page
- [Reddit user comments](https://okdata.online/apis/reddit/users/comments/list/) (`reddit.list.user_comments`): $0.0025 per call · about 25 comments per page
- [Hacker News story comments](https://okdata.online/apis/hackernews/stories/comments/list/) (`hackernews.list.story_comments`): $0.035 per call · about 100 comments per page
- [Discourse forum topic posts](https://okdata.online/apis/discourse/topics/posts/list/) (`discourse.list.topic_posts`): $0.007 per call · about 20 comments per page
- [Hupu thread replies](https://okdata.online/apis/hupu/threads/replies/list/) (`hupu.list.thread_replies`): $0.06 per call · about 20 comments per page
- [Bilibili dynamic comment replies](https://okdata.online/apis/bilibili/dynamics/comments/replies/list/) (`bilibili.list.dynamic_comment_replies`): $0.035 per call · about 20 comments per page
- [Toutiao comment replies](https://okdata.online/apis/toutiao/comments/replies/list/) (`toutiao.list.comment_replies`): $0.035 per call · about 20 comments per page
- [Juejin article comments](https://okdata.online/apis/juejin/articles/comments/list/) (`juejin.list.article_comments`): $0.035 per call · about 10 comments per page
- [Pinterest pin comments](https://okdata.online/apis/pinterest/pins/comments/list/) (`pinterest.list.pin_comments`): $0.035 per call · about 20 comments per page
- [Pinterest comment replies](https://okdata.online/apis/pinterest/comments/replies/list/) (`pinterest.list.comment_replies`): $0.075 per call · about 20 comments per page
- [Lobsters story comments](https://okdata.online/apis/lobsters/stories/comments/list/) (`lobsters.list.story_comments`): $0.0025 per call · about 50 comments per page
- [YouTube channel post comments](https://okdata.online/apis/youtube/posts/comments/list/) (`youtube.list.post_comments`): $0.0025 per call · about 20 comments per page
- [YouTube channel post comment replies](https://okdata.online/apis/youtube/posts/comments/replies/list/) (`youtube.list.post_comment_replies`): $0.0025 per call · about 10 comments per page
- [Reddit comment replies](https://okdata.online/apis/reddit/comments/replies/list/) (`reddit.list.comment_replies`): $0.0025 per call · about 10 comments per page
- [Telegram message comments](https://okdata.online/apis/telegram/messages/comments/list/) (`telegram.list.message_comments`): $0.0025 per call · about 50 comments per page
- [Naver News comments](https://okdata.online/apis/naver/news/comments/list/) (`naver.list.news_comments`): $0.0025 per call · about 50 comments per page
- [PTT post comments](https://okdata.online/apis/ptt/posts/comments/list/) (`ptt.list.post_comments`): $0.0025 per call · about 50 comments per page
- [Bilibili episode comments](https://okdata.online/apis/bilibili/bangumi/comments/list/) (`bilibili.list.episode_comments`): $0.0025 per call · about 20 comments per page
- [Bilibili game review replies](https://okdata.online/apis/bilibili/games/reviews/replies/list/) (`bilibili.list.game_review_replies`): $0.0025 per call · about 10 comments per page
- [Zhihu pin comments](https://okdata.online/apis/zhihu/pins/comments/list/) (`zhihu.list.pin_comments`): $0.0025 per call · about 20 comments per page
- [Zhihu question comments](https://okdata.online/apis/zhihu/questions/comments/list/) (`zhihu.list.question_comments`): $0.0025 per call · about 10 comments per page
- [Zhihu article comments](https://okdata.online/apis/zhihu/articles/comments/list/) (`zhihu.list.article_comments`): $0.0025 per call · about 20 comments per page
- [JD.com product questions](https://okdata.online/apis/jd/products/questions/list/) (`jd.list.product_questions`): $0.005 per call · about 10 comments per page
- [JD.com answers to a question](https://okdata.online/apis/jd/questions/answers/list/) (`jd.list.question_answers`): $0.005 per call · about 10 comments per page
- [Douban group topic replies](https://okdata.online/apis/douban/groups/topics/replies/list/) (`douban.list.topic_replies`): $0.0035 per call · about 100 comments per page
- [Hongguo review and comment replies](https://okdata.online/apis/hongguo/comments/replies/list/) (`hongguo.list.comment_replies`): $0.016 per call · about 20 comments per page
- [Douyin comment search](https://okdata.online/apis/douyin/comments/search/) (`douyin.search.comments`): $0.022 per call · about 10 comments per page
- [Lemmy community comments](https://okdata.online/apis/lemmy/communities/comments/list/) (`lemmy.list.community_comments`): $0.0035 per call · about 10 comments per page
- [LowEndTalk discussion replies](https://okdata.online/apis/lowendtalk/posts/comments/list/) (`lowendtalk.list.post_comments`): $0.0025 per call · about 30 comments per page
- [NodeSeek post replies](https://okdata.online/apis/nodeseek/posts/comments/list/) (`nodeseek.list.post_comments`): $0.0025 per call · about 10 comments per page
- [Rumble video comments](https://okdata.online/apis/rumble/videos/comments/list/) (`rumble.list.video_comments`): $0.0035 per call · about 25 comments per page
- [Baidu Tieba post floors](https://okdata.online/apis/tieba/posts/comments/list/) (`tieba.list.post_comments`): $0.035 per call · about 20 comments per page
