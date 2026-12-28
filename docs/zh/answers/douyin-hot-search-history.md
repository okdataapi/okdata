网页版：https://okdata.online/zh/answers/douyin-hot-search-history/

# 抖音热搜的历史数据去哪里找？

> 抖音只展示当前热搜榜。怎样自己按小时存档，存一年要花多少钱，以及还有哪些地方可能有历史数据。

**简短回答：**抖音自己只展示此刻的榜单，历史数据只能靠有人持续去拉、去存。用 okdata 可以自建存档：一次调用拿到整张榜单，$0.0025；每小时存一次，一个月 $1.80，一年 $21.90。

研究舆论注意力怎么流动的学者，或者想确认去年春天那次营销有没有上过热榜的品牌，需要的是几周、几个月前榜单的样子。抖音不提供这个。App 里只有当前的榜单，一个话题掉出去，就从榜上消失了。凡是存在的历史数据，都是当时有人在持续抓取并保存下来的。

## 从现在开始记录

[抖音热搜榜](/zh/apis/douyin/trends/list/)一次调用就返回完整的当前榜单，约 50 条，每条有排名、热词和热度。每份快照连同 `meta.fetched_at` 一起存下来，从今天起你就有了一条时间序列。

| 频率 | 每月调用 | 每月 | 每年 |
|---|---|---|---|
| 每天 9 点一次 | 30 | $0.075 | $0.9125 |
| 每小时一次 | 720 | $1.80 | $21.90 |
| 每 10 分钟一次 | 4,320 | $10.80 | — |

一般选每小时一次：很多话题几个小时内就上榜又下榜，每天一次会漏掉。

## 最简单的存档脚本

```python
# crontab: 0 * * * *  python3 archive_douyin_hot.py
import json, os, requests

r = requests.get(
    "https://api.okdata.online/v1/douyin/list/trends",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    timeout=60,
)
body = r.json()
if body["code"] == "ok":
    with open("douyin_hot.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"at": body["meta"]["fetched_at"], "items": body["data"]["items"]}, ensure_ascii=False) + "\n")
```

调用失败的话记一笔日志，下一个小时会补上；请求到了平台的失败也照常计费。有了这份 JSONL，就能算出每个热词第一次上榜的时间、最高排名和在榜时长。

## 限制

- 不能回溯。开始记录之前的榜单，API 给不了。
- 只有主榜，没有抖音的分类榜单。
- `heat` 是抖音自己的热度指数，适合在同一份快照里排序、看随时间的变化，不是精确的搜索次数。

## 历史数据还能从哪来

- **热榜存档类开源项目。**GitHub 上有一些项目每天保存各平台热榜快照，其中包括抖音。用之前先确认它覆盖的日期和频率是否满足你的需要。
- **巨量算数。**能看一个关键词在一段时间里的搜索热度，就算某个话题从没上过榜，也能回答它当时有多热。
- **抖音创作者工具。**抖音热点宝给创作者展示近期热点和分析。

如果你关心的是已经过去的某段时间，先去这些地方找。往后的数据，自己按小时存档是最完整的。团队拿这份存档能做什么，可以看[趋势研究方案](/zh/solutions/trend-research/)。

## 用到的接口

- [抖音热搜榜](https://okdata.online/zh/apis/douyin/trends/list/) `douyin.trends.list`：$0.0025/次 · 每页约 50 条榜单

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [怎么做一个每天早上把微博、抖音、B站、小红书热榜用 AI 总结后推到群里的机器人？](https://okdata.online/zh/answers/ai-hot-search-digest-bot/)
- [有没有一个接口能拿到微博、B站、抖音、小红书的热榜？](https://okdata.online/zh/answers/china-hot-lists-one-api/)
- [怎么让 DeepSeek 读到今天的微博热搜和抖音热搜？](https://okdata.online/zh/answers/deepseek-weibo-douyin-hot-search/)
- [热搜榜上的热度值，是搜索次数吗？](https://okdata.online/zh/answers/hot-search-heat-value-meaning/)
- [OpenClaw（龙虾）里怎么装小红书、抖音、公众号的数据 Skill？](https://okdata.online/zh/answers/openclaw-xiaohongshu-douyin-skill/)
- [有没有获取抖音热搜榜的 API？](https://okdata.online/zh/answers/douyin-hot-search-api/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/ctts/TopSearch/issues/6

更新于 2026-11-12
