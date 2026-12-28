网页版：https://okdata.online/zh/answers/competitor-monitoring-douyin-xiaohongshu-bilibili/

# 做竞品监控，有没有能同时拿抖音、小红书、B站数据的 API 服务？

> 有。12 月 27 日拿理想、蔚来、小鹏三家官方号实跑：抖音、小红书、B站各搜号、拉一页作品。三个列表都有的数字只有评论数，小红书一页只够看 5～9 天，同一条视频在抖音的点赞是小红书的几十到两百多倍。附代码。

**简短回答：**okdata 一个 key 就能同时拿抖音、小红书、B站：先按品牌名搜到官方号（抖音每次 $0.0025，B站 $0.0025，小红书 $0.035），之后每天拉一页作品列表，三个平台回的是同一种帖子对象，发布时间、点赞、评论的字段名都一样。12 月 27 日拿理想、蔚来、小鹏三家实跑，九个号每天各拉一页是 $0.12。有三点要留意：三个列表都有的数字只有评论数，B站列表没有点赞，抖音、小红书没有播放；小红书一页 22 条只够这三家 5～9 天；抖音、小红书第一页开头是置顶作品，最新一条要按发布时间找。

有个开源运营机器人项目的 [issue](https://github.com/SmartStudio/baize-bot/issues/55) 里，需求原话是「盯着这三个同类小红书号，每周告诉我他们哪篇爆了」，还要求不登录就能读。另一个做对标雷达的项目自己查了一遍，[11 个对标号里有 5 个处于「需登录/异常」](https://github.com/yang0/handraw-client/issues/864)。靠登录态去抓，掉了登录就断。竞品通常也不只在一个平台，下面拿三家新能源车企的官方号，把抖音、小红书、B站放进同一个脚本跑了一遍。

## 怎么拿：先搜号，再每天拉一页

1. 用品牌名在三个平台各搜一次账号：[抖音账号搜索](/zh/apis/douyin/users/search/)、[小红书账号搜索](/zh/apis/xiaohongshu/users/search/)、[B站用户搜索](/zh/apis/bilibili/users/search/)。挑出官方号，把账号 ID 存下来，以后不用再搜。
2. 每天拉一次每个号作品列表的第一页：[抖音账号作品列表](/zh/apis/douyin/users/videos/list/)、[小红书博主笔记列表](/zh/apis/xiaohongshu/users/notes/list/)、[B站 UP 主投稿列表](/zh/apis/bilibili/users/videos/list/)。和昨天存下的作品 ID 比，没见过的就是新发的；同一页还会刷新最近二三十条的互动数。
3. 三个平台回来的都是同一种帖子对象，`id`、`url`、`published_at`、`metrics.likes`、`metrics.comments` 这些字段名一样，可以直接拼成一张表。不用登录任何账号。

## 实跑：理想、蔚来、小鹏，三个平台各一页

12 月 27 日 17:21 到 17:26（北京时间），三家在三个平台各搜一次号、拉一页作品，9 次搜号加 9 次列表一共 $0.24。挑出来的九个都是官方号，小红书的三个都带官方认证，B站上蔚来的号叫「蔚来_NIO」。表里每格依次是理想 / 蔚来 / 小鹏：

| | 抖音 | 小红书 | B站 |
|---|---|---|---|
| 粉丝 | 125 万 / 188 万 / 314 万 | 27.3 万 / 19.5 万 / 27.1 万 | 8.6 万 / 11.8 万 / 20.2 万 |
| 第一页条数 | 23 / 20 / 23 | 22 / 22 / 22 | 30 / 30 / 30 |
| 开头的置顶 | 每家 3 条 | 每家 2 条 | 没有 |
| 一页往回能看几天 | 23 / 16 / 18 | 9 / 7 / 5 | 31 / 46 / 32 |
| 近 7 天发了几条 | 8 / 6 / 9 | 18 / 15 / 至少 20 | 8 / 3 / 7 |
| 近 7 天作品的中位数 | 点赞 6,891 / 200 / 501 | 点赞 63 / 26 / 24 | 播放 5,191 / 1,606 / 1,620 |
| 评论中位数 | 560 / 40 / 66 | 24 / 9 / 27 | 5 / 18 / 7 |

- 粉丝多，互动不一定高。小鹏在抖音的粉丝是理想的两倍半，近 7 天点赞中位数却不到理想的十分之一（501 对 6,891）。盯竞品，每条作品的表现比粉丝数有用。
- 小红书发得最勤，三家近 7 天都在 15 条以上，一天两到四条，一页 22 条只够看 5 到 9 天。每天跑一次，第一页够用来发现新发的；要回看一个月，小红书每个号得翻 4 到 6 页，抖音 2 页，B站一页就够。
- 第一条不一定是最新的。抖音每家开头 3 条是置顶（理想那 3 条是 5 到 7 个多月前发的），小红书每家开头 2 条，B站这三家没有置顶。下面的代码按发布时间判断：开头那几条比后面某一条还早，就算置顶。抖音加 `view=full` 时，`ext.is_pinned` 也会直接标出来。

## 三个平台给的数字不一样

| 列表里有没有 | 点赞 | 评论 | 收藏 | 分享 | 播放 |
|---|---|---|---|---|---|
| 抖音作品列表 | 有 | 有 | 有 | 有 | 没有，平台不公开 |
| 小红书笔记列表 | 有 | 有 | 有 | 有 | 没有，平台不公开 |
| B站投稿列表 | 要查详情 | 有 | 要查详情 | 要查详情 | 有 |

缺的字段都写在回包的 `meta.unavailable` 里。抖音、小红书的播放标的是 `platform`，平台本身不公开；B站列表的点赞、收藏、分享标的是 `capability`，这个接口没取。B站要点赞，用 [B站视频详情](/zh/apis/bilibili/videos/get/) 一条一条补，每条 $0.0025，加 `view=full` 还能拿到投币和弹幕数（在 `ext` 里）。

所以三个平台能直接放一起比的只有评论数。别的数要比，先想清楚比什么：抖音、小红书比点赞，B站比播放，或者给 B站的作品再查一次详情。

## 同一条视频，三个平台反应差很多

三家都是同一条内容几个平台一起发。理想近 7 天在抖音发的 8 条视频，在小红书和 B站都能找到对应的那条，发布时间前后差不到一个半小时，小红书的标题多半改写过。挑四条：

| 理想汽车的视频 | 抖音 点赞 / 评论 | 小红书 点赞 / 评论 | B站 播放 / 评论 |
|---|---|---|---|
| 12 月 23 日，和拓竹科技合作的「创造，是另一种抵达」 | 25,854 / 2,342 | 310 / 82 | 39,249 / 41 |
| 12 月 24 日，哈尔滨冰雪集结 | 11,559 / 1,204 | 77 / 21 | 9,164 / 13 |
| 12 月 25 日，理想 i6 和欧洲乒乓 | 11,809 / 953 | 56 / 5 | 1,218 / 7 |
| 12 月 26 日，主动安全的两次刹停 | 1,896 / 534 | 25 / 7 | 941 / 1 |

同一条视频，抖音的点赞是小红书的七八十倍到两百多倍。B站的播放和抖音的点赞不是一回事：拓竹那条在 B站有 39,253 次播放，查详情只有 199 个赞、26 个投币。

小鹏有一条正好反过来。12 月 23 日发的「XOS 6.4.0 图灵芯片车型开启推送」，抖音 158 个赞、66 条评论；B站同一条 24,669 次播放、93 条评论，是三家近 7 天在 B站评论最多的一条。哪类内容在哪个平台起量，各家不一样，所以竞品要按平台分开看。

## 代码：三家、三个平台，一次跑完

```python
import csv
import os
import statistics
from datetime import datetime

import requests

API = "https://api.okdata.online"
HEADERS = {"Authorization": "Bearer " + os.environ["OKDATA_API_KEY"]}
BRANDS = ["理想汽车", "蔚来", "小鹏汽车"]  # 换成你的竞品，按平台搜索框里的叫法写
PLATFORMS = {  # 平台: (搜号, 作品列表, 主要看哪个数)
    "抖音": ("/v1/douyin/search/users", "/v1/douyin/list/user_videos", "likes"),
    "小红书": ("/v1/xiaohongshu/search/users", "/v1/xiaohongshu/list/user_notes", "likes"),
    "B站": ("/v1/bilibili/search/users", "/v1/bilibili/list/user_videos", "views"),
}
LABEL = {"likes": "点赞", "views": "播放"}


def get(path, **params):
    resp = requests.get(API + path, headers=HEADERS, params=params, timeout=90)
    resp.raise_for_status()
    return resp.json()


def when(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def official(path, brand):
    # 名字里带品牌名、粉丝最多的那个；第一次跑完人工看一眼是不是官方号
    found = [a for a in get(path, query=brand)["data"]["items"] if brand in a["name"]]
    return max(found, key=lambda a: a.get("followers") or 0)


def median(posts, key):
    values = [(p.get("metrics") or {}).get(key) or 0 for p in posts]
    return statistics.median(values) if values else 0


rows = []
for platform, (search_path, posts_path, key) in PLATFORMS.items():
    for brand in BRANDS:
        acct = official(search_path, brand)
        body = get(posts_path, id=acct["id"])
        now, items = when(body["meta"]["fetched_at"]), body["data"]["items"]
        ages = [(now - when(p["published_at"])).total_seconds() / 86400 for p in items]
        pinned = 0  # 第一页开头的置顶作品：发布时间比后面某一条还早
        while pinned < len(ages) - 1 and ages[pinned] > min(ages[pinned + 1:]):
            pinned += 1
        reach = max(ages[pinned:])
        week = [p for p, age in zip(items, ages) if age <= 7]
        count = f"近 7 天 {len(week)} 条" if reach >= 7 else f"近 7 天至少 {len(week)} 条"
        print(f"{platform} {acct['name']}（粉丝 {acct.get('followers')}）：一页 {len(items)} 条，置顶 {pinned}，"
              f"往回 {reach:.0f} 天；{count}，{LABEL[key]}中位数 {median(week, key):.0f}，"
              f"评论中位数 {median(week, 'comments'):.0f}")
        for p in items:
            m = p.get("metrics") or {}
            rows.append([platform, brand, p["id"], p["published_at"], p.get("url"), m.get("likes"),
                         m.get("comments"), m.get("favorites"), m.get("shares"), m.get("views")])

with open("competitors.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(["平台", "品牌", "作品ID", "发布时间", "链接", "点赞", "评论", "收藏", "分享", "播放"])
    writer.writerows(rows)
```

12 月 27 日那次的回包，跑出来是这样：

```text
抖音 理想汽车（粉丝 1245576）：一页 23 条，置顶 3，往回 23 天；近 7 天 8 条，点赞中位数 6891，评论中位数 560
抖音 蔚来（粉丝 1878646）：一页 20 条，置顶 3，往回 16 天；近 7 天 6 条，点赞中位数 200，评论中位数 40
抖音 小鹏汽车（粉丝 3141883）：一页 23 条，置顶 3，往回 18 天；近 7 天 9 条，点赞中位数 501，评论中位数 66
小红书 理想汽车（粉丝 273000）：一页 22 条，置顶 2，往回 9 天；近 7 天 18 条，点赞中位数 63，评论中位数 24
小红书 蔚来（粉丝 195000）：一页 22 条，置顶 2，往回 7 天；近 7 天 15 条，点赞中位数 26，评论中位数 9
小红书 小鹏汽车（粉丝 271000）：一页 22 条，置顶 2，往回 5 天；近 7 天至少 20 条，点赞中位数 24，评论中位数 27
B站 理想汽车（粉丝 85994）：一页 30 条，置顶 0，往回 31 天；近 7 天 8 条，播放中位数 5191，评论中位数 5
B站 蔚来_NIO（粉丝 118235）：一页 30 条，置顶 0，往回 46 天；近 7 天 3 条，播放中位数 1606，评论中位数 18
B站 小鹏汽车（粉丝 202378）：一页 30 条，置顶 0，往回 32 天；近 7 天 7 条，播放中位数 1620，评论中位数 7
```

同时会写出 `competitors.csv`，一行一条作品，这次 222 行，列是平台、品牌、作品 ID、发布时间、链接、点赞、评论、收藏、分享、播放。小红书粉丝是 App 上显示的约数，所以是 273000 这样的整数。

代码挑的是名字里带品牌名、粉丝最多的号，这次九个都挑对了，换别的品牌不一定，第一次跑完要人工看一眼。确认以后把账号 ID 存下来，以后每天只拉作品列表。

## 每天跑一次多少钱

账号 ID 存好以后，每个号每天拉一页：三家三个平台是 $0.12，一个月 $3.60。大头在小红书：笔记列表一页 $0.035，抖音一页 $0.0025，B站一页 $0.0025。第一次连搜号一起跑是 $0.24。

新注册的账户一般自带 $0.20 试用额度，可以先拿两家跑一遍，连搜号是 $0.16。[在控制台创建 key](/zh/console/)，放进环境变量 `OKDATA_API_KEY` 就能跑上面的代码。

## 常见问题

**要不要登录抖音、小红书、B站的账号？** 不用。读的是公开主页和作品，你自己的账号不参与，也就不存在掉登录。

**怎么知道竞品今天发了新内容？** 每天拉第一页，和昨天存下的作品 ID 比，没见过的就是新的。这次发得最勤的是小鹏的小红书，一天也就三四条，离一页 22 条还远，每天一页够用。

**粉丝数变化怎么记？** 搜号结果里就有粉丝数：抖音还带作品数和总获赞，B站只有粉丝，小红书是 App 上显示的约数（比如 27.3 万）。只盯抖音的做法，包括每天记粉丝，见[怎么每天跟踪竞品的抖音账号](/zh/answers/douyin-competitor-account-tracking/)。

**还想加公众号、视频号？** 回来的也是同一种帖子对象，写法差不多。视频号见[抖音、小红书、视频号的数据有没有一个 API 能统一拿到](/zh/answers/douyin-xiaohongshu-wechat-channels-one-api/)，公众号见[怎么监控竞品公众号每天发了什么](/zh/answers/monitor-competitor-wechat-official-accounts/)。

**想让 AI 每天写一份竞品日报？** 见[怎么用 AI 每天自动生成竞品在小红书、抖音的发布日报](/zh/answers/ai-competitor-daily-report/)。盯 50 个号的费用怎么算，见[每天盯 50 个竞品账号的更新，要花多少钱](/zh/answers/competitor-accounts-tracking-cost/)。

## 用到的接口

- [抖音账号搜索](https://okdata.online/zh/apis/douyin/users/search/) `douyin.users.search`：$0.0025/次 · 每页约 30 个账号
- [小红书账号搜索](https://okdata.online/zh/apis/xiaohongshu/users/search/) `xiaohongshu.users.search`：$0.035/次 · 每页约 20 个账号
- [B站用户搜索](https://okdata.online/zh/apis/bilibili/users/search/) `bilibili.users.search`：$0.0025/次 · 每页约 20 个账号
- [抖音账号作品列表](https://okdata.online/zh/apis/douyin/users/videos/list/) `douyin.users.videos.list`：$0.0025/次 · 每页约 20 条视频
- [小红书博主笔记列表](https://okdata.online/zh/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`：$0.035/次 · 每页约 20 篇笔记
- [B站用户投稿](https://okdata.online/zh/apis/bilibili/users/videos/list/) `bilibili.users.videos.list`：$0.0025/次 · 每页约 30 条视频
- [B站视频详情](https://okdata.online/zh/apis/bilibili/videos/get/) `bilibili.videos.get`：$0.0025/次

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [B站 API Python 教程：搜索、视频数据、评论和热门榜（2026）](https://okdata.online/zh/guides/bilibili-api-python/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [小红书用户 ID 和小红书号有什么区别，接口要哪个？](https://okdata.online/zh/answers/xiaohongshu-user-id-vs-red-id/)
- [扣子（Coze）或 Dify 工作流里，怎么不用 Cookie 拿到抖音、小红书数据？](https://okdata.online/zh/answers/coze-dify-douyin-xiaohongshu-data/)
- [想找某个领域的 B 站 UP 主做推广，怎么筛？](https://okdata.online/zh/answers/bilibili-find-up-creators-for-sponsorship/)
- [怎么从主页链接拿到抖音用户的 sec_uid？](https://okdata.online/zh/answers/douyin-sec-uid/)
- [WorkBuddy 里怎么接抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/workbuddy-douyin-xiaohongshu-wechat-data/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)

## 资料来源

- [GitHub：SmartStudio/baize-bot issue #55「竞品与对标账号盯盘」](https://github.com/SmartStudio/baize-bot/issues/55) (读取于 2026-12-27)
- [GitHub：yang0/handraw-client issue #864（对标号工作台）](https://github.com/yang0/handraw-client/issues/864) (读取于 2026-12-27)

这个问题出现过的地方（读取于 2026-12-27）：

- https://github.com/SmartStudio/baize-bot/issues/55
- https://github.com/yang0/handraw-client/issues/864

更新于 2026-12-27
