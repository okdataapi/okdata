网页版：https://okdata.online/zh/answers/douyin-creator-all-videos/

# 抖音博主的全部作品数据怎么导出？

> 不用登录抖音：先用主页链接查一次账号，再把作品列表从新到旧翻完，带发布时间、文案、点赞、评论、分享和收藏，写成 CSV。12 月 28 日实跑，一个 323 条作品的品牌号翻 17 页拿到 324 条，没有重复，用时不到 2 分钟。附代码和费用。

**简短回答：**用 okdata 社媒数据 API 获取，不用自己写爬虫抓主页，也不用登录抖音账号：先用主页链接查一次账号，拿到 sec_uid 和作品数；再顺着游标翻抖音账号作品列表，每页约 20 条，$0.0025 一次，从新到旧，带发布时间、文案、点赞、评论、分享和收藏。400 条作品的账号翻完共 $0.0525；只看点赞最高的 20 条，加 sort=most_liked 取一页就够。

你想把竞品的整个抖音作品库放进一张表：每条什么时候发的、文案写了什么、数据怎么样，看他们在哪个方向反复加码，又是从什么时候开始不发了。读主页的工具常常只拿到第一屏，翻一页就停，或者漏掉最新发的几条。两个接口就够：先查一次账号，再把作品列表翻完。

## 两个接口

1. **[抖音账号信息](/zh/apis/douyin/users/get/)**，`url=` 填主页链接（`douyin.com/user/...` 或 v.douyin.com 分享短链）。返回 `id`，也就是账号的 sec_uid，另外有粉丝数、获赞总数和作品数 `posts`。
2. **[抖音账号作品列表](/zh/apis/douyin/users/videos/list/)**，传入这个 `id`。每页约 20 条，带视频 ID、链接、文案、发布时间、点赞、评论、分享、收藏和话题标签。默认从新到旧，`sort=most_liked` 按点赞从高到低。把 `page.next_cursor` 传回去，直到 `page.has_more` 为 false。

## 实跑：一个咖啡品牌的官方号，翻完 323 条

12 月 28 日 17:22（北京时间），拿一个咖啡品牌的官方号试了一遍。账号信息里写着 323 条作品。按最新排，前 16 页每页 20 条，第 17 页 4 条，一共 324 条，没有一条重复，用了 105 秒。

- 列表严格从新到旧，最新一条是 12 月 23 日发的，最早一条在 2021 年 10 月。这个号没有置顶视频。
- 324 条里 321 条视频、3 条图文，316 条带话题标签。
- 按月一数，节奏就出来了：2026 年 2 月到 7 月每月 19 到 25 条，8 月一条没发，9 月以后每月 2 到 5 条。2025 年全年只有 41 条。
- 181 条发在北京时间整点，其中早上 8:00 整 88 条、10:00 整 40 条，多半是定时发布。
- 点赞中位数四百出头，评论中位数 4。点赞最多的一条 11,807，是 2021 年发的。
- 再用 `sort=most_liked` 取一页：这 20 条和把 324 条按点赞排出来的前 20 条完全一样，其中 14 条是 2026 年发的。只想看爆款，不用翻完。
- 列表里没有播放量。拿最新那条单独查了一次[播放量](/zh/apis/douyin/videos/metrics/)：发出 5 天，播放 2,303，点赞 9。

这次查账号 1 次、作品列表 18 页（含按点赞排的 1 页）、播放量 1 次，共 $0.05。

## 每个账号的费用

| 想要什么 | 调用次数 | 费用 |
|---|---|---|
| 100 条作品的号，全部翻完 | 1 + 5 | $0.015 |
| 323 条（上面实跑的号） | 1 + 17 | $0.045 |
| 400 条 | 1 + 20 | $0.0525 |
| 只看点赞最高的 20 条 | 1 + 1 | $0.005 |
| 20 个竞品，每周取第一页，一年 | 1,040 | $2.60 |

## 脚本：翻完一个号，写成 CSV

```python
import csv, os, time, requests
from datetime import datetime, timedelta, timezone

API, HEAD = "https://api.okdata.online", {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
BJ = timezone(timedelta(hours=8))

def get(path, **params):
    for attempt in range(3):
        body = requests.get(API + path, headers=HEAD, params=params, timeout=60).json()
        if body.get("code") == "ok" or body.get("retry") not in ("yes", "once"):
            break
        time.sleep(5 * (attempt + 1))
    if body.get("code") != "ok":
        raise RuntimeError(body.get("message_zh") or body.get("code"))
    return body

def bj(ts):  # published_at 是 UTC，换成北京时间
    return datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(BJ).strftime("%Y-%m-%d %H:%M")

prof = get("/v1/douyin/get/user", url="https://www.douyin.com/user/MS4wLjABAAAA...")["data"]["item"]
videos, params = [], {"id": prof["id"], "view": "full"}
while True:
    body = get("/v1/douyin/list/user_videos", **params)
    videos += body["data"]["items"]
    if not body["page"]["has_more"]:
        break
    params["cursor"] = body["page"]["next_cursor"]

with open("douyin_videos.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["发布时间", "类型", "文案", "点赞", "评论", "分享", "收藏", "置顶", "链接"])
    for v in videos:
        m = v["metrics"]
        w.writerow([bj(v["published_at"]), v["type"], v["text"], m["likes"], m["comments"],
                    m["shares"], m["favorites"], v["ext"].get("is_pinned", False), v["url"]])
print(prof["name"], len(videos), "条，主页写", prof["posts"])
```

新注册的账户登录后一般会自动获得 $0.20 试用额度，够把上面那样 300 多条作品的号翻完好几遍。[在控制台创建 key](/zh/console/)，放进环境变量 `OKDATA_API_KEY` 就能跑。

## 注意事项

- 作品列表要的是 sec_uid（`MS4wLjABAAAA...`），不是 App 里显示的抖音号。账号信息接口会把主页链接转成它。
- 作品数只当参考。这次搜索结果卡片上写 338，账号信息写 323，翻完是 324 条。私密、仅好友可见和已删除的视频不在列表里，所以条数也可能比 `posts` 少，以翻完的为准。
- 按最新排时，第一页最前面是账号置顶的视频（最多三条），它们不按时间排。加 `view=full`，置顶的会带 `ext.is_pinned`，算发布节奏前先把它们挑出来。
- `published_at` 是 UTC 时间。不换成北京时间的话，早上 8 点前发的会算到前一天，按天、按月统计都会偏。
- 播放量接口返回的 `published_at` 是从视频 ID 推出来的上传时间。定时发布的作品，这个时间比列表里的发布时间早：上面最新那条早了将近 22 小时。两边的数据合到一张表时，发布时间用列表里的。

## 常见问题

**要登录抖音账号吗？会不会被封号？**

不用登录，也不用 Cookie。调用用的是你的 okdata key，你的抖音账号不参与，也就谈不上被封。

**能直接导出成 Excel 吗？**

上面的脚本写的是 CSV，编码用 utf-8-sig，Excel 直接打开中文不乱码。要 xlsx 的话，用 pandas 读进来再 `to_excel` 一次。

**翻完一个号要多久？**

这次 17 页用了 105 秒，一页 6 秒左右。作品越多，页数越多，时间大致按页数算。

**能拿到每条视频的播放量吗？**

作品列表里没有。要播放量，对每条视频再调一次[抖音视频播放量](/zh/apis/douyin/videos/metrics/)，按视频 ID 或链接查，一条 $0.0025。

**只想看最近发了什么，或者每天看有没有新作品？**

每天取一次第一页（按最新排），和上次存下的视频 ID 比一下，多出来的就是新发的。20 个竞品每周取一次，一年 $2.60。要定期盯多个账号，可以看[竞品监测方案](/zh/solutions/competitor-monitoring/)。

## 其他选择

TikTokDownloader、Douyin_TikTok_Download_API 可以用你自己的 Cookie 把账号下的视频文件下载下来，适合做归档。抖音开放平台只能拿到授权了你应用的账号的视频，适合自己的账号或客户的账号。

## 用到的接口

- [抖音账号作品列表](https://okdata.online/zh/apis/douyin/users/videos/list/) `douyin.users.videos.list`：$0.0025/次 · 每页约 20 条视频
- [抖音账号信息](https://okdata.online/zh/apis/douyin/users/get/) `douyin.users.get`：$0.0025/次
- [抖音视频播放量](https://okdata.online/zh/apis/douyin/videos/metrics/) `douyin.videos.metrics`：$0.0025/次
- [抖音视频详情](https://okdata.online/zh/apis/douyin/videos/get/) `douyin.videos.get`：$0.0025/次

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [抖音 API Python 教程：搜索、视频、账号和评论（2026）](https://okdata.online/zh/guides/douyin-api-python/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [怎么从主页链接拿到抖音用户的 sec_uid？](https://okdata.online/zh/answers/douyin-sec-uid/)
- [抖音工具老提示 Cookie 失效，怎样才能不再依赖 Cookie？](https://okdata.online/zh/answers/douyin-cookie-expired/)
- [能通过 API 获取抖音视频的播放量吗？](https://okdata.online/zh/answers/douyin-video-play-count/)
- [扣子（Coze）或 Dify 工作流里，怎么不用 Cookie 拿到抖音、小红书数据？](https://okdata.online/zh/answers/coze-dify-douyin-xiaohongshu-data/)
- [抖音开放平台的官方 API 能拿到别人的视频和评论吗？](https://okdata.online/zh/answers/douyin-open-platform-api/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-12-28）：

- https://github.com/jiji262/douyin-downloader/issues/155
- https://github.com/yt-dlp/yt-dlp/issues/2120

更新于 2026-12-28
