网页版：https://okdata.online/zh/answers/bilibili-data-outside-china-english/

# 海外团队怎么拿到 B 站数据，还要英文的？

> 给海外客户做 B 站调研和 UP 主筛选：搜视频、看投币弹幕和评论、查花火报价和粉丝画像，客户在哪个国家都能直接调用。字段名是英文，内容保留中文原文。

**简短回答：**让客户的系统直接调接口，不用 B 站账号：okdata 在任何国家都能返回 B 站公开视频、评论、账号数据、热门视频，以及花火 UP 主的报价和粉丝画像。JSON 字段名是英文，标题、评论和 UP 主昵称保留中文，交给模型翻成英文。按关键词搜一页 $0.0025，约 20 条视频；花火达人搜索一页 $0.028，约 20 位 UP 主，报价按人民币给。

做出海服务的团队常接到这样的单子：一家欧洲手柄厂商要把 Switch 2 配件卖进国内，想知道 B 站玩家最近在看什么、哪些 UP 主值得谈、商单大概要花多少，报告要英文。你自己天天刷 B 站，挑几个 UP 主不难。难的是客户想要每周能复跑的数据，最好让他们放在海外服务器上的调研智能体自己去取。

okdata 做的就是中间这一步。客户发请求，我们读取 B 站公开数据，返回 JSON，调用方在哪个国家都行，也不需要 B 站账号。字段名是英文，标题、评论和 UP 主昵称保留中文，翻译和总结交给模型。

## 客户自己搭，为什么常卡住

- **社区接口文档没了。** 用得最多的那份 B 站接口整理，2026 年 1 月停止维护，文档和代码都删了，仓库只剩归档。
- **服务器上调 B 站网页接口，很快会碰到风控。** 海外云主机上多搜几次就可能返回 -412，还要处理 wbi 签名，详见 [B站搜索接口老是返回 -412 怎么办](/zh/answers/bilibili-search-api-412-error/)。

## 能取到什么

| 需求 | 接口 | 价格 |
|---|---|---|
| 按关键词找视频，可按相关度、发布时间或播放量排 | [视频搜索](/zh/apis/bilibili/videos/search/) | 每页约 20 条，$0.0025 |
| 一条视频的播放、点赞、投币、收藏和弹幕数 | [视频详情](/zh/apis/bilibili/videos/get/) | $0.0025 |
| 评论区在说什么 | [视频评论](/zh/apis/bilibili/videos/comments/list/) | 每页约 20 条，$0.0025 |
| B 站今天在推什么 | [热门视频](/zh/apis/bilibili/videos/trending/) | 每页约 20 条，$0.0025 |
| UP 主或品牌号的粉丝数、投稿数、获赞 | [账号信息](/zh/apis/bilibili/users/get/) | $0.0025 |
| 按内容找能接商单的 UP 主 | [花火达人搜索](/zh/apis/bilibili/huahuo/creators/search/) | 每页约 20 位，$0.028 |
| 单个 UP 主的平均数据、报价和粉丝画像 | [花火达人详情](/zh/apis/bilibili/huahuo/creators/get/) | $0.016 |

花火是 B 站官方的商单平台。达人搜索的每条结果带粉丝数、互动率、内容分区，以及定制视频、植入视频、直发动态等报价（元）。达人详情再补上视频平均播放、点赞、评论、收藏和弹幕，粉丝的性别、年龄和手机品牌分布，并注明花火统计的日期。7 个分区的报价中位数见[B 站 UP 主商单报价多少钱](/zh/answers/bilibili-creator-rates-2026/)。视频详情要加 `view=full`，投币和弹幕数在 `ext.coins`、`ext.danmaku` 里。

## 实跑：Switch 2 在 B 站

2026 年 12 月 12 日（北京时间）上午，我们在 B 站搜「Switch 2」，只看 11 月 12 日以后发布的，按播放量排序；又读了一条视频、两个账号、花火里「Switch」的第一页达人，以及其中一位的详情。六次调用共 $0.054。

- **头部被一个媒体号占着。** 第一页 20 条视频，播放量在 14.3 万到 74.9 万之间，其中 7 条出自同一个账号：一家国际游戏媒体的中文频道，粉丝 213 万。
- **小号也能冲上来。** 一条 11 月 21 日发的视频，账号只有 7,930 个粉丝、30 个投稿，播放却有 16.7 万，约是粉丝数的 21 倍；点赞 5,589，投币 2,936，收藏 1,963，弹幕 421。
- **花火的结果要再筛一遍。** 「Switch」第一页 20 位 UP 主，粉丝从 5,298 到 28.2 万。分区上 11 位是科技数码，6 位是生活日常，家居房产和购车攻略各 1 位，游戏区只有 1 位。
- **报价和粉丝数不成比例。** 18 位标了植入视频价，从 100 元到 16,000 元；15 位标了定制视频价，从 250 元到 30,000 元。一位 12.8 万粉的数码 UP 主，定制视频报 30,000 元，比 28.2 万粉的那位游戏 UP 主（26,000 元）还高。
- **详情把账算清楚。** 这位游戏 UP 主的花火数据统计于 12 月 10 日，视频平均播放 169,941。按 10,000 元的植入报价算，每千次播放约 59 元。粉丝里男性占 92.7%，18 到 24 岁占 45.9%，25 到 30 岁占 29.6%，用苹果手机的约 31%。

## 英文报告怎么出

所有接口返回同一套 JSON 结构，字段如 `title`、`author.name`、`metrics.views`、`metrics.likes`、`published_at`、`followers`、`engagement_rate`、`rates`。字段名和单位固定，都是英文，客户的工程师不懂中文也能写解析代码。字段里的值是 B 站上的原样：标题、评论、昵称和花火分区都是中文，报价是人民币，`currency` 为 `CNY`。

B 站自己的叫法，英文报告里最好统一译法。把下面这张表写进提示词，模型每次就会译成同一个词：

| B 站说法 | 英文报告里写 |
|---|---|
| UP 主 | creator |
| 投币 | coins |
| 弹幕 | danmaku (on-screen comments) |
| 一键三连 | like, coin and save |
| 花火 | Huahuo, Bilibili's sponsorship marketplace |
| 定制视频 / 植入视频 | custom video / integrated video |
| 直发动态 | sponsored feed post |

提示词可以这样写：译成英文，每条引用旁边保留中文原句，游戏名和品牌名不翻，术语按上表译。先用 `fields` 只要需要的字段，筛完再翻，能省不少 token。

关键词也得用中文想。客户给的是「Switch 2」，B 站标题里还会写 NS2、Switch2、任天堂。哪些叫法是玩家真正在用的，你比模型清楚，这份词表值得亲自定。

## 一个月的上新追踪，花多少

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 6 个关键词，按播放量排序，各翻 2 页，每周一次 | 48 | $0.12 |
| 播放最高的 20 条视频，每周看一次投币和弹幕 | 80 | $0.20 |
| 播放最高的 10 条视频，每周各读 2 页评论 | 80 | $0.20 |
| 花火达人搜索，5 个细分方向各 2 页，做一次 | 10 | $0.28 |
| 入围的 15 位 UP 主，各看一次花火详情 | 15 | $0.24 |
| 整月合计 | 233 | $1.04 |

价格以美元计。

## 代码

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def get(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]

# 1. 近一个月播放最高的 Switch 2 视频
videos = get("/v1/bilibili/search/videos", query="Switch 2",
             sort="most_viewed", since="2026-11-12")["items"]

# 2. 前五条的投币和弹幕数（在 ext 里，要加 view=full）
for v in videos[:5]:
    d = get("/v1/bilibili/get/video", id=v["id"], view="full")["item"]
    print(v["id"], d["metrics"]["views"], d["ext"]["coins"], d["ext"]["danmaku"], v["title"])

# 3. 花火里做这个题材的 UP 主，报价单位是元
creators = get("/v1/bilibili/huahuo/creators/search", query="Switch",
               fields="name,followers,categories,engagement_rate,rates")["items"]
for c in creators:
    rates = {r["name"]: r["price"] for r in c.get("rates") or []}
    print(c["name"], c["followers"], c["categories"], rates)
```

## 接到客户的 AI 工具里

客户用 Claude、Cursor 或别的 MCP 客户端的话，加一个服务地址 https://api.okdata.online/mcp，带上 key 就能用，然后直接用英文提问，比如：Which Bilibili creators who cover the Switch 2 charge under 5,000 yuan for an integrated video? 各客户端的配置见 [MCP 页](/zh/mcp/)。

## 容易卡住的地方

- 没入驻花火的 UP 主在花火里搜不到。先用[用户搜索](/zh/apis/bilibili/users/search/)找到账号，再用账号信息看粉丝、投稿和获赞。
- 花火达人 ID 和 B 站的 mid 是同一个数，花火结果可以直接和账号、视频数据对上。
- 只返回公开数据。完播率、流量来源这些只在 UP 主自己的创作中心里。
- 数据在调用时实时读取，`meta.fetched_at` 记着读取时间，写进报告里客户会更放心。

## 其他路子

一次性的问题，自己刷 B 站、截图、翻译就够了。真要下商单，还是走花火平台；接口的用处是在开口之前把名单和预算算清楚。抖音的同类做法见[海外公司怎么拿到抖音数据](/zh/answers/douyin-data-outside-china-english/)，按内容挑 UP 主的更多做法见[想找某个领域的 B 站 UP 主做推广，怎么筛](/zh/answers/bilibili-find-up-creators-for-sponsorship/)。新注册的账户一般自带 $0.20 试用额度，可以先跑一遍。

## 用到的接口

- [B站视频搜索](https://okdata.online/zh/apis/bilibili/videos/search/) `bilibili.videos.search`：$0.0025/次 · 每页约 20 条视频
- [B站视频详情](https://okdata.online/zh/apis/bilibili/videos/get/) `bilibili.videos.get`：$0.0025/次
- [B站视频评论](https://okdata.online/zh/apis/bilibili/videos/comments/list/) `bilibili.videos.comments.list`：$0.0025/次 · 每页约 20 条评论
- [B站用户资料](https://okdata.online/zh/apis/bilibili/users/get/) `bilibili.users.get`：$0.0025/次
- [B站综合热门](https://okdata.online/zh/apis/bilibili/videos/trending/) `bilibili.videos.trending`：$0.0025/次 · 每页约 20 条视频
- [B 站花火 UP 主搜索](https://okdata.online/zh/apis/bilibili/huahuo/creators/search/) `bilibili.huahuo.creators.search`：$0.028/次 · 每页约 20 位达人
- [B 站花火 UP 主商业资料](https://okdata.online/zh/apis/bilibili/huahuo/creators/get/) `bilibili.huahuo.creators.get`：$0.016/次

## 更多B站内容

- [B站 API](https://okdata.online/zh/apis/bilibili/)
- [B站 API Python 教程：搜索、视频数据、评论和热门榜（2026）](https://okdata.online/zh/guides/bilibili-api-python/)
- [想找某个领域的 B 站 UP 主做推广，怎么筛？](https://okdata.online/zh/answers/bilibili-find-up-creators-for-sponsorship/)
- [怎么抓取 B 站视频下面的评论？](https://okdata.online/zh/answers/bilibili-video-comments-api/)
- [B 站的 mid（UID）是什么，从哪里拿到？](https://okdata.online/zh/answers/bilibili-mid-uid/)
- [B 站 UP 主商单报价多少钱？花火 7 个分区的植入、定制刊例价（2026 年 12 月）](https://okdata.online/zh/answers/bilibili-creator-rates-2026/)
- [B站热门榜有接口吗？](https://okdata.online/zh/answers/bilibili-popular-board-api/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [评论接口](https://okdata.online/zh/roles/posts-comments-list/)
- [账号信息接口](https://okdata.online/zh/roles/accounts-get/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)
- [内容搜索接口](https://okdata.online/zh/roles/posts-search/)
- [热门内容接口](https://okdata.online/zh/roles/posts-trending/)
- [B站热搜榜：今日榜单](https://okdata.online/zh/tools/hot-search/bilibili/)

## 资料来源

这个问题出现过的地方（读取于 2026-12-12）：

- https://github.com/huggingface/smolagents/issues/2670
- https://github.com/SocialSisterYi/bilibili-API-collect

更新于 2026-12-12
