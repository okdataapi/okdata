网页版：https://okdata.online/zh/guides/wechat-channels-api-python/

# 视频号 API Python 教程：搜索、作品、账号和评论（2026）

> 用 Python 和 requests 读视频号的公开数据：视频搜索、作品详情、账号搜索、账号作品和评论，不用扫码登录。ID 怎么用、怎么翻页、完整代码和花费。

在 Python 里用五个接口就够：视频号视频搜索、作品详情、账号搜索、账号作品和作品评论，每个都是带 API key 的普通 HTTPS GET 请求，不用登录微信。下面的示例一共 6 次调用，花费 $0.228；请求到了平台的调用，返回为空、查不到或出错也照常计费。

更新于 2026-11-12

视频号有没有能读别人视频的官方 API？没有。微信开放文档里视频号这一块，讲的是视频号小店、本地生活团购，以及视频号助手 API；视频号助手 API 读的是你自己账号的数据：直播记录、橱窗商品、留资、直播大屏和罗盘达人版的带货数据。小程序可以跳转或内嵌一条视频号视频，用的是从视频号助手或 App 里手动复制的 ID 或 token，作用是播放，不是返回数据。官方文档里没有任何接口能拿到别人账号的视频、数据或评论。

所以大多数用 Python 抓视频号的项目，最后都绕回到一个登录着的微信会话上：手机扫码，想办法让登录态别掉，读数据用的那个微信号还要自己承担被风控的风险。这篇走另一条路：每次调用就是一个 HTTPS GET，请求头里带 API key。不需要微信账号，不用 Cookie，不用扫码，也不用处理签名，Python 里只用到 `requests`。

## 分步操作

先在终端里设好 key：`export OKDATA_API_KEY=okd_...`。所有接口的返回结构都一样：成功时 `code` 是 `"ok"`；列表接口的结果在 `data.items`，翻页信息在 `page`；单个对象的接口，结果在 `data.item`。

### 第一步：按关键词搜视频

[视频号视频搜索](https://okdata.online/zh/apis/wechat_channels/videos/search/)的参数有 `query`，可选的 `sort`（默认 `relevance`，另有 `latest`、`popular`），以及可选的 `published_within`（`day`、`week` 或 `half_year`）。一次调用最多返回约 10 条视频，每次 $0.095：描述、发布时间、账号名称和头像、点赞数和封面。每条结果的 `id` 是 `export/` 开头的加密 ID，会过期，想要的视频要在同一次运行里查详情。

```bash
curl -G "https://api.okdata.online/v1/wechat_channels/search/videos" -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=露营装备' --data-urlencode 'sort=popular' --data-urlencode 'published_within=week'
```

### 第二步：查作品详情

[视频号作品详情](https://okdata.online/zh/apis/wechat_channels/videos/get/)接受数字作品 ID、搜索结果的 `export/` ID，或者用 `url` 传分享链接。每次 $0.022，返回数字 `id`、`author.id` 里的账号 ID、`metrics.likes`、`metrics.comments`、`metrics.shares`、`metrics.favorites`；加上 `view=full`，`ext` 里还有位置和时长。

```bash
curl -G "https://api.okdata.online/v1/wechat_channels/get/video" -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://weixin.qq.com/sph/AqR7tLm2Kd'
```

### 第三步：按名称找账号

[视频号账号搜索](https://okdata.online/zh/apis/wechat_channels/users/search/)的 `query` 填账号名称，走微信搜一搜，通常只返回最匹配的一个，每次 $0.022。返回的 `id` 是账号 ID，格式是 `v2_…@finder`。App 里显示的 `sph` 开头的视频号 ID 是另一回事，接口不认。

```bash
curl -G "https://api.okdata.online/v1/wechat_channels/search/users" -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=三联生活周刊'
```

### 第四步：拉账号作品

[视频号账号作品](https://okdata.online/zh/apis/wechat_channels/users/videos/list/)的 `id` 填 `v2_…@finder`，按从新到旧返回，每页约 15 条，每页 $0.045，每条带点赞、评论、转发和收藏。视频号的视频没有网页，所以作品的 `url` 是加密的视频文件，解密 key 在 `ext.decode_key`（需要 `view=full`）。

```bash
curl -G "https://api.okdata.online/v1/wechat_channels/list/user_videos" -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=v2_060000231003b20faec8c353a18ebca650858991e19fab55aa5e12f6d5010f5e0eeaaafc3520@finder'
```

### 第五步：读评论

[视频号作品评论](https://okdata.online/zh/apis/wechat_channels/videos/comments/list/)要的是数字作品 ID（不是 `export/` 那个），每页约 25 条一级评论，按热度排，每次 $0.022：`text`、`author.name`、`likes`、`replies`、`published_at` 和 `ip_location`。翻页时把上一次的 `page.next_cursor` 作为 `cursor` 传回去。

```bash
curl -G "https://api.okdata.online/v1/wechat_channels/list/video_comments" -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=14987320651142873906'
```

### 第六步：完整的 Python 脚本

所有调用都走同一个函数：检查 `body["code"]`，遇到已删除的内容就跳过，遇到限流或平台繁忙就用同一个 `Idempotency-Key` 重试。限流那次不扣费；平台繁忙后的重试算新调用，会再计费一次。翻页统一用一个带页数上限的生成器。结果写进 `channels.json`。

```python
import json
import os
import time
import uuid

import requests

API = "https://api.okdata.online"
KEY = os.environ["OKDATA_API_KEY"]
COMMENT_PAGES = 2   # 每页一次调用
VIDEO_PAGES = 1     # 每页一次调用，约 15 条


class NotFound(Exception):
    pass


def call(path, **params):
    headers = {"Authorization": f"Bearer {KEY}", "Idempotency-Key": str(uuid.uuid4())}
    for attempt in range(4):
        body = requests.get(API + path, headers=headers, params=params, timeout=60).json()
        if body["code"] == "ok":
            return body
        if body["code"] == "not_found":
            raise NotFound(body["message"])  # 已删除或不公开：照常计费，跳过即可
        if body.get("retry") in ("yes", "same_key"):
            time.sleep(body.get("retry_after_seconds") or 2 ** attempt)
            continue
        raise RuntimeError(f"{body['code']}: {body['message']} (request {body['request_id']})")
    raise RuntimeError(f"{path}: 重试 4 次仍然失败")


def paged(path, max_pages, **params):
    cursor = None
    for _ in range(max_pages):
        body = call(path, **params, **({"cursor": cursor} if cursor else {}))
        yield from body["data"]["items"]
        if not body["data"]["items"] or not body["page"]["has_more"]:
            return
        cursor = body["page"]["next_cursor"]


def keyword_report(query):
    hits = call("/v1/wechat_channels/search/videos", query=query, sort="popular",
                published_within="week")["data"]["items"]
    if not hits:
        return None
    video = call("/v1/wechat_channels/get/video", id=hits[0]["id"])["data"]["item"]
    comments = list(paged("/v1/wechat_channels/list/video_comments", COMMENT_PAGES, id=video["id"]))
    return {"hits": hits, "video": video, "comments": comments}


def account_report(name):
    found = call("/v1/wechat_channels/search/users", query=name)["data"]["items"]
    if not found:
        return None
    account = found[0]
    videos = list(paged("/v1/wechat_channels/list/user_videos", VIDEO_PAGES, id=account["id"]))
    return {"account": account, "videos": videos}


if __name__ == "__main__":
    report = {}
    try:
        report["keyword"] = keyword_report("露营装备")
    except NotFound:
        report["keyword"] = None  # 搜索之后、查详情之前，排第一的视频被删了
    report["account"] = account_report("三联生活周刊")
    with open("channels.json", "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print("搜到视频：", len((report["keyword"] or {}).get("hits", [])),
          "| 评论：", len((report["keyword"] or {}).get("comments", [])),
          "| 账号作品：", len((report["account"] or {}).get("videos", [])))
```

跑一遍就是上面的示例，6 次调用。想拿得更多，把两个页数上限调大；账号作品读 10 页是 $0.45。

## 注意事项

- **哪个 ID 用在哪。** 搜索给的是会过期的 `export/` ID；作品详情把它换成数字 ID，评论和回复都要数字 ID。账号在所有接口里都是 `v2_…@finder`。
- **哪些是 null。** 搜索结果没有评论、转发、收藏数，也没有账号 ID，查详情才补齐。播放量（`metrics.views`）永远拿不到，因为视频号本身不公开。隐藏了粉丝数的账号，`followers` 是 null。每个 null 字段及原因都写在 `meta.unavailable` 里。
- **精简返回。** `fields=id,text,metrics.likes` 只保留你点名的字段，`view=compact` 每个对象返回的字段更少。两者都不影响价格。
- **回复。** 评论下面的楼中楼用[视频号评论回复](https://okdata.online/zh/apis/wechat_channels/comments/replies/list/)，参数是评论 ID 加数字作品 ID。
- **哪些计费。** 已删除的视频、对不上的账号返回 `not_found`，请求到了平台就照常计费，平台繁忙和其他平台错误也一样。限流和参数错误不扣费。

如果不想写 Python，想在 Claude 或其他智能体里直接调这些接口，接上 [MCP 服务](https://okdata.online/zh/mcp/)即可。拿 key 和试用额度的步骤见[快速开始](https://okdata.online/zh/docs/quickstart/)。

## 示例花费

搜一次“露营装备”，查排第一的视频详情，按名称找一个账号并拉它最新一页作品，再读排第一的视频下两页评论

| 接口 | 调用次数 | 单价 | 小计 |
|---|---|---|---|
| [视频号视频搜索](https://okdata.online/zh/apis/wechat_channels/videos/search/) | 1 | $0.095 | $0.095 |
| [视频号作品详情](https://okdata.online/zh/apis/wechat_channels/videos/get/) | 1 | $0.022 | $0.022 |
| [视频号账号搜索](https://okdata.online/zh/apis/wechat_channels/users/search/) | 1 | $0.022 | $0.022 |
| [视频号账号作品](https://okdata.online/zh/apis/wechat_channels/users/videos/list/) | 1 | $0.045 | $0.045 |
| [视频号作品评论](https://okdata.online/zh/apis/wechat_channels/videos/comments/list/) | 2 | $0.022 | $0.044 |
| 合计 | 6 |  | $0.228 |

按本页生成时的价格计算。请求到了平台的调用，返回为空或出错也照常计费。

## 在你的 AI 里用（MCP）

先接好 MCP 服务，然后直接说你要什么。智能体会自己找到这些接口、看清价格，再用你的余额调用。

可以这样说：在视频号搜最近一周的“露营装备”，打开最热的那条，给我它的数据和两页评论；再找到账号“三联生活周刊”，列出它最新的作品。

```json
{
  "endpoint": "wechat_channels.videos.search",
  "params": {
    "query": "露营装备推荐"
  },
  "idempotency_key": "<新的 UUID>"
}
```

MCP：`https://api.okdata.online/mcp`

## 本指南用到的接口

- [视频号视频搜索](https://okdata.online/zh/apis/wechat_channels/videos/search/) `wechat_channels.search.videos`：$0.095/次 · 每页约 10 条视频
- [视频号作品详情](https://okdata.online/zh/apis/wechat_channels/videos/get/) `wechat_channels.get.video`：$0.022/次
- [视频号账号搜索](https://okdata.online/zh/apis/wechat_channels/users/search/) `wechat_channels.search.users`：$0.022/次 · 每页约 1 个账号
- [视频号账号作品](https://okdata.online/zh/apis/wechat_channels/users/videos/list/) `wechat_channels.list.user_videos`：$0.045/次 · 每页约 15 条视频
- [视频号作品评论](https://okdata.online/zh/apis/wechat_channels/videos/comments/list/) `wechat_channels.list.video_comments`：$0.022/次 · 每页约 25 条评论

## 更多微信视频号内容

- [微信视频号 API](https://okdata.online/zh/apis/wechat_channels/)
- [怎么批量导出视频号视频的评论和回复](https://okdata.online/zh/guides/wechat-channels-video-comments/)
- [怎么拉取一个视频号账号发布的全部视频](https://okdata.online/zh/guides/wechat-channels-user-videos/)
- [抖音、小红书、视频号的数据有没有一个 API 能统一拿到？](https://okdata.online/zh/answers/douyin-xiaohongshu-wechat-channels-one-api/)
- [视频号账号 ID（v2_…@finder）是什么，为什么 sph 开头的视频号 ID 用不了？](https://okdata.online/zh/answers/wechat-channels-finder-id/)
- [视频号点赞过了 10 万就分不出高低，怎么比哪条视频更火？](https://okdata.online/zh/answers/wechat-channels-likes-100k-cap/)
- [怎么导出一个视频号博主的全部作品？](https://okdata.online/zh/answers/wechat-channels-export-account-videos/)
- [视频号视频的评论怎么批量导出？](https://okdata.online/zh/answers/wechat-channels-export-comments/)
- [视频号视频怎么按关键词搜索，拿到播放、点赞和评论数？](https://okdata.online/zh/answers/wechat-channels-video-search-likes-comments/)
- [国内社交媒体数据 API 怎么选（2026）：同一个词，九个平台实测](https://okdata.online/zh/compare/chinese-social-media-data-apis/)
- [评论接口](https://okdata.online/zh/roles/posts-comments-list/)
- [账号作品列表接口](https://okdata.online/zh/roles/accounts-posts-list/)
- [内容详情接口](https://okdata.online/zh/roles/posts-get/)
- [内容搜索接口](https://okdata.online/zh/roles/posts-search/)

## 资料来源

- [微信开放文档：视频号介绍与接口目录](https://developers.weixin.qq.com/doc/channels/) (读取于 2026-11-12)
- [微信开放文档：小程序打开视频号视频](https://developers.weixin.qq.com/miniprogram/dev/framework/open-ability/channels-activity.html) (读取于 2026-11-12)
