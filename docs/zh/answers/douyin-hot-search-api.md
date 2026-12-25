网页版：https://okdata.online/zh/answers/douyin-hot-search-api/

# 有没有获取抖音热搜榜的 API？

> 以 JSON 获取抖音热榜：排名、热词和热度值，多久拉一次合适、要花多少钱，以及怎么找到每个热点背后的视频。

**简短回答：**有。okdata 的抖音热搜榜接口一次调用返回当前榜单，约 50 条，每条有排名、热词和热度值，$0.0025 一次。每小时拉一次，一天 $0.06；想看某个热点下的视频，再调一次视频搜索，每页 $0.022。

一家媒体希望，只要有和自己报道领域相关的话题冲进抖音热榜前十，就自动往群里发一条消息。一个品牌团队想每天早上收到一份榜单摘要，把和品类相关的条目标出来。两者都需要定时拿到结构化的榜单数据，而直接爬 App 的热榜页面，意味着要搞定签名、设备参数和浏览器。一次 API 调用就能拿到整张榜单的 JSON。

## 接口

[抖音热搜榜](/zh/apis/douyin/trends/list/)不需要任何参数。调用一次返回当前的主热搜榜，约 50 条，每条有：

- `rank`：榜单位置；
- `name`：抖音展示的热词；
- `heat`：抖音的热度值；
- `url`：这个词在 douyin.com 上的搜索链接。

## 定时拉取的费用

| 频率 | 每天调用 | 每天 | 30 天 |
|---|---|---|---|
| 每小时一次 | 24 | $0.06 | $1.80 |
| 每 15 分钟一次 | 96 | $0.24 | $7.20 |
| 每小时一次，另外每天给 3 个新热点各搜 1 页 | 27 | $0.126 | — |

## 示例

```bash
curl -s "https://api.okdata.online/v1/douyin/list/trends" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  | jq -r '.data.items[:10][] | "\(.rank). \(.name)  \(.heat)"'
```

想看某个热词下的视频，把 `name` 传给[视频搜索](/zh/apis/douyin/videos/search/)，用 `sort=most_liked`。

## 需要知道的

- 这是主热搜榜。挑战榜、上升热点榜和近 24 小时搜索热榜用[抖音热点榜](/zh/apis/douyin/hotspots/list/)接口取，board 分别传 challenges、rising、searches；挑战榜每天的存档在[抖音挑战榜](/zh/tools/hot-search/douyin/challenges/)。娱乐榜、社会榜、音乐榜不在目录里。
- 挑战榜上的挑战多数就是一个同名 #话题#：先用[抖音话题搜索](/zh/apis/douyin/hashtags/search/)按名字拿到话题 ID，再用[抖音话题视频](/zh/apis/douyin/hashtags/videos/list/)列出下面的视频，sort=popular 按点赞最多，latest 按最新发布。
- 第一条可能是抖音置顶的话题，没有热度值，`heat` 为 null。排名按榜单顺序给出。
- 返回里没有历史数据。想要历史，就每次连同 `meta.fetched_at` 存一份快照。
- 频率限制按 key 计算，响应头 `X-RateLimit-Remaining` 会告诉轮询程序还剩多少余量，什么时候该等一等。

## 其他选择

个人看看的话，抖音 App 里的热榜免费。热榜聚合网站把几个平台的榜单放在一起，适合随手看看。创作者工具里的抖音热点宝面向创作者提供更多分析。要接进自己的系统做预警和存档，用 API 更简单。如果同时关注微博，也能取[微博热搜](/zh/apis/weibo/trends/list/)；两边一起做的方案见[趋势研究方案](/zh/solutions/trend-research/)。

## 用到的接口

- [抖音热搜榜](https://okdata.online/zh/apis/douyin/trends/list/) `douyin.trends.list`：$0.0025/次 · 每页约 50 条榜单
- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.videos.search`：$0.022/次 · 每页约 7 条视频
- [抖音热点榜](https://okdata.online/zh/apis/douyin/hotspots/list/) `douyin.hotspots.list`：$0.0025/次 · 每页约 50 条榜单
- [抖音话题搜索](https://okdata.online/zh/apis/douyin/hashtags/search/) `douyin.hashtags.search`：$0.022/次 · 每页约 20 条结果
- [抖音话题视频](https://okdata.online/zh/apis/douyin/hashtags/videos/list/) `douyin.hashtags.videos.list`：$0.0025/次 · 每页约 10 条视频

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [OpenClaw（龙虾）里怎么装小红书、抖音、公众号的数据 Skill？](https://okdata.online/zh/answers/openclaw-xiaohongshu-douyin-skill/)
- [怎么通过 MCP 让 Claude 读取抖音数据？](https://okdata.online/zh/answers/claude-douyin-data-mcp/)
- [怎么找抖音某个品类的爆款视频？](https://okdata.online/zh/answers/douyin-category-viral-videos/)
- [怎么让豆包读到抖音、小红书的数据？](https://okdata.online/zh/answers/doubao-douyin-xiaohongshu-data/)
- [海外公司怎么拿到抖音数据，还要英文的？](https://okdata.online/zh/answers/douyin-data-outside-china-english/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-17）：

- https://github.com/imsyy/DailyHotApi/issues/126
- https://github.com/newsnext/newsnow/issues/272

更新于 2026-12-16
