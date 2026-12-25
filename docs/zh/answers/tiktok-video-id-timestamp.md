网页版：https://okdata.online/zh/answers/tiktok-video-id-timestamp/

# 能从 TikTok 视频 ID 看出发布时间吗？

> TikTok 视频 ID 的高 32 位就是以秒为单位的 Unix 时间戳。位的布局、手算示例、和真实发布时间差多少，以及什么时候该直接调接口。

**简短回答：**能，大致能：把 64 位的视频 ID 右移 32 位，得到的就是以秒为单位的 Unix 时间戳，通常和发布时间只差几秒。不用联网，视频删了也能算。要精确时间的话，okdata 的 TikTok 视频详情接口会在 published_at 里返回，连同各项数据，每次 $0.0025。

`7685272005228685423` 这样的 TikTok 视频 ID 不是随机数。它是一个 64 位整数，最高的 32 位是 TikTok 生成这个 ID 时的 Unix 时间，单位是秒。把这 32 位取出来，就能知道视频大概什么时候发的，不用打开 TikTok，视频被删了也照样能算。

## 位的布局

| 位 | 存的是什么 |
|---|---|
| 63 到 32 | Unix 时间戳，单位秒 |
| 31 到 0 | 毫秒、序列号、对象类型和机器编号（取证工具的解读） |

TikTok 的其他对象也用同一套编号，比如用户 ID、音乐 ID，所以这个办法同样能给它们断代。低 32 位没有特别需要就别去解读，有用的是时间戳。

## 手算示例

以 `7685272005228685423` 为例：

1. 右移 32 位（等同于整除 4,294,967,296）：`7685272005228685423 >> 32 = 1789366827`。
2. 当作 Unix 秒数读：1789366827 是 2026 年 9 月 14 日 06:20:27 UTC，北京时间 14:20:27。

一定要把 ID 当成数字来算，对字符串做位移得出来的是乱码。JavaScript 里要用 `BigInt`，因为这个 ID 超出了普通数字能精确表示的范围。

## 准不准

ID 是在内容保存前一刻生成的，所以算出来的时间通常比 TikTok 显示的发布时间略早一点。Bellingcat 的小工具就是基于 Ryan Benson 的这篇文章做的，他观察到的大多数在 5 秒以内，最多差 18 秒。我们自己从搜索结果里抽了十来个视频核对，多数在半分钟以内，但有一个差了将近一天。所以 ID 适合用来排序、粗略断代，不适合拿来证明精确到哪一分钟。

## 什么时候直接调接口

[TikTok 视频详情](/zh/apis/tiktok/videos/get/)传 ID 或链接，返回 UTC 的 `published_at`，还有文案、作者，以及播放、点赞、评论和分享数。

| 需求 | 做法 | 费用 |
|---|---|---|
| 一批 ID 的大致日期 | 本地解码 | 免费 |
| 精确发布时间和当前数据 | 每个视频调一次详情 | $0.0025 |
| 投放表里的 500 个视频 | 调 500 次 | $1.25 |

## 示例

```python
import os, requests
from datetime import datetime, timezone

def id_time(video_id: str) -> datetime:
    return datetime.fromtimestamp(int(video_id) >> 32, tz=timezone.utc)

vid = "7685272005228685423"
print("ID 推算:", id_time(vid).isoformat())

body = requests.get("https://api.okdata.online/v1/tiktok/get/video", timeout=60,
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": vid, "fields": "id,published_at,metrics.views"}).json()
if body["code"] == "ok":
    print("published_at:", body["data"]["item"]["published_at"])
else:
    print(body["code"])  # 视频已删除时是 not_found，照常计费
```

## 限制

- ID 只能告诉你“什么时候”，告诉不了“谁发的、发了什么”。已删除视频的文案和作者无从获取，详情接口返回 `not_found`，这次调用照常计费。
- 视频详情也接受图文帖子的链接（路径是 `/photo/` 而不是 `/video/`）。
- vm.tiktok.com 这类短链在解析之前看不到 ID，见[怎么从 TikTok 短链拿到视频 ID](/zh/answers/tiktok-short-link-video-id/)。

## 用到的接口

- [TikTok 视频详情](https://okdata.online/zh/apis/tiktok/videos/get/) `tiktok.videos.get`：$0.0025/次

## 更多TikTok内容

- [TikTok API](https://okdata.online/zh/apis/tiktok/)
- [TikTok API Python 教程：导出视频评论做情感分析（2026）](https://okdata.online/zh/guides/tiktok-comments-python/)
- [怎么拉取 TikTok 创意中心热门广告，再到广告库里查某个品牌](https://okdata.online/zh/guides/tiktok-creative-center-top-ads/)
- [怎么按关键词批量采集 TikTok Shop 商品评价](https://okdata.online/zh/guides/tiktok-shop-product-reviews/)
- [TikTok Research API 只给高校研究者，企业要拿 TikTok 公开数据用什么？](https://okdata.online/zh/answers/tiktok-research-api-alternative/)
- [TikTokApi 一直报 EmptyResponseException，有没有更稳的 TikTok 数据获取方式？](https://okdata.online/zh/answers/tiktokapi-emptyresponseexception/)
- [有没有按次付费、能拿 TikTok 和 X（推特）公开数据的 API？](https://okdata.online/zh/answers/tiktok-x-pay-per-call-api/)
- [社媒数据接口返回的数据有多新？](https://okdata.online/zh/answers/how-fresh-is-social-media-api-data/)
- [按千次播放给剪辑手结算，怎么统计 TikTok、YouTube Shorts、Instagram Reels 和 X 上每条切片的播放量？](https://okdata.online/zh/answers/clipper-payout-view-tracking/)
- [怎么把一条 TikTok 视频的评论全部导出成 CSV 或 Excel？](https://okdata.online/zh/answers/export-tiktok-comments-csv/)
- [TikTok 数据接口怎么选：官方 Research API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/tiktok-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)

## 资料来源

- [Tinkering with TikTok Timestamps（Ryan Benson）](https://hindsig.ht/blog/tinkering-with-tiktok-timestamps/) (读取于 2026-11-12)
- [unfurl：TikTok ID 解析器与位布局](https://github.com/obsidianforensics/unfurl/blob/main/unfurl/parsers/parse_tiktok.py) (读取于 2026-11-12)
- [bellingcat/tiktok-timestamp](https://github.com/bellingcat/tiktok-timestamp) (读取于 2026-11-12)
- [Just Another Hour on TikTok：通过 ID 抽样获取 TikTok 完整切片（arXiv 2504.13279）](https://arxiv.org/abs/2504.13279) (读取于 2026-11-12)

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/davidteather/TikTok-Api/issues/318
- https://github.com/davidteather/TikTok-Api/issues/1022

更新于 2026-11-12
