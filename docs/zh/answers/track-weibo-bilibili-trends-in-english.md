网页版：https://okdata.online/zh/answers/track-weibo-bilibili-trends-in-english/

# 怎么把微博热搜和 B 站热搜做成英文日报，给海外同事看？

> 按小时拉微博热搜和 B 站热搜，交给 AI 翻译、合并同一件事，生成英文简报发给海外团队或总部。两个榜各看什么、一次实跑和成本。

**简短回答：**用okdata分别读微博热搜（每次 $0.0025）和 B 站热搜（每次 $0.0025），各返回约 50 条，带排名、话题和热度，海外服务器也能调，不用账号。两个榜拉一次共 $0.005，话题名很短，交给任何大模型都能翻成英文、合并成一份简报。

在外企、出海公司或者给海外客户做代理的团队，常被要求每天交一份「中国社交媒体今天在聊什么」的英文简报。手工做的流程大多是：刷微博热搜、刷 B 站、截图、翻译、贴进邮件，一天下来半小时没了，周末还没人做。

两个榜各是一次接口调用，按顺序返回话题和平台显示的热度。把这些行交给大模型，英文简报几秒钟就出来，可以定时自动发。

## 两个榜各看什么

| 榜单 | 主要内容 | 接口 | 价格 |
|---|---|---|---|
| 微博热搜 | 社会新闻、明星、政策、突发事件，已去掉推广位 | [微博热搜](/zh/apis/weibo/trends/list/) | $0.0025 |
| B 站热搜 | 年轻人在搜什么：游戏、科技、动漫、体育 | [B 站热搜](/zh/apis/bilibili/trends/list/) | $0.0025 |
| B 站热门视频 | 热点背后的视频，带播放、点赞和评论 | [热门视频](/zh/apis/bilibili/videos/trending/) | $0.0025 |

某个话题需要背景时，用[微博搜索](/zh/apis/weibo/posts/search/)（$0.0025）看看大家具体在说什么。

## 真实跑一次是什么样

2026 年 11 月 27 日北京时间 11:36，两个榜各拉了一次，各 50 条。

| 排名 | 微博热搜 | B 站热搜 |
|---|---|---|
| 1 | 女子因超40岁被酒店拒办入住 | WBG官宣Elk离队 |
| 2 | 警方回应50余人摘蜜桔仅留下10元 | 复联5终极预告揭秘了哪些剧情 |
| 3 | 服务贸易发展十五五规划来了 | 英伟达与铠侠将显存扩至百万GB |
| 4 | — | DeepSeek上线价格计算功能 |
| 5 | 赖冠霖一下就get到了赵昭仪的愤怒 | OpenAI发布重量级物理论文 |

做简报前有三点要知道：

- **两个榜几乎不重合。** B 站前十没有一条出现在微博榜上。微博偏社会新闻和政策，B 站偏 AI、芯片、游戏和体育，只看一个会漏掉一半。
- **同一件事，两边标题不一样。** 英雄联盟转会两边都上了：微博有三条是 Viper 告别（第 7、10、28 位），B 站第一是 WBG 官宣 Elk 离队。按关键词对不上，要让大模型把相关话题归到一起。
- **热度不能跨平台比。** B 站第一是 1474 万，微博第一是 117 万。只拿同一个话题跟它自己的过去比。微博的排名还会跳号（这次缺第 4、8 位），那是被去掉的推广位。

## 每小时一份英文简报

1. 每小时拉一次两个榜，每次结果带时间存下来。
2. 标出比上一次新上榜、或者上升超过十位的话题。
3. 把标出来的行交给大模型：翻成英文、合并同一件事、每条补一句背景。
4. 发到 Slack、飞书或邮件。

两个榜每小时一次，一个月共 $3.60。接上 [okdata 的 MCP 服务](/zh/mcp/)后，在 Claude、Cursor 里也能直接问：「微博和 B 站现在在热什么？翻成英文，按事件归类。」

B 站热门榜之外的搜索、评论、UP 主资料和报价，见[海外团队怎么拿到 B 站数据](/zh/answers/bilibili-data-outside-china-english/)。

新注册的账户一般自带 $0.20 试用额度。

## 用到的接口

- [微博热搜](https://okdata.online/zh/apis/weibo/trends/list/) `weibo.trends.list`：$0.0025/次 · 每页约 50 条榜单
- [B站热搜榜](https://okdata.online/zh/apis/bilibili/trends/list/) `bilibili.trends.list`：$0.0025/次 · 每页约 50 条榜单
- [B站综合热门](https://okdata.online/zh/apis/bilibili/videos/trending/) `bilibili.videos.trending`：$0.0025/次 · 每页约 20 条视频
- [微博搜索](https://okdata.online/zh/apis/weibo/posts/search/) `weibo.posts.search`：$0.0025/次 · 每页约 10 条帖子

## 更多微博内容

- [微博 API](https://okdata.online/zh/apis/weibo/)
- [B站 API Python 教程：搜索、视频数据、评论和热门榜（2026）](https://okdata.online/zh/guides/bilibili-api-python/)
- [微博 API Python 教程：关键词搜索、用户资料和热搜（2026）](https://okdata.online/zh/guides/weibo-api-python/)
- [怎么做一个每天早上把微博、抖音、B站、小红书热榜用 AI 总结后推到群里的机器人？](https://okdata.online/zh/answers/ai-hot-search-digest-bot/)
- [B站热门榜有接口吗？](https://okdata.online/zh/answers/bilibili-popular-board-api/)
- [有没有一个接口能拿到微博、B站、抖音、小红书的热榜？](https://okdata.online/zh/answers/china-hot-lists-one-api/)
- [怎么让 DeepSeek 读到今天的微博热搜和抖音热搜？](https://okdata.online/zh/answers/deepseek-weibo-douyin-hot-search/)
- [热搜榜上的热度值，是搜索次数吗？](https://okdata.online/zh/answers/hot-search-heat-value-meaning/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [热榜接口](https://okdata.online/zh/roles/trends-list/)
- [内容搜索接口](https://okdata.online/zh/roles/posts-search/)
- [热门内容接口](https://okdata.online/zh/roles/posts-trending/)
- [微博热搜：今日榜单](https://okdata.online/zh/tools/hot-search/weibo/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-27）：

- https://okdata.online/apis/weibo/trends/list/

更新于 2026-12-12
