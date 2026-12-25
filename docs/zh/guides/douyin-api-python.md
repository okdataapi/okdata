网页版：https://okdata.online/zh/guides/douyin-api-python/

# 抖音 API Python 教程：搜索、视频、账号和评论（2026）

> 用 Python 读抖音公开数据：关键词搜索、视频详情、账号信息、账号作品和评论，附带翻页、重试和跑一遍的花费。

抖音开放平台服务的是授权了你应用的用户，所以这篇教程改用 okdata 的五个接口，直接用 requests 调：抖音视频搜索、视频详情、账号信息、账号作品列表和视频评论。示例一共 6 次调用，花费 $0.0345；请求到了平台的调用，返回为空、查不到或出错也照常计费。

更新于 2026-11-12

抖音有没有官方 API 能干这件事？抖音开放平台是围绕用户授权设计的。它的“获取用户公开信息”接口要传 `access_token` 和 `open_id`，这两个值只有在用户登录你的应用、授权 `user_info` 权限之后才拿得到。开放平台也列出了关键词视频搜索（scope 为 `aweme.dy.video_search`），但要单独申请到这项权限才能调用。如果你做的是给授权用户用的应用，或者你的应用已经拿到了这项权限，走官方渠道是对的。两者的边界可以看[抖音开放平台能拿到哪些数据](https://okdata.online/zh/answers/douyin-open-platform-api/)。

这篇教程讲的是另一种情况：想在 Python 脚本里读抖音公开数据，不想走应用审核、OAuth 授权，也不想碰 Cookie 和签名。最后你会得到一个能复用的小客户端：一个负责报错和重试的函数、一个带页数上限的翻页器、五个接口，以及一份 JSON 报告。

## 分步操作

### 第一步：准备环境

需要 Python 3.9 以上、`requests`，以及放在环境变量里的 API key。没有 SDK 要装。

```bash
pip install requests
export OKDATA_API_KEY=okd_...
```

每次调用都是对 `https://api.okdata.online` 加接口路径发 GET 请求，key 放在 Bearer 头里。成功时 `"code"` 为 `"ok"`，数据在 `data` 里，列表接口还会带 `page`。出错时返回 `code`、`message`、`request_id` 和一个 `retry` 提示：`yes` 表示稍后可以重试（有 `retry_after_seconds` 就按它等），其他值说明要改请求或者跳过。

### 第二步：搜索视频

[抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/)接收 `query` 和 `sort`，`sort` 可选 `relevance`（默认）、`latest` 或 `most_liked`。一次调用返回约 7 条视频，每次 $0.022。每条有 `id`、文案 `text`、作者 `author`（其中 `author.id` 就是 sec_uid）、包含点赞、评论、分享、收藏的 `metrics`，以及 `published_at` 和 `hashtags`。图文作品的 `type` 为 `"image"`，图片在 `images` 里。

```bash
curl -G "https://api.okdata.online/v1/douyin/search/videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=露营装备' \
  --data-urlencode 'sort=most_liked'
```

### 第三步：按 ID 或链接取单条视频

[抖音视频详情](https://okdata.online/zh/apis/douyin/videos/get/)接收 `id` 或 `url`，v.douyin.com 的分享链接可以直接当 `url` 传，每次 $0.0025。已知视频想刷新数据，或者手上只有别人发来的一个链接时用它。加 `view=full` 还能拿到 `ext.duration_ms`（时长）和 `ext.music`（音乐名）。

```bash
curl -G "https://api.okdata.online/v1/douyin/get/video" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=7438215906473820455' \
  --data-urlencode 'view=full'
```

### 第四步：作者的账号信息

[抖音账号信息](https://okdata.online/zh/apis/douyin/users/get/)的 `id` 传 sec_uid，或者 `url` 传主页链接、分享链接，每次 $0.0025。返回 `followers`、`following`、`posts`（作品数）、`likes`（获赞总数）、`bio` 和 `verified`。`username` 是 App 里显示的抖音号。

```bash
curl -G "https://api.okdata.online/v1/douyin/get/user" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=MS4wLjABAAAAk3Vb9QpZr2LxWc7nYfTe1HdJ6sGuA0mKiOyPzR4tE8w'
```

### 第五步：作者的作品列表

[抖音账号作品列表](https://okdata.online/zh/apis/douyin/users/videos/list/)必须传 sec_uid 作为 `id`，一次返回约 20 条，从新到旧，每次 $0.0025。翻页和其他列表接口一样用 `cursor`。

### 第六步：视频下的评论

[抖音视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/)必须传视频 `id`，一次返回约 20 条一级评论，每次 $0.0025，按抖音自己的热度排序（`sort` 只有 `hot` 一个值）。每条评论有 `text`、`author`、`likes`、`replies`、`published_at` 和 `ip_location`。

```bash
curl -G "https://api.okdata.online/v1/douyin/list/video_comments" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=7438215906473820455'
```

### 第七步：完整脚本

脚本跑的就是上面的示例：搜索，取点赞最多的视频，拉它的详情、作者信息和作者最新作品，再读两页评论，写进 `douyin_report.json`。`call` 给每次逻辑调用生成一个 `Idempotency-Key`，重试时沿用同一个 key。限流那次不扣费；平台出错后的重试算新调用，会再计费一次。

```python
import json
import os
import time
import uuid
import requests

API = "https://api.okdata.online"
SESSION = requests.Session()
SESSION.headers["Authorization"] = f"Bearer {os.environ['OKDATA_API_KEY']}"
COMMENT_PAGES = 2  # 每页一次调用


class ApiError(Exception):
    def __init__(self, body):
        super().__init__(f"{body['code']}: {body['message']} (request {body['request_id']})")
        self.code = body["code"]


def call(path, **params):
    key = str(uuid.uuid4())  # 重试沿用同一个 key；平台出错后的重试照常计费
    for attempt in range(3):
        body = SESSION.get(API + path, params=params, headers={"Idempotency-Key": key}, timeout=60).json()
        if body["code"] == "ok":
            return body
        if body.get("retry") == "yes" and attempt < 2:
            time.sleep(body.get("retry_after_seconds") or 5)
            continue
        raise ApiError(body)


def pages(path, max_pages, **params):
    """逐页返回结果；到 max_pages 或 has_more 为 false 时停。"""
    cursor = None
    for _ in range(max_pages):
        body = call(path, **params, **({"cursor": cursor} if cursor else {}))
        yield from body["data"]["items"]
        if not body["page"]["has_more"]:
            return
        cursor = body["page"]["next_cursor"]


found = call("/v1/douyin/search/videos", query="露营装备", sort="most_liked")["data"]["items"]
if not found:
    raise SystemExit("no videos for that query")
top = max(found, key=lambda v: v["metrics"]["likes"] or 0)

video = call("/v1/douyin/get/video", id=top["id"], view="full")["data"]["item"]
author = call("/v1/douyin/get/user", id=video["author"]["id"])["data"]["item"]
latest = call("/v1/douyin/list/user_videos", id=author["id"])["data"]["items"]
comments = list(pages("/v1/douyin/list/video_comments", COMMENT_PAGES, id=video["id"]))

report = {
    "video": {"id": video["id"], "text": video["text"], "likes": video["metrics"]["likes"],
              "comments": video["metrics"]["comments"], "music": video.get("ext", {}).get("music")},
    "author": {"sec_uid": author["id"], "name": author["name"], "followers": author["followers"],
               "videos": author["posts"], "likes": author["likes"]},
    "latest_videos": [{"id": v["id"], "text": v["text"], "published_at": v["published_at"],
                       "likes": v["metrics"]["likes"]} for v in latest],
    "comments": [{"text": c["text"], "likes": c["likes"], "replies": c["replies"],
                  "ip_location": c["ip_location"]} for c in comments],
}
with open("douyin_report.json", "w", encoding="utf-8") as f:
    json.dump(report, f, ensure_ascii=False, indent=2)
```

想读得更多，把 `COMMENT_PAGES` 调大，或者把作品列表那一步也换成 `pages`。20 条视频各读 10 页评论是 200 次调用，花费 $0.50。

## 注意事项

- **没有播放量。** 抖音不公开播放数，所以每条视频的 `metrics.views` 都是 null，`meta.unavailable` 里写的原因是 `platform`。`title` 也是 null，抖音的文案在 `text` 里。
- **账号有三种 ID。** 账号类接口要的是 sec_uid（以 `MS4wLjABAAAA` 开头）；抖音号在 `username`；数字 uid 在 `view=full` 时的 `ext.uid` 里。详见[怎么获取抖音 sec_uid](https://okdata.online/zh/answers/douyin-sec-uid/)。
- **链接可以直接传。** 视频详情和账号信息都接受分享链接，各种链接格式的区别见[抖音分享链接怎么转成视频 ID](https://okdata.online/zh/answers/douyin-share-link-to-video-id/)。
- **删掉的也计费，跳过就行。** 已删除的视频或被封的账号返回 `not_found`，照常计费。脚本会抛出 `code == "not_found"` 的 `ApiError`，批量跑时捕获它、跳过即可。
- **回复只有数量。** 评论带 `replies`（下面有几条回复），但没有回复正文。
- **花费由上限控制。** 每页一次调用，所以 `pages` 的 `max_pages` 同时就是花费上限。参数错误和限流不花钱，但请求到了平台的空结果和出错照常计费，预算要留出这部分。

要一次导出很多条视频的评论，可以看分步教程[批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)，从一次搜索直接到 CSV。想从评论里提炼观点，看[怎么把抖音评论整理成情感分析摘要](https://okdata.online/zh/answers/douyin-export-comments-sentiment/)。

## 示例花费

搜一次“露营装备”，取点赞最多的视频详情、作者信息和最新作品，再读这条视频下两页评论

| 接口 | 调用次数 | 单价 | 小计 |
|---|---|---|---|
| [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) | 1 | $0.022 | $0.022 |
| [抖音视频详情](https://okdata.online/zh/apis/douyin/videos/get/) | 1 | $0.0025 | $0.0025 |
| [抖音账号信息](https://okdata.online/zh/apis/douyin/users/get/) | 1 | $0.0025 | $0.0025 |
| [抖音账号作品列表](https://okdata.online/zh/apis/douyin/users/videos/list/) | 1 | $0.0025 | $0.0025 |
| [抖音视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/) | 2 | $0.0025 | $0.005 |
| 合计 | 6 |  | $0.0345 |

按本页生成时的价格计算。请求到了平台的调用，返回为空或出错也照常计费。

## 在你的 AI 里用（MCP）

先接好 MCP 服务，然后直接说你要什么。智能体会自己找到这些接口、看清价格，再用你的余额调用。

可以这样说：在抖音搜“露营装备”，打开点赞最多的那条视频，查一下作者的账号信息和最近发的作品，再读这条视频下前两页评论，总结评论区大家在问什么。

```json
{
  "endpoint": "douyin.videos.search",
  "params": {
    "query": "露营装备"
  },
  "idempotency_key": "<新的 UUID>"
}
```

MCP：`https://api.okdata.online/mcp`

## 本指南用到的接口

- [抖音视频搜索](https://okdata.online/zh/apis/douyin/videos/search/) `douyin.search.videos`：$0.022/次 · 每页约 7 条视频
- [抖音视频详情](https://okdata.online/zh/apis/douyin/videos/get/) `douyin.get.video`：$0.0025/次
- [抖音账号信息](https://okdata.online/zh/apis/douyin/users/get/) `douyin.get.user`：$0.0025/次
- [抖音账号作品列表](https://okdata.online/zh/apis/douyin/users/videos/list/) `douyin.list.user_videos`：$0.0025/次 · 每页约 20 条视频
- [抖音视频评论](https://okdata.online/zh/apis/douyin/videos/comments/list/) `douyin.list.video_comments`：$0.0025/次 · 每页约 20 条评论

## 更多抖音内容

- [抖音 API](https://okdata.online/zh/apis/douyin/)
- [怎么批量导出抖音视频评论](https://okdata.online/zh/guides/douyin-video-comments/)
- [怎么在抖音星图按条件找达人并拿到报价单](https://okdata.online/zh/guides/douyin-xingtu-creator-rates/)
- [抖音开放平台的官方 API 能拿到别人的视频和评论吗？](https://okdata.online/zh/answers/douyin-open-platform-api/)
- [抖音开放平台接口怎么申请？调用额度多少，要收费吗？](https://okdata.online/zh/answers/douyin-open-platform-api-access/)
- [千问里怎么拿到抖音、小红书、公众号的数据？](https://okdata.online/zh/answers/qwen-douyin-xiaohongshu-data/)
- [海外公司怎么拿到抖音数据，还要英文的？](https://okdata.online/zh/answers/douyin-data-outside-china-english/)
- [抖音的 a_bogus 参数是什么？要拿抖音数据一定得自己生成吗？](https://okdata.online/zh/answers/douyin-a-bogus-signature/)
- [抖音爬虫的签名又失效了，是继续修还是换数据接口？](https://okdata.online/zh/answers/douyin-scraper-broke-signature/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

- [抖音开放平台 OpenAPI: 获取用户公开信息](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/account-management/get-account-open-info) (读取于 2026-11-12)
- [抖音开放平台 OpenAPI: 抖音视频搜索](https://developer.open-douyin.com/docs/resource/zh-CN/dop/develop/openapi/douyin-search-capability/aweme-dy-video-search) (读取于 2026-11-12)
