网页版：https://okdata.online/zh/answers/bilibili-popular-board-api/

# B站热门榜有接口吗？

> 通过 API 获取 B 站当前的综合热门：每条视频的标题、UP 主、播放、点赞、投币和推荐理由，每次快照的费用，以及怎么自己攒历史榜单。

**简短回答：**有。okdata 的 B站综合热门接口返回 B 站当前在推的热门视频，每页 20 条，带标题、UP 主、播放、点赞、投币、收藏、弹幕、分区和推荐理由，每次 $0.0025。每天抓三次、抓一个月是 $0.225。不用传参数，不用登录，也不用 Cookie。

每天早上看一眼 B 站热门，内容团队很快就能知道这周什么形式在爆：一个新梗、一次游戏版本更新、一种突然人人都在模仿的讲解方式。手动刷网页也能看，可一旦想把它放进表格、和上周对比，或者开晨会前让模型先总结一遍，就需要拿到结构化的数据了。

## 用哪个接口

[B站综合热门](/zh/apis/bilibili/videos/trending/)不需要任何参数，每页 20 条视频，顺序就是热门榜上的顺序。每一条有：

- `id`，BV 号；`url`，视频链接
- `title` 和 `text`，标题和简介
- `author`，UP 主的 ID 和昵称
- `published_at`，发布时间
- `metrics`，播放、点赞、评论、分享和收藏
- 加上 `view=full` 时的 `ext`：投币、弹幕、时长、分区、IP 属地，以及 B 站给的推荐理由（比如「8万点赞」）

榜单不止一页。把 `page.next_cursor` 作为 `cursor` 传回去就能往下翻，每翻一页算一次调用。

想看某一条下面观众在说什么，把 BV 号交给 [B站视频评论](/zh/apis/bilibili/videos/comments/list/)，每页 $0.0025。

别和 [B站热搜榜](/zh/apis/bilibili/trends/list/)弄混：那张榜每行是一个搜索词，最多 50 个，`heat` 是 B 站自己的热度值，链接打开的是 B 站搜索，不是视频。两张榜我们都在存：[B站热搜](/zh/tools/hot-search/bilibili/)每 4 小时读一次，[B站热门视频](/zh/tools/hot-search/bilibili/videos/)每天一次。

## 费用

| 用法 | 调用次数 | 费用 |
|---|---|---|
| 抓一次，只要第一页 | 1 | $0.0025 |
| 每天三次，抓 30 天 | 90 | $0.225 |
| 同上，每次翻三页 | 270 | $0.675 |
| 每天一次，再读前 10 条的第一页热门评论 | 30 + 300 | $0.825 |

## 早报脚本

```python
import json, os, datetime, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

body = requests.get(API + "/v1/bilibili/trending/videos", headers=H,
                    params={"view": "full"}, timeout=60).json()
if body["code"] != "ok":
    raise SystemExit(f"{body['code']}: {body['message']}")

top = []
for i, v in enumerate(body["data"]["items"][:10], 1):
    m, ext = v["metrics"], v.get("ext") or {}
    top.append({"排名": i, "标题": v["title"], "UP主": v["author"]["name"],
                "播放": m["views"], "点赞": m["likes"], "投币": ext.get("coins"),
                "分区": ext.get("category"), "推荐理由": ext.get("recommend_reason"), "链接": v["url"]})

stamp = datetime.date.today().isoformat()
json.dump(top, open(f"bili-popular-{stamp}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
```

每天跑一次，文件按日期存，一个月后就有了自己的热门榜档案。

## 榜单里没有的东西

- 没有热度分，也不按播放排。12 月 18 日 17:23 读到的第一页 20 条，第一条 110.2 万播放，播放最多的一条（463.0 万）排在第 15。想按播放看，自己按 `metrics.views` 排。
- 只有当前的综合热门。分区排行榜、每周必看、入站必刷都不在接口目录里。
- 没有历史榜单接口。想看上个月的热门，只能从现在开始自己存快照，像上面那样一天一个文件就够了。

## 别的办法

开源项目 DailyHotApi 和 RSSHub 都有 B 站热门的路由，自己部署不花钱，手上已经在跑其中一个的话很合适。只是随手看看，B 站首页的热门页就是数据源本身。想把 B 站热门和微博、抖音热搜放在一起看，参考[趋势研究方案](/zh/solutions/trend-research/)。

## 用到的接口

- [B站综合热门](https://okdata.online/zh/apis/bilibili/videos/trending/) `bilibili.videos.trending`：$0.0025/次 · 每页约 20 条视频
- [B站视频评论](https://okdata.online/zh/apis/bilibili/videos/comments/list/) `bilibili.videos.comments.list`：$0.0025/次 · 每页约 20 条评论
- [B站热搜榜](https://okdata.online/zh/apis/bilibili/trends/list/) `bilibili.trends.list`：$0.0025/次 · 每页约 50 条榜单

## 更多B站内容

- [B站 API](https://okdata.online/zh/apis/bilibili/)
- [B站 API Python 教程：搜索、视频数据、评论和热门榜（2026）](https://okdata.online/zh/guides/bilibili-api-python/)
- [海外团队怎么拿到 B 站数据，还要英文的？](https://okdata.online/zh/answers/bilibili-data-outside-china-english/)
- [怎么把微博热搜和 B 站热搜做成英文日报，给海外同事看？](https://okdata.online/zh/answers/track-weibo-bilibili-trends-in-english/)
- [怎么做一个每天早上把微博、抖音、B站、小红书热榜用 AI 总结后推到群里的机器人？](https://okdata.online/zh/answers/ai-hot-search-digest-bot/)
- [有没有一个接口能拿到微博、B站、抖音、小红书的热榜？](https://okdata.online/zh/answers/china-hot-lists-one-api/)
- [怎么让 DeepSeek 读到今天的微博热搜和抖音热搜？](https://okdata.online/zh/answers/deepseek-weibo-douyin-hot-search/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [评论接口](https://okdata.online/zh/roles/posts-comments-list/)
- [热榜接口](https://okdata.online/zh/roles/trends-list/)
- [热门内容接口](https://okdata.online/zh/roles/posts-trending/)
- [B站热搜榜：今日榜单](https://okdata.online/zh/tools/hot-search/bilibili/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/imsyy/DailyHotApi/issues/48
- https://github.com/SocialSisterYi/bilibili-API-collect/pull/465

更新于 2026-12-18
