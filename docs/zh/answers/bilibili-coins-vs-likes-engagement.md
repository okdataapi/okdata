网页版：https://okdata.online/zh/answers/bilibili-coins-vs-likes-engagement/

# B 站 UP 主的粉丝是不是真认他，除了播放和点赞还能看什么？

> B 站投币要花观众自己的硬币，点赞不花钱。按 UP 主拉最新视频的播放、点赞、投币、收藏，算投币率，看谁的观众是真粉。附真实数据、费用和每周表格做法。

**简短回答：**看投币率，也就是投币数除以播放。硬币每天就那么几个，观众只投给自己认的 UP 主，点赞则顺手就点。用okdata读每位 UP 主的资料、投稿列表和最新 5 条视频，一位花 $0.0175，不用 B 站账号。我们实跑时，两条都过百万播放的视频，投币率一条 2.2%、一条 0.044%，差 50 倍，只看播放和点赞根本看不出来。

挑 B 站 UP 主投放，代理商给的表里通常是粉丝、播放、点赞，每个人看着都不小。表里没写的是：观众到底是认这个人，还是刷到了顺手看看。

B 站有个别的平台少有的指标：投币。每个用户每天只有几个硬币，投一个就少一个；点赞不花任何东西。所以投币的人占播放的比例，比播放、点赞更能说明粉丝黏不黏。收藏是另一个好用的信号，大家收藏的是想回头再看的东西。

## 读哪些数据

| 数据 | 接口 | 价格 |
|---|---|---|
| UP 主资料：粉丝、视频数、总获赞 | [UP 主资料](/zh/apis/bilibili/users/get/) | $0.0025 |
| UP 主最新投稿列表 | [UP 主投稿](/zh/apis/bilibili/users/videos/list/) | $0.0025 |
| 单条视频：播放、点赞、投币、收藏、转发、评论、弹幕 | [视频详情](/zh/apis/bilibili/videos/get/) | $0.0025 |

UP 主 ID 就是空间链接 `space.bilibili.com/` 后面那串数字。结果都是 JSON，脚本或 AI 拿去就能做表。

## 真实跑一次是什么样

2026 年 11 月 29 日，我们用开源脚本 [bilibili-creator-monitor](https://github.com/okdataapi/bilibili-creator-monitor) 跑了 4 位大 UP 主，每位最新 5 条视频，28 次调用花了 $0.056。其中 11 月 28 日发的两条：

| 视频（11 月 28 日发） | 播放 | 点赞 | 投币 | 投币率 |
|---|---|---|---|---|
| 影视飓风《7秒半的视频做1年？陶阿狗君的幕后有多离谱？》 | 2,069,070 | 128,005 | 45,873 | 2.2% |
| 央视新闻《“学中文，去东北！”》 | 1,030,918 | 76,498 | 455 | 0.044% |

两条都过了百万播放，点赞都上万，投币率却差了 50 倍。影视飓风 25 号那条《去了一趟纽约。》446 万播放、投币 75,482，也有 1.7%。新闻号触达的人多，看完点个赞就走；有铁粉的 UP 主，观众会掏硬币。

粉丝数也有意思。和 6 天前那次比，4 位里粉丝最多的罗翔说刑法（3218 万）少了 2,353 个粉，影视飓风多了 41,913 个。盘子大和正在涨是两回事。

## 每周一张互动表

1. 把要比较的 UP 主按 ID 列好。
2. 每周读一次每位的资料、投稿列表和最新 5 条视频。
3. 每条视频记播放、点赞、投币、收藏，算投币率和收藏率。
4. 用最近几条的中位数比，别拿一条爆款下结论；再看两周之间粉丝涨了还是掉了。

10 位 UP 主每周跑一次，一个月 $0.70。同样的调用也能通过 [okdata MCP 服务](/zh/mcp/)在 Claude、Cursor 里用，直接问：「这 10 位 B 站 UP 主，谁最近 5 条视频的投币率最高？」

数字都是读取那一刻的。昨天刚发的视频还在涨，比较时尽量拿发布时间差不多的视频。

新注册的账户一般自带 $0.20 试用额度。

## 用到的接口

- [B站用户资料](https://okdata.online/zh/apis/bilibili/users/get/) `bilibili.users.get`：$0.0025/次
- [B站用户投稿](https://okdata.online/zh/apis/bilibili/users/videos/list/) `bilibili.users.videos.list`：$0.0025/次 · 每页约 30 条视频
- [B站视频详情](https://okdata.online/zh/apis/bilibili/videos/get/) `bilibili.videos.get`：$0.0025/次

## 更多B站内容

- [B站 API](https://okdata.online/zh/apis/bilibili/)
- [B站 API Python 教程：搜索、视频数据、评论和热门榜（2026）](https://okdata.online/zh/guides/bilibili-api-python/)
- [想找某个领域的 B 站 UP 主做推广，怎么筛？](https://okdata.online/zh/answers/bilibili-find-up-creators-for-sponsorship/)
- [做竞品监控，有没有能同时拿抖音、小红书、B站数据的 API 服务？](https://okdata.online/zh/answers/competitor-monitoring-douyin-xiaohongshu-bilibili/)
- [海外团队怎么拿到 B 站数据，还要英文的？](https://okdata.online/zh/answers/bilibili-data-outside-china-english/)
- [怎么抓取 B 站视频下面的评论？](https://okdata.online/zh/answers/bilibili-video-comments-api/)
- [ChatGPT 或 Claude 能总结 B 站视频吗？（2026）](https://okdata.online/zh/answers/can-ai-summarize-bilibili-video/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [账号信息接口](https://okdata.online/zh/roles/accounts-get/)
- [账号作品列表接口](https://okdata.online/zh/roles/accounts-posts-list/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)
- [B站热搜榜：今日榜单](https://okdata.online/zh/tools/hot-search/bilibili/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-29）：

- https://github.com/okdataapi/bilibili-creator-monitor

更新于 2026-11-29
