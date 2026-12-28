网页版：https://okdata.online/zh/answers/china-hot-lists-one-api/

# 有没有一个接口能拿到微博、B站、抖音、小红书的热榜？

> 一个 key、同一种数据结构，拿到微博热搜、B站热搜、抖音热搜和小红书热点话题。每次快照多少钱，以及合并四个榜单的脚本。

**简短回答：**有。okdata 用一个 API key 提供四个热榜，每一行的结构都一样（排名、名称、热度、链接）：微博热搜、B站热搜、抖音热搜和小红书热点话题。四个榜各抓一次共 $0.0425，每小时抓一次、抓 30 天共 $30.60。

品牌的新媒体团队想在每天早上九点看到一屏东西：微博、B 站、抖音、小红书上正在热什么，并排放着，小编午饭前就能决定要不要追某个热点。四个平台各有各的榜单、各有各的页面格式，反爬的脾气也各不相同。用 okdata 的话，同一个 key 调四次，每一行返回的结构都一样。

## 四个榜单

| 榜单 | 接口 | 每次返回 | 价格 |
|---|---|---|---|
| 微博热搜 | [weibo.trends.list](/zh/apis/weibo/trends/list/) | 约 50 条 | $0.0025 |
| B站热搜 | [bilibili.trends.list](/zh/apis/bilibili/trends/list/) | 约 50 条 | $0.0025 |
| 抖音热搜 | [douyin.trends.list](/zh/apis/douyin/trends/list/) | 约 50 条 | $0.0025 |
| 小红书热点话题 | [xiaohongshu.trends.list](/zh/apis/xiaohongshu/trends/list/) | 约 20 条 | $0.035 |

每一行都有 `rank`、`name`、`heat` 和 `url`。四个接口都不需要传参数。

## 按频率算费用

| 频率 | 费用 |
|---|---|
| 四个榜各抓一次 | $0.0425 |
| 每天三次，抓 30 天 | $3.825 |
| 每小时一次，抓 30 天 | $30.60 |

在意预算的话，对照上面的价格，单价高的榜少抓几次。小红书的热点话题本来就比微博热搜变得慢，一天抓几次足够。

## 用 Python 合并

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
BOARDS = {
    "微博": "/v1/weibo/list/trends",
    "B站": "/v1/bilibili/list/trends",
    "抖音": "/v1/douyin/list/trends",
    "小红书": "/v1/xiaohongshu/list/trends",
}

rows = []
for platform, path in BOARDS.items():
    body = requests.get(API + path, headers=H, timeout=60).json()
    if body["code"] != "ok":
        print(platform, body["code"], body["message"])  # 一个榜挂了，不影响其他三个
        continue
    rows += [{"platform": platform, **r} for r in body["data"]["items"][:10]]

for r in rows:
    print(f"{r['platform']}  第{r['rank']}名  {r['name']}  热度={r['heat']}")
```

不想写代码的话，把 [MCP 服务](/zh/mcp/)接进 AI 助手，直接说一句帮我总结今天四个平台的热榜，它会自己调这四个接口。

## 几个平台之间的差别

- `heat` 在各平台含义不同，都是平台自己算的值，口径互不相同。跨平台比较时看排名，别直接比热度。
- 微博热搜返回时已经去掉了推广位。小红书的榜是平台推荐给创作者的话题，更像选题日历，跟新闻热点不是一回事。
- B 站热搜的 `name` 是搜索词，有的就是一条正在火的视频的标题。想要视频本身，用 [B站综合热门](/zh/apis/bilibili/videos/trending/)。
- 没有历史榜单接口。想统计某个话题在榜上待了多久，就把每次的快照存下来。

## 免费的替代方案

开源聚合项目 DailyHotApi 和 RSSHub 覆盖这几个榜，还有知乎、百度、头条、快手等更多来源（这些都不在本接口目录里），自己部署、自己维护就不花钱。团队想要几十个来源、并且有人负责盯着爬虫的话，它们更合适。从一个热点顺藤摸瓜找到背后的帖子和评论，可以看[趋势研究方案](/zh/solutions/trend-research/)。

## 用到的接口

- [微博热搜](https://okdata.online/zh/apis/weibo/trends/list/) `weibo.trends.list`：$0.0025/次 · 每页约 50 条榜单
- [B站热搜榜](https://okdata.online/zh/apis/bilibili/trends/list/) `bilibili.trends.list`：$0.0025/次 · 每页约 50 条榜单
- [抖音热搜榜](https://okdata.online/zh/apis/douyin/trends/list/) `douyin.trends.list`：$0.0025/次 · 每页约 50 条榜单
- [小红书热点话题](https://okdata.online/zh/apis/xiaohongshu/trends/list/) `xiaohongshu.trends.list`：$0.035/次 · 每页约 20 条榜单

## 更多微博内容

- [微博 API](https://okdata.online/zh/apis/weibo/)
- [B站 API Python 教程：搜索、视频数据、评论和热门榜（2026）](https://okdata.online/zh/guides/bilibili-api-python/)
- [微博 API Python 教程：关键词搜索、用户资料和热搜（2026）](https://okdata.online/zh/guides/weibo-api-python/)
- [怎么做一个每天早上把微博、抖音、B站、小红书热榜用 AI 总结后推到群里的机器人？](https://okdata.online/zh/answers/ai-hot-search-digest-bot/)
- [热搜榜上的热度值，是搜索次数吗？](https://okdata.online/zh/answers/hot-search-heat-value-meaning/)
- [热搜能挂多久？微博、抖音、小红书热点的寿命对比](https://okdata.online/zh/answers/china-trending-topics-how-long/)
- [一个话题能在微博热搜停留多久？与小红书、抖音相比如何？](https://okdata.online/zh/answers/weibo-hot-search-one-day-topics/)
- [怎么让 DeepSeek 读到今天的微博热搜和抖音热搜？](https://okdata.online/zh/answers/deepseek-weibo-douyin-hot-search/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [热榜接口](https://okdata.online/zh/roles/trends-list/)
- [微博热搜：今日榜单](https://okdata.online/zh/tools/hot-search/weibo/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/imsyy/DailyHotApi/issues/110
- https://github.com/DIYgod/RSSHub/issues/12148

更新于 2026-12-18
