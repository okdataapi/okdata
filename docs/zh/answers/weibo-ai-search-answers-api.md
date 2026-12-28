网页版：https://okdata.online/zh/answers/weibo-ai-search-answers-api/

# 微博智搜的回答和它引用的微博，能用接口拿到吗？

> 用接口问微博智搜，拿到它写的回答和引用的每条微博链接；微博 ID 里带着发布时间，一行代码就能看出回答用的是今天的帖子，还是几个月前的旧帖。

**简短回答：**能。用okdata调微博智搜接口，传一个问题或关键词，就能拿到智搜写的回答和它引用的微博（带链接），一次 $0.0025，不用登录微博。每条微博的 ID 里带着发布时间：右移 22 位再加 515483463 就是 Unix 秒数，不用再调接口，就能算出每条引用是哪天发的。

做品牌和舆情的人，现在多了一个要盯的地方：微博智搜。用户在微博上问一句，智搜根据近期的微博写一段回答，下面列出它引用的微博。大家看到的「结论」，取决于哪些帖子被它引用、回答里的说法出自哪条。在 App 里只能一个问题一个问题地看，用接口可以批量问，把回答和引用都存下来。

## 一次调用能拿到什么

| 字段 | 内容 |
|---|---|
| `ai_overview` | 智搜写的回答正文，带小标题和分点 |
| `organic` | 引用的微博，按顺序排列，每条带链接（`m.weibo.cn/detail/<微博 ID>`）；排在前面的 8 到 33 条还带账号名（实测平均 20 条） |
| `query` | 问的问题 |

调 [微博智搜回答](/zh/apis/weibo/ai_answers/get/) 接口，`query` 填用户会在微博搜索框里输入的问题或关键词，一次 $0.0025。想看某条引用的全文、作者、点赞、评论、转发和发布时间，用 [微博详情](/zh/apis/weibo/posts/get/) 接口按 ID 查（$0.0025），或者把链接贴进免费的 [微博详情工具](/zh/tools/weibo-post/)。

智搜写回答要一点时间，偶尔拿到的回答比较短，过一会儿再问一次就行。

## 引用的微博有多新：一次实测

2026 年 12 月 11 日上午，我们从 [微博热搜](/zh/apis/weibo/trends/list/) 前 50 里挑了 24 个生活、娱乐、科技、体育话题（时政类没问），10:49 到 10:52 挨个问了智搜。每个回答引用 36 到 103 条微博，平均 67 条。按微博 ID 算出每条引用的发布时间，又逐条读了其中 101 条，核对日期和原文。

| 热搜话题 | 引用 | 24 小时内发的 | 最早一条 |
|---|---|---|---|
| 现在车都降价成啥样了 | 98 | 16 | 2026-01-02 |
| 闲鱼150元开山姆会员 | 62 | 21 | 2026-03-27 |
| 生肉不能直接冲洗那怎么洗 | 49 | 18 | 2025-12-12 |
| 爱吃苹果糖的人天塌了 | 80 | 77 | 2026-12-08 |
| 女子花11万打造庭院却撞款墓地 | 37 | 37 | 2026-12-10 |

几个发现：

- **问「现在」，答的可能是 8 月的事。** 车价那个回答写「宝马5系裸车跌至28万左右」。引用里写到 5 系 28 万的有 8 条，全是 8 月 17、18 日发的，12 月的 43 条引用里一条都没有。另一句「新能源渗透率突破65%」出自 10 月 15 日的一条微博，原文说的是 7 月的数据。
- **老话题换个说法又上了热搜。** 24 个话题里有 6 个，24 小时内的引用不到一半。山姆那个回答引用的最早一条是 3 月 27 日：有人花 2.1 元网购山姆「一日体验卡」，结果手机 ID 被盗用，损失 2302 元。
- **真正新出的事，引用全是当天的。** 「女子花11万打造庭院却撞款墓地」37 条引用全在 24 小时内。

所以拿智搜看热点，先看引用里 24 小时内的占比：占比高，多半是新出的事；占比低，是老话题回锅，回答里的价格、比例这类数字，要找到出处、看清日期再用。

## 用微博 ID 算发布时间

数字形式的微博 ID（`m.weibo.cn/detail/` 后面那串数字）里带着发布时间：右移 22 位，加 515483463，就是 Unix 秒数。我们核对的 101 条微博，算出来的时间和接口返回的发布时间相差都不超过 1 秒。

```python
from datetime import datetime, timedelta, timezone

BEIJING = timezone(timedelta(hours=8))

def weibo_post_time(post_id: str) -> datetime:
    return datetime.fromtimestamp((int(post_id) >> 22) + 515483463, BEIJING)

print(weibo_post_time("5250434958623152"))  # 2026-01-02 00:25:05+08:00
```

`weibo.com/<uid>/<字母串>` 这种链接里是 bid，要先换成数字 ID，换法见 [微博的 uid、mid、bid 是什么](/zh/answers/weibo-uid-mid-bid/)。

## 批量查回答的新鲜度

```python
import os
from datetime import datetime, timedelta, timezone

import requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
BEIJING = timezone(timedelta(hours=8))

def post_time(post_id):
    return datetime.fromtimestamp((int(post_id) >> 22) + 515483463, BEIJING)

def zhisou(question):
    r = requests.get(API + "/v1/weibo/ai_answers/get", headers=H, params={"query": question}, timeout=120)
    item = r.json()["data"]["item"]
    times = [post_time(o["url"].rsplit("/", 1)[-1]) for o in item["organic"] if "/detail/" in o["url"]]
    fresh = sum(1 for t in times if datetime.now(BEIJING) - t <= timedelta(days=1))
    oldest = f"{min(times):%Y-%m-%d}" if times else "-"
    print(f"{question}：引用 {len(times)} 条，24 小时内 {fresh} 条，最早 {oldest}")
    return item["ai_overview"], times

answer, times = zhisou("现在车都降价成啥样了")
```

每天拿热搜榜跑一遍，或者把自家品牌和品类的常见问题列成清单定时问，把回答存下来。攒上一周，就能看出智搜总在引用哪些帖子。

## 费用

像上面那样问 24 个热搜、再读 101 条引用，一共 $0.3125。每天问 10 个品牌相关的问题，一个月 $0.75。在 Claude、Cursor 这类 MCP 客户端里接上 [okdata MCP](/zh/mcp/)，也可以直接问：「这周微博智搜怎么说我们品牌？它引用的帖子都是什么时候发的？」

新注册的账户一般自带 $0.20 试用额度。

## 用到的接口

- [微博智搜回答](https://okdata.online/zh/apis/weibo/ai_answers/get/) `weibo.ai_answers.get`：$0.0025/次
- [微博详情](https://okdata.online/zh/apis/weibo/posts/get/) `weibo.posts.get`：$0.0025/次
- [微博热搜](https://okdata.online/zh/apis/weibo/trends/list/) `weibo.trends.list`：$0.0025/次 · 每页约 50 条榜单

## 更多微博内容

- [微博 API](https://okdata.online/zh/apis/weibo/)
- [微博 API Python 教程：关键词搜索、用户资料和热搜（2026）](https://okdata.online/zh/guides/weibo-api-python/)
- [怎么做一个每天早上把微博、抖音、B站、小红书热榜用 AI 总结后推到群里的机器人？](https://okdata.online/zh/answers/ai-hot-search-digest-bot/)
- [有没有一个接口能拿到微博、B站、抖音、小红书的热榜？](https://okdata.online/zh/answers/china-hot-lists-one-api/)
- [怎么让 DeepSeek 读到今天的微博热搜和抖音热搜？](https://okdata.online/zh/answers/deepseek-weibo-douyin-hot-search/)
- [热搜榜上的热度值，是搜索次数吗？](https://okdata.online/zh/answers/hot-search-heat-value-meaning/)
- [怎么把微博热搜和 B 站热搜做成英文日报，给海外同事看？](https://okdata.online/zh/answers/track-weibo-bilibili-trends-in-english/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [热榜接口](https://okdata.online/zh/roles/trends-list/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)
- [微博热搜：今日榜单](https://okdata.online/zh/tools/hot-search/weibo/)

## 资料来源

这个问题出现过的地方（读取于 2026-12-11）：

- https://www.woshipm.com/it/6287525.html
- https://www.woshipm.com/share/6330633.html
- https://technode.com/2025/02/21/weibo-starts-internal-testing-of-deepseek-r1-model-for-its-intelligent-search-feature/

更新于 2026-12-11
