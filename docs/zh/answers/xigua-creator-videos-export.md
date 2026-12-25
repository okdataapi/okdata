网页版：https://okdata.online/zh/answers/xigua-creator-videos-export/

# 西瓜视频博主的视频播放量怎么批量查？

> 用西瓜视频创作者的用户 ID 或主页链接，按时间倒序分页拿全部视频的标题、播放、点赞、评论、分享和时长。11 月 29 日实跑数据和每页价格。

**简短回答：**把西瓜视频博主的用户 ID 或 ixigua.com/home/ 主页链接交给 okdata 社媒数据 API 的西瓜视频创作者作品接口，每页约 30 条，按发布时间倒序，带标题、播放、点赞、评论、分享、收藏和时长，$0.0025 一页，不用登录。翻 10 页、约 300 条视频是 $0.025。

西瓜视频的创作者和头条号是同一套账号，很多媒体和中视频作者两边同时发。要评估一个号在西瓜上的表现，得一条条点开看播放，主页列表里也看不出谁高谁低，更没有导出。

## 拿到用户 ID

西瓜主页链接长这样：`ixigua.com/home/51050126444/`，`/home/` 后面的数字就是用户 ID，和头条号的用户 ID 是同一个。也可以直接把主页链接填进 `url`，接口会自己读出 ID。

## 返回什么

调[西瓜视频创作者作品](/zh/apis/xigua/users/videos/list/)，`id` 或 `url` 二选一。按发布时间从新到旧，每页约 30 条，每条有：

- `title`：视频标题
- `published_at`：发布时间
- `metrics.views` / `likes` / `comments` / `shares` / `favorites`：播放、点赞、评论、分享、收藏
- `url`：视频链接

翻页传上一页的 `page.next_cursor`。转发数西瓜不公开，所以 `metrics.reposts` 永远是空的。

## 实跑一次

2026 年 11 月 29 日拉了「闪电新闻」（山东广播电视台，用户 ID 51050126444）的第一页，30 条视频，发布时间从 11 月 20 日到 11 月 27 日，花了 $0.002。30 条里播放最高的是 11 月 27 日一条高新视频大赛的报道，1,121 次；最低的 47 次，大部分在一两百到四五百之间。同一个号在头条上有 559 万粉丝，西瓜上的单条播放却只有几百，说明这个号的流量主要不在西瓜。拿这种数据评估合作，比看总粉丝数靠谱得多。

## 配合哪些接口

| 要什么 | 接口 | 价格 |
|---|---|---|
| 作品列表 | [西瓜视频创作者作品](/zh/apis/xigua/users/videos/list/) | $0.0025 一页 |
| 创作者资料：粉丝、获赞、视频数 | [西瓜视频创作者资料](/zh/apis/xigua/users/get/) | $0.0025 |
| 单条视频详情 | [西瓜视频详情](/zh/apis/xigua/videos/get/) | $0.005 |

脚本按 cursor 翻页，把标题、日期、播放、点赞写进 CSV。只想要头条号的粉丝数，看[头条号粉丝数怎么查](/zh/answers/toutiao-account-followers/)。注册送试用额度。

## 用到的接口

- [西瓜视频创作者作品](https://okdata.online/zh/apis/xigua/users/videos/list/) `xigua.users.videos.list`：$0.0025/次 · 每页约 30 条视频
- [西瓜视频创作者资料](https://okdata.online/zh/apis/xigua/users/get/) `xigua.users.get`：$0.0025/次
- [西瓜视频详情](https://okdata.online/zh/apis/xigua/videos/get/) `xigua.videos.get`：$0.005/次

## 更多西瓜视频内容

- [西瓜视频 API](https://okdata.online/zh/apis/xigua/)
- [账号信息接口](https://okdata.online/zh/roles/accounts-get/)
- [账号作品列表接口](https://okdata.online/zh/roles/accounts-posts-list/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-29）：

- https://okdata.online/zh/apis/xigua/users/videos/list/

更新于 2026-11-29
