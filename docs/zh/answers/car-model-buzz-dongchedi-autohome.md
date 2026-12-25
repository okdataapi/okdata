网页版：https://okdata.online/zh/answers/car-model-buzz-dongchedi-autohome/

# 怎么批量看一款车在懂车帝、汽车之家上的视频、文章和口碑？

> 按车型名搜懂车帝的视频、汽车之家的文章和百家号的报道，拿回播放、浏览、点赞、评论数和链接。12 月 11 日实测「特斯拉Model Y」：懂车帝 8 条视频 269 万播放，只有 134 个赞。附代码和费用。

**简短回答：**按车型名分别调 okdata 的懂车帝作品搜索、汽车之家文章搜索和百家号作品搜索，每次 $0.028，一页约 10 条，带标题、作者、发布时间、播放或浏览、点赞、评论数和链接。12 月 11 日搜「特斯拉Model Y」：懂车帝 8 条视频合计约 269 万播放，点赞只有 134 个；汽车之家 10 篇文章合计约 101 万浏览、959 条评论；百家号前 10 条里有 4 条是车主投诉后悬挂问题的报道。

车企市场部、经销商和汽车博主都想知道同一件事：一款车最近在汽车平台上被怎么讲。懂车帝以短视频为主，汽车之家以文章和车家号为主，车主投诉和行业新闻又常常先出现在百度的百家号上。一个个平台翻、一条条记，跟几款车就忙不过来了。三个平台各有搜索接口，按车型名搜，返回的字段格式一样，可以直接拼成一张表。

## 实测：搜「特斯拉Model Y」

12 月 11 日，同一个词在三个平台各搜一页：

| 平台 | 返回 | 合计 | 最高的一条 |
|---|---|---|---|
| 懂车帝 | 8 条视频 | 约 269 万播放、134 个赞、70 条评论 | 158 万播放，103 个赞、55 条评论 |
| 汽车之家 | 10 篇文章 | 约 101 万浏览、493 个赞、959 条评论 | 一篇 Model Y L 上市解读，30 万浏览、445 条评论 |
| 百家号 | 10 条作品 | 带标题、链接、作者和发布时间 | 4 条是 9 月份车主投诉 Model Y L 后悬挂问题的报道 |

几点读法：

- **懂车帝的播放数很大，点赞很少**。8 条视频里有一条 41.8 万播放，只有 7 个赞、0 条评论。比较热度时，看播放和评论，别拿懂车帝的点赞跟抖音比。
- **汽车之家的评论更集中**。新车上市、价格调整这类文章评论多，一篇上市解读就有 445 条评论，适合往下读车主和潜在买家在问什么。
- **百家号适合盯负面**。百家号上有大量新闻媒体的稿件，车主投诉被媒体报道后，往往在这里最先成片出现，按车型名一搜就能看到。要看最近几天的，按最新排序：12 月 11 日按最新排序搜「特斯拉Model Y」，前 10 条是 12 月 3 日到 9 日的报道，有美国调价、辅助驾驶在中国开放等。

易车这次搜「特斯拉」账号，返回 9 个，粉丝最多的也只有 341 个。易车适合补充着看：按车型搜作品，或者跟踪已知账号的作品。

## 用到的接口

- [懂车帝作品搜索](/zh/apis/dongchedi/posts/search/)：按车型、品牌或话题搜文章和视频，可以只搜视频；[懂车帝作品详情](/zh/apis/dongchedi/posts/get/)取单条的简介、阅读和分享数；[懂车帝账号作品列表](/zh/apis/dongchedi/users/posts/list/)取一个账号最近的作品，一页最多 100 条。
- [汽车之家文章搜索](/zh/apis/autohome/articles/search/)：按关键词搜文章，每页 10 篇，带浏览、点赞和评论数。
- [百家号作品搜索](/zh/apis/baijiahao/posts/search/)：按关键词搜新闻和作品，每页 10 条，可以按最新排序。
- 易车：[易车作品搜索](/zh/apis/yiche/posts/search/)按关键词搜文章或视频，每页 5 条，每条带正文；还有[易车账号搜索](/zh/apis/yiche/users/search/)、文章和视频详情、账号作品列表。

每个平台的全部接口见[懂车帝](/zh/apis/dongchedi/)、[汽车之家](/zh/apis/autohome/)、[易车](/zh/apis/yiche/)和[百家号](/zh/apis/baijiahao/)。都不需要平台账号或 Cookie。

## 代码：三个平台拼成一张表

```python
import os, csv, requests

MODELS = ["特斯拉Model Y", "小米YU7", "比亚迪海狮06"]
SEARCHES = {
    "懂车帝": "/v1/dongchedi/posts/search",
    "汽车之家": "/v1/autohome/articles/search",
    "百家号": "/v1/baijiahao/posts/search",
}

rows = []
for model in MODELS:
    for platform, path in SEARCHES.items():
        r = requests.get(
            "https://api.okdata.online" + path,
            headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
            params={"query": model},
            timeout=60,
        )
        for x in r.json()["data"]["items"]:
            m = x.get("metrics") or {}
            rows.append({
                "车型": model, "平台": platform, "标题": x.get("title"),
                "发布时间": x.get("published_at"), "作者": (x.get("author") or {}).get("name"),
                "播放/浏览": m.get("views"), "点赞": m.get("likes"), "评论": m.get("comments"),
                "链接": x.get("url"),
            })

with open("car_buzz.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
```

每周跑一次，按链接去重，新出现的、评论突然变多的，就是这周要看的。

## 费用

| 跑法 | 调用次数 | 费用 |
|---|---|---|
| 1 款车，三个平台各搜一页 | 3 | $0.084 |
| 10 款车，每周一次 | 30 | $0.84 |
| 再给每周评论最多的 10 条懂车帝视频取详情 | 10 | $0.28 |

## 其他办法

只关心一两款车，打开懂车帝和汽车之家 App 搜一下就够了。要跟踪自家和竞品的多款车型、按周对比、把投诉报道及时捞出来，再用接口批量跑。按用户问的问题查 AI 怎么推荐车型，可以看[品牌在豆包、DeepSeek 回答里有没有被提到](/zh/answers/brand-in-ai-answers/)。

## 用到的接口

- [懂车帝作品搜索](https://okdata.online/zh/apis/dongchedi/posts/search/) `dongchedi.posts.search`：$0.028/次 · 每页约 10 条帖子
- [汽车之家文章搜索](https://okdata.online/zh/apis/autohome/articles/search/) `autohome.articles.search`：$0.028/次 · 每页约 10 篇文章
- [百家号作品搜索](https://okdata.online/zh/apis/baijiahao/posts/search/) `baijiahao.posts.search`：$0.028/次 · 每页约 10 条帖子
- [懂车帝作品详情](https://okdata.online/zh/apis/dongchedi/posts/get/) `dongchedi.posts.get`：$0.028/次
- [懂车帝账号作品列表](https://okdata.online/zh/apis/dongchedi/users/posts/list/) `dongchedi.users.posts.list`：$0.028/次 · 每页约 100 条帖子
- [易车作品搜索](https://okdata.online/zh/apis/yiche/posts/search/) `yiche.posts.search`：$0.15/次 · 每页约 5 条帖子
- [易车账号搜索](https://okdata.online/zh/apis/yiche/users/search/) `yiche.users.search`：$0.028/次 · 每页约 20 个账号

## 更多懂车帝内容

- [懂车帝 API](https://okdata.online/zh/apis/dongchedi/)
- [账号作品列表接口](https://okdata.online/zh/roles/accounts-posts-list/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)
- [内容搜索接口](https://okdata.online/zh/roles/posts-search/)
- [账号搜索接口](https://okdata.online/zh/roles/accounts-search/)

## 资料来源

这个问题出现过的地方（读取于 2026-12-11）：

- https://juejin.cn/post/7534535266225160238

更新于 2026-12-11
