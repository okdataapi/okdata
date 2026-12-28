网页版：https://okdata.online/zh/answers/hot-search-heat-value-meaning/

# 热搜榜上的热度值，是搜索次数吗？

> 微博、抖音、小红书、B 站热搜上的热度各是什么：都是平台自己算的值，不是单纯的搜索次数。以及怎样比较热度才不会读错。

**简短回答：**不是。微博的热度是搜索、发博、阅读和互动的综合值；抖音的热度是平台自己的指数；小红书的分数在 App 里显示为“多少人在看”；B 站热搜的热度也是平台自己的分数，不是播放量。okdata 把它们都放在各榜单的 heat 字段里，比如微博热搜每次 $0.0025，但几个平台的口径互相不能比。

微博热搜第一名旁边写着 878353，周报里写成“搜索量 87.8 万”。这是误读。国内四个热榜没有一个公布原始搜索次数，各家印的都是自己算出来的数，测的东西不一样，量级也不一样。

## 各平台的热度到底是什么

| 平台 | `heat` 是什么 | 2026 年 11 月 11 日我们取到的一份榜单里的范围 |
|---|---|---|
| 微博热搜 | 微博的热度值。按微博 2021 年公布的规则，计算方式是（搜索热度 + 讨论热度 + 传播热度）× 互动率，分别对应搜索量、原创和转发、阅读量、结果页互动率 | 第 50 名约 7.2 万，第 1 名约 87.8 万 |
| 抖音热搜 | 抖音的热度值。我们没有找到公开的计算方法说明 | 约 770 万到 1160 万；置顶的第一行没有热度 |
| 小红书热点话题 | App 里显示为“多少万人在看”的那个分数 | 约 1800 万到 2400 万 |
| B 站热搜 | B 站自己的热度值，没有公开算法。不是播放量：12 月 18 日 17:23 排第 5 的词热度 146.8 万，按它搜出来排第一的视频 37.8 万播放；同一次读取里相邻两名有时只差 1，更像排序分 | 12 月 18 日 17:23 那份：第 50 名约 40.2 万，第 1 名约 162.8 万 |
| B 站综合热门 | 不是搜索榜，是视频榜，另一个接口（[B站综合热门](/zh/apis/bilibili/videos/trending/)）：看的是每条视频的播放量 `metrics.views` | 12 月 18 日 17:23 第一页 36.3 万到 463.0 万 |

还有两点会影响你怎么看排名。2026 年 4 月起，微博热搜在实时热度之外又加了大众关注度、领域关注度和内容质量度参与排序，所以热度低的话题也可能排在热度高的前面。另外，微博 2021 年的规则里说明第 3、6 位下面各有一个标“商”的广告位；okdata 返回的微博热搜已经去掉了推广行。

## 怎么用热度才不会读错

- **在同一张榜里比。**热度能告诉你，同一时刻同一平台上，第一名比第十名领先多少。
- **在同一平台上按时间比。**每次快照都把 `meta.fetched_at` 存下来，就能看到一个话题怎么上升、见顶、回落。
- **跨平台只比排名，或者比“占本榜第一名的百分比”，**别比原始热度。微博 87.8 万、抖音 1100 万，不代表抖音的关注度是微博的 12 倍。
- **报告里别写成“搜索量”。**写“微博热度值”“抖音热度值”才准确。

| 快照 | 调用次数 | 费用 |
|---|---|---|
| 四个榜各取一次 | 4 | $0.0425 |
| 微博热搜每小时一次，一天 | 24 | $0.06 |
| 四个榜每小时一次，30 天 | 2,880 | $30.60 |

## 示例

取四个榜单，把每一行的热度换算成“占本榜第一名的百分比”，这样才能放在一起看：

```python
import os, requests

H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
BOARDS = {
    "weibo": "https://api.okdata.online/v1/weibo/list/trends",
    "douyin": "https://api.okdata.online/v1/douyin/list/trends",
    "xiaohongshu": "https://api.okdata.online/v1/xiaohongshu/list/trends",
    "bilibili": "https://api.okdata.online/v1/bilibili/list/trends",
}

for name, url in BOARDS.items():
    body = requests.get(url, headers=H, params={"fields": "rank,name,heat"}, timeout=60).json()
    if body["code"] != "ok":
        print(name, body["code"]); continue
    rows = [r for r in body["data"]["items"] if r.get("heat")]
    top = max(r["heat"] for r in rows)
    for r in rows[:5]:
        print(f"{name:<12} #{r['rank']:<3} {r['heat'] / top:6.1%}  {r['name']}")
```

## 限制

- `heat` 可能为 null，比如抖音置顶的那一行。这一行别删，排名照样算数。
- 平台会不打招呼地改公式，微博 2026 年就改过一次。做长期序列时，把已知的规则变化日期标出来。
- 排名取的是榜单自己的顺序。[热榜工具](/zh/tools/hot-search/weibo/)可以在浏览器里看同样的榜单，[微博热搜接口](/zh/apis/weibo/trends/list/)页面列出了全部字段。

想给任意一个榜单留历史记录，可以看[抖音热搜历史怎么存](/zh/answers/douyin-hot-search-history/)和[一个接口拿国内几个热榜](/zh/answers/china-hot-lists-one-api/)。

## 用到的接口

- [微博热搜](https://okdata.online/zh/apis/weibo/trends/list/) `weibo.trends.list`：$0.0025/次 · 每页约 50 条榜单
- [抖音热搜榜](https://okdata.online/zh/apis/douyin/trends/list/) `douyin.trends.list`：$0.0025/次 · 每页约 50 条榜单
- [小红书热点话题](https://okdata.online/zh/apis/xiaohongshu/trends/list/) `xiaohongshu.trends.list`：$0.035/次 · 每页约 20 条榜单
- [B站热搜榜](https://okdata.online/zh/apis/bilibili/trends/list/) `bilibili.trends.list`：$0.0025/次 · 每页约 50 条榜单

## 更多微博内容

- [微博 API](https://okdata.online/zh/apis/weibo/)
- [B站 API Python 教程：搜索、视频数据、评论和热门榜（2026）](https://okdata.online/zh/guides/bilibili-api-python/)
- [微博 API Python 教程：关键词搜索、用户资料和热搜（2026）](https://okdata.online/zh/guides/weibo-api-python/)
- [怎么做一个每天早上把微博、抖音、B站、小红书热榜用 AI 总结后推到群里的机器人？](https://okdata.online/zh/answers/ai-hot-search-digest-bot/)
- [有没有一个接口能拿到微博、B站、抖音、小红书的热榜？](https://okdata.online/zh/answers/china-hot-lists-one-api/)
- [热搜能挂多久？微博、抖音、小红书热点的寿命对比](https://okdata.online/zh/answers/china-trending-topics-how-long/)
- [一个话题能在微博热搜停留多久？与小红书、抖音相比如何？](https://okdata.online/zh/answers/weibo-hot-search-one-day-topics/)
- [怎么让 DeepSeek 读到今天的微博热搜和抖音热搜？](https://okdata.online/zh/answers/deepseek-weibo-douyin-hot-search/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [热榜接口](https://okdata.online/zh/roles/trends-list/)
- [微博热搜：今日榜单](https://okdata.online/zh/tools/hot-search/weibo/)

## 资料来源

- [IT之家：新浪公布微博热搜管理规则与热度计算公式（2021-08-23）](https://www.ithome.com/0/570/872.htm) (读取于 2026-11-12)
- [IT之家：微博热搜排序算法升级，新增三个维度（2026-04-29）](https://www.ithome.com/0/944/983.htm) (读取于 2026-11-12)

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/justjavac/weibo-trending-hot-search/issues/14
- https://github.com/vikiboss/60s/issues/49
- https://www.v2ex.com/t/1195988

更新于 2026-12-18
