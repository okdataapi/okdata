网页版：https://okdata.online/zh/answers/clipper-payout-view-tracking/

# 按千次播放给剪辑手结算，怎么统计 TikTok、YouTube Shorts、Instagram Reels 和 X 上每条切片的播放量？

> 用一个 API key，按链接读 TikTok、YouTube Shorts、Instagram Reels 和 X 上每条切片的公开播放量，每周读几次，算出按千次播放该付多少。附费用和代码。

**简短回答：**按链接读每条切片的公开播放量就行，一个 key 管四个平台。okdata 每个平台都有一个详情接口，传链接就返回播放量：TikTok 每条 $0.0025，YouTube Shorts 每条 $0.0025，Instagram Reels 每条 $0.005，X 每条 $0.0025。按固定日子存快照，只给上次结算之后新增的播放付钱。200 条切片每周读两次、连读四周，再每周两次查 40 个剪辑手账号有没有发新切片，一个月共 $5.80。

做出海切片分发的团队常遇到这种局面：一档播客找了 40 个剪辑手，大家把切片发到 TikTok、YouTube Shorts、Instagram Reels 和 X，按每千次播放给钱。一周下来表格里攒了 200 个链接，每隔几天就得有人挨个点开、抄下播放数、算每人该拿多少。剪辑手不会把账号交出来，各平台的数据后台也只有号主自己看得到。所有人都看得到的，是每条帖子下面那个公开播放数，用接口读的就是它。

## 最省事：接一次，直接问

在你常用的助手里接一次 okdata。Claude 加一个自定义连接器，登录授权就行，不用复制 key（[Claude 接入页](/zh/integrations/claude/)）；Cursor、Claude Code 这类 MCP 客户端填上 https://api.okdata.online/mcp 和你的 key（[MCP 页](/zh/mcp/)）；或者把 [agents.md](/agents.md) 里那句接入说明交给你的智能体。之后直接说：

- 「这是切片表，三列：剪辑手、链接、已结算播放。把每个链接现在的播放量读出来，加一列上次结算后新增的播放，再按我们每千次的价格算出应付金额，带上读取时间还给我。开始前先告诉我要花多少钱。」
- 「列出 @clipper_one 这周在 YouTube 发的 Shorts 和在 Instagram 发的 Reels，带播放量，标出表里还没有的。」

哪个链接该调哪个接口，智能体自己判断。

## 哪个接口读哪种链接

四个详情接口都接受 `url` 参数，剪辑手交来什么链接就直接传什么。播放量都在 `metrics.views` 里。

| 切片 | 接口 | `metrics.views` 是什么 | 价格 |
|---|---|---|---|
| TikTok 视频，完整链接或短链 | [TikTok 视频详情](/zh/apis/tiktok/videos/get/) | 播放数 | $0.0025 |
| YouTube Shorts（`/shorts/` 链接） | [YouTube 视频详情](/zh/apis/youtube/videos/get/) | 观看数 | $0.0025 |
| Instagram Reels（`/reel/` 或 `/p/` 链接） | [Instagram 帖子详情](/zh/apis/instagram/posts/get/) | 播放数 | $0.005 |
| X 帖子 | [X 帖子详情](/zh/apis/x/posts/get/) | 浏览数 | $0.0025 |

想找剪辑手发了却没报上来的切片，就读他们账号的最新内容：[TikTok 账号作品](/zh/apis/tiktok/users/videos/list/)每页 10 条，[YouTube 频道视频](/zh/apis/youtube/channels/videos/list/)加 `type=short` 每页约 30 条，[Instagram 账号帖子](/zh/apis/instagram/users/posts/list/)加 `type=reel` 每页 12 条，[X 账号帖子](/zh/apis/x/users/posts/list/)每页 20 条。每条都带链接和播放量，发得勤的剪辑手，读一页最新内容就能顺手拿到最近几条的数。

## 跟一个月，花多少

设定：200 条切片（TikTok 80、YouTube Shorts 50、Instagram Reels 40、X 30），每周一、周四各读一次，连读四周；同样的日子查 40 个剪辑手账号（每个平台 10 个）有没有新切片。

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 80 条 TikTok，各读 8 次 | 640 | $1.60 |
| 50 条 YouTube Shorts，各读 8 次 | 400 | $1.00 |
| 40 条 Instagram Reels，各读 8 次 | 320 | $1.60 |
| 30 条 X 帖子，各读 8 次 | 240 | $0.60 |
| 40 个剪辑手账号，各读最新一页 8 次 | 320 | $1.00 |
| 一个月合计 | 1,920 | $5.80 |

按次付费，不用订阅，每个接口单独定价。最低充 $10，余额不过期；新 key 自带 $0.20 试用额度。

## 代码：读切片表，写结算表

`clips.csv` 三列：`clipper`、`url`、`paid_views`（已经结算过的播放量，新切片留空）。脚本把每个链接读一遍，同一条切片重复提交会被标出来，结果写进 `payouts.csv`。

```python
import csv, os, requests
from datetime import datetime, timezone
from urllib.parse import urlparse

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
RATE = 1.50  # 每千次播放付多少
DETAIL = {"tiktok.com": "/v1/tiktok/get/video", "youtube.com": "/v1/youtube/get/video",
          "youtu.be": "/v1/youtube/get/video", "instagram.com": "/v1/instagram/get/post",
          "x.com": "/v1/x/get/post", "twitter.com": "/v1/x/get/post"}

def detail_path(url):
    host = urlparse(url).hostname or ""
    return next((p for d, p in DETAIL.items() if host == d or host.endswith("." + d)), None)

def views(url):
    path = detail_path(url)
    if not path:
        return None, None, "不是这四个平台的链接"
    body = requests.get(API + path, headers=H, timeout=60,
                        params={"url": url, "fields": "id,metrics.views"}).json()
    if body["code"] != "ok":
        return None, None, body["code"]
    item = body["data"]["item"]
    return f"{path}:{item['id']}", item.get("metrics", {}).get("views"), "ok"

now = datetime.now(timezone.utc).isoformat(timespec="seconds")
seen, out = set(), []
with open("clips.csv", newline="") as f:
    for row in csv.DictReader(f):
        key, current, status = views(row["url"])
        if key in seen:
            current, status = None, "duplicate"
        elif key:
            seen.add(key)
        new = max(0, current - int(row["paid_views"] or 0)) if current is not None else 0
        out.append({**row, "views_now": current, "new_views": new,
                    "payout": round(new / 1000 * RATE, 2), "status": status, "read_at": now})

with open("payouts.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]))
    w.writeheader()
    w.writerows(out)
print(f"{len(out)} 条切片，应付 {sum(r['payout'] for r in out):.2f}")
```

付完款，把 `views_now` 抄进 `paid_views`，旧的 `payouts.csv` 留着当这一轮的凭据。

## 结算公不公平，看这几点

- **定时存快照，按增量付钱。** 平台不给播放历史，每次读到的只是那一刻的数。固定日子读，每一轮连同读取时间（返回里的 `meta.fetched_at`）一起存下来，只付上次结算之后新增的部分。两次之间播放数变少的，脚本按 0 算，不会算出负数。
- **定好统计窗口。** 在活动规则里写清楚，切片发出后多少天内的播放算钱，过了窗口就不再读，成本也跟着封顶。
- **去重。** 同一条切片的短链和完整链接会解析成同一个 ID，脚本把第二条标成 `duplicate`。别的剪辑手重新上传的同一段内容是另一条帖子，ID 不同，要靠文案、时长和发布时间对比才能抓出来，转发搬运算不算钱，规则里先说清楚。
- **播放量就是读取那一刻平台公开显示的数。** 各平台算法不一样：YouTube 在视频开始播放时就记一次观看，Shorts 也一样，从 2026 年 11 月起，观看页上的公开数还会加上电视大屏一起看的估算人次；Instagram 的开发者文档把播放量写成媒体被播放的次数；X 的开发者文档说，帖子每出现在别人屏幕上一次就记一次曝光，不去重，同一个人看两次算两次。所以可以考虑每个平台单独定一个千次价格。
- **图片帖和失效链接。** Instagram 的图片帖没有播放数，`metrics.views` 是 null。切片被删或设成私密会返回 `not_found`，按最后一次结算的数为准，之后不用再读。

## 相关回答

- 单个平台：[按链接查 TikTok 数据](/zh/answers/tiktok-video-stats-by-url/)、[YouTube Shorts 播放量](/zh/answers/youtube-shorts-view-count/)、[X 帖子浏览量](/zh/answers/tweet-view-count-api/)。
- TikTok 官方接口为什么读不了别人的账号：[TikTok Display API 和他人账号](/zh/answers/tiktok-display-api-other-accounts/)。

## 用到的接口

- [TikTok 视频详情](https://okdata.online/zh/apis/tiktok/videos/get/) `tiktok.videos.get`：$0.0025/次
- [YouTube 视频详情](https://okdata.online/zh/apis/youtube/videos/get/) `youtube.videos.get`：$0.0025/次
- [Instagram 帖子详情](https://okdata.online/zh/apis/instagram/posts/get/) `instagram.posts.get`：$0.005/次
- [X 帖子详情](https://okdata.online/zh/apis/x/posts/get/) `x.posts.get`：$0.0025/次
- [TikTok 账号作品](https://okdata.online/zh/apis/tiktok/users/videos/list/) `tiktok.users.videos.list`：$0.0025/次 · 每页约 10 条视频
- [YouTube 频道视频](https://okdata.online/zh/apis/youtube/channels/videos/list/) `youtube.channels.videos.list`：$0.0025/次 · 每页约 30 条视频
- [Instagram 账号帖子](https://okdata.online/zh/apis/instagram/users/posts/list/) `instagram.users.posts.list`：$0.005/次 · 每页约 12 条帖子
- [X 账号帖子列表](https://okdata.online/zh/apis/x/users/posts/list/) `x.users.posts.list`：$0.0025/次 · 每页约 20 条帖子

## 更多TikTok内容

- [TikTok API](https://okdata.online/zh/apis/tiktok/)
- [Instagram API Python 教程：账号、帖子、评论和 Reels 字幕（2026）](https://okdata.online/zh/guides/instagram-api-python/)
- [TikTok API Python 教程：导出视频评论做情感分析（2026）](https://okdata.online/zh/guides/tiktok-comments-python/)
- [怎么拉取 TikTok 创意中心热门广告，再到广告库里查某个品牌](https://okdata.online/zh/guides/tiktok-creative-center-top-ads/)
- [怎么按关键词批量采集 TikTok Shop 商品评价](https://okdata.online/zh/guides/tiktok-shop-product-reviews/)
- [怎么按关键词搜 X（推特）帖子并导出](https://okdata.online/zh/guides/x-search-posts-by-keyword/)
- [通过 API 拿 1000 条 YouTube 视频或评论要多少钱？](https://okdata.online/zh/answers/youtube-api-cost-per-1000/)
- [YouTube Data API 免费吗？每个接口扣多少配额？](https://okdata.online/zh/answers/youtube-data-api-quota-cost/)
- [TikTokApi 一直报 EmptyResponseException，有没有更稳的 TikTok 数据获取方式？](https://okdata.online/zh/answers/tiktokapi-emptyresponseexception/)
- [twscrape 报 No active accounts、账号一直被锁，还有别的办法吗？](https://okdata.online/zh/answers/twscrape-no-active-accounts/)
- [有没有给 Claude 或 Cursor 用的 Instagram MCP 服务，能看主页、Reels、评论和话题？](https://okdata.online/zh/answers/instagram-mcp-server-claude/)
- [TikTok 数据接口怎么选：官方 Research API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/tiktok-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [X（推特）数据接口怎么选：官方按量付费 API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/x-twitter-data-apis/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-19）：

- https://support.google.com/youtube/answer/2991785?hl=en
- https://developers.facebook.com/docs/instagram-platform/reference/instagram-media/insights/
- https://docs.x.com/x-api/fundamentals/metrics
- https://developers.google.com/apps-script/samples/automations/youtube-tracker

更新于 2026-11-19
