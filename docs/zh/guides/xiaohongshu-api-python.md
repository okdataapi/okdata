网页版：https://okdata.online/zh/guides/xiaohongshu-api-python/

# 小红书 API Python 教程：笔记、博主和评论（2026）

> 用 Python 读小红书公开数据：笔记搜索、笔记详情、博主信息、博主笔记列表和评论，附带翻页、重试和跑一遍的花费。

小红书官方开放平台是给店铺用的，不能读公开笔记，所以这篇教程用 requests 直接调 okdata 的五个接口：小红书笔记搜索、笔记详情、博主信息、博主笔记列表和笔记评论。示例一共 5 次调用，花费 $0.192；请求到了平台的调用，返回为空、查不到或出错也照常计费。

更新于 2026-11-12

小红书有没有官方 API 能干这件事？小红书确实有开放平台，但那是电商开放平台：一类是店铺授权后使用的工具型应用（ERP、打单、上货、进销存），一类是店铺给自己系统做对接的自用型应用。蒲公英和广告工具服务的是投放自己项目的广告主。这些渠道都没有提供“搜索所有人的笔记”或“读别人笔记下的评论”的接口，每个渠道具体能做什么，见[小红书有没有官方 API](https://okdata.online/zh/answers/xiaohongshu-official-api/)。

另一个坎是 token。小红书自己的网页接口会给展示出来的每篇笔记附一个 `xsec_token`，打开笔记时会校验它，所以脚本手里只有笔记 ID 时经常被拒。原理见 [xsec_token 那篇问答](https://okdata.online/zh/answers/xiaohongshu-xsec-token/)。用下面这些接口，只传 ID 或链接，不用管 token、Cookie 和签名。

最后你会得到一个能复用的 Python 小客户端：一个负责报错和重试的函数、一个带页数上限的翻页器、五个接口，以及一份 JSON 报告。

## 分步操作

### 第一步：准备环境

需要 Python 3.9 以上、`requests`，以及放在环境变量里的 key。没有 SDK 要装。

```bash
pip install requests
export OKDATA_API_KEY=okd_...
```

每次调用都是对 `https://api.okdata.online` 加接口路径发 GET 请求，key 放在 Bearer 头里。成功时 `"code"` 为 `"ok"`，数据在 `data` 里（列表接口是 `data.items` 加 `page`，单个对象是 `data.item`）。出错时返回 `code`、`message`、`request_id` 和 `retry` 提示：`yes` 表示稍后可以重试，有 `retry_after_seconds` 就按它等。

### 第二步：搜索笔记

[小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/)接收 `query`、`sort`（`general`、`latest` 或 `popular`）和 `type`（`all`、`video` 或 `image`）。一次调用返回约 20 篇笔记，每次 $0.045，每篇有 `id`、`title`、`text` 的开头部分、`author`、`published_at`、`hashtags` 和 `metrics`（点赞、收藏、评论、分享）。

```bash
curl -G "https://api.okdata.online/v1/xiaohongshu/search/notes" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=防晒霜' \
  --data-urlencode 'sort=popular'
```

### 第三步：拉一篇笔记的全文

[小红书笔记详情](https://okdata.online/zh/apis/xiaohongshu/notes/get/)接收 `id`（24 位十六进制）或 `url`（笔记链接或 xhslink 分享链接），返回全文、全部图片（视频笔记只给封面）、话题和最新数据，每次 $0.045。加 `view=full` 时，`ext.xsec_token` 里是小红书给这篇笔记附的 token，想拼一个能在浏览器里打开的链接时用得上。

```bash
curl -G "https://api.okdata.online/v1/xiaohongshu/get/note" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://www.xiaohongshu.com/explore/672a4f1d000000001b03c58e'
```

### 第四步：作者的主页信息

[小红书博主信息](https://okdata.online/zh/apis/xiaohongshu/users/get/)的 `id` 传用户 ID（就是笔记的 `author.id`），或者 `url` 传主页链接，每次 $0.022。返回 `followers`、`following`、`posts`（笔记数）、`likes`（获赞与收藏，和主页上的口径一致）、`bio`、`verified`，以及小红书号 `username`。加 `view=full` 时，`ext.ip_location` 是主页上显示的属地。

### 第五步：作者的笔记列表

[小红书博主笔记列表](https://okdata.online/zh/apis/xiaohongshu/users/notes/list/)必须传用户 ID 作为 `id`，一次返回约 20 篇，从新到旧，每次 $0.035。这里每篇笔记的 `author` 只有 ID，因为查的就是这个账号。

### 第六步：笔记下的评论

[小红书笔记评论](https://okdata.online/zh/apis/xiaohongshu/notes/comments/list/)必须传笔记 `id`，一次返回约 10 条一级评论，每次 $0.045，每条有 `text`、`author`、`likes`、`replies`、`published_at` 和 `ip_location`。

```bash
curl -G "https://api.okdata.online/v1/xiaohongshu/list/note_comments" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=672a4f1d000000001b03c58e'
```

### 第七步：完整脚本

脚本跑的就是上面的示例，结果写进 `xhs_report.json`。`call` 对同一个请求的多次重试沿用同一个 `Idempotency-Key`。限流那次不扣费；平台出错后的重试算新调用，会再计费一次。`pages` 给每个列表设了页数上限，也就等于给花费设了上限。

```python
import json
import os
import time
import uuid
import requests

API = "https://api.okdata.online"
SESSION = requests.Session()
SESSION.headers["Authorization"] = f"Bearer {os.environ['OKDATA_API_KEY']}"
COMMENT_PAGES = 1   # 每页一次调用
AUTHOR_PAGES = 1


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


found = call("/v1/xiaohongshu/search/notes", query="防晒霜", sort="popular")["data"]["items"]
if not found:
    raise SystemExit("no notes for that query")
top = max(found, key=lambda n: n["metrics"]["likes"] or 0)

note = call("/v1/xiaohongshu/get/note", id=top["id"])["data"]["item"]
author = call("/v1/xiaohongshu/get/user", id=note["author"]["id"])["data"]["item"]
recent = list(pages("/v1/xiaohongshu/list/user_notes", AUTHOR_PAGES, id=author["id"]))
comments = list(pages("/v1/xiaohongshu/list/note_comments", COMMENT_PAGES, id=note["id"]))

report = {
    "note": {"id": note["id"], "title": note["title"], "text": note["text"], "images": note["images"],
             "likes": note["metrics"]["likes"], "saves": note["metrics"]["favorites"],
             "comments": note["metrics"]["comments"], "published_at": note["published_at"]},
    "author": {"id": author["id"], "name": author["name"], "followers": author["followers"],
               "notes": author["posts"], "likes_and_saves": author["likes"]},
    "recent_notes": [{"id": n["id"], "title": n["title"], "published_at": n["published_at"],
                      "likes": n["metrics"]["likes"]} for n in recent],
    "comments": [{"text": c["text"], "likes": c["likes"], "replies": c["replies"],
                  "ip_location": c["ip_location"]} for c in comments],
}
with open("xhs_report.json", "w", encoding="utf-8") as f:
    json.dump(report, f, ensure_ascii=False, indent=2)
```

要扩大规模，就调高上限、多循环几篇笔记。20 篇笔记拉全文、每篇读 3 页评论，是 $3.60。

## 注意事项

- **没有浏览量。** 小红书公开笔记不显示浏览数，所以 `metrics.views` 为 null，`meta.unavailable` 里的原因是 `platform`。排序时看收藏（`favorites`）和评论数。
- **一个人有两种 ID。** 账号类接口要的是用户 ID（24 位十六进制），大家互相分享的是 `username` 里的小红书号。主页链接和分享链接都可以当 `url` 传。
- **删掉或私密的也计费。** 已经不存在的笔记或账号返回 `not_found`，照常计费。脚本会抛出带这个 code 的 `ApiError`，批量跑时捕获后跳过即可。
- **评论数对不上。** 笔记上的评论数包含楼中楼回复，评论接口列的是一级评论，每条附带回复数。
- **时间是 UTC。** 所有 `published_at` 都是 UTC 的 ISO 8601 格式。
- **不读的字段可以不要。** `fields=id,title,metrics.likes` 只保留这几个字段，`view=compact` 每个对象返回更少字段。两者都不影响价格，但交给模型读时返回更短。

要按关键词批量导出评论，看分步教程[按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)，从一次搜索直接到 CSV。搜索量大时怎么算钱，见[小红书笔记搜索 API 多少钱](https://okdata.online/zh/answers/xiaohongshu-note-search-api-price/)。

## 示例花费

搜一次“防晒霜”，拉点赞最多那篇笔记的全文、作者信息和最新笔记，再读这篇笔记下第一页评论

| 接口 | 调用次数 | 单价 | 小计 |
|---|---|---|---|
| [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) | 1 | $0.045 | $0.045 |
| [小红书笔记详情](https://okdata.online/zh/apis/xiaohongshu/notes/get/) | 1 | $0.045 | $0.045 |
| [小红书博主信息](https://okdata.online/zh/apis/xiaohongshu/users/get/) | 1 | $0.022 | $0.022 |
| [小红书博主笔记列表](https://okdata.online/zh/apis/xiaohongshu/users/notes/list/) | 1 | $0.035 | $0.035 |
| [小红书笔记评论](https://okdata.online/zh/apis/xiaohongshu/notes/comments/list/) | 1 | $0.045 | $0.045 |
| 合计 | 5 |  | $0.192 |

按本页生成时的价格计算。请求到了平台的调用，返回为空或出错也照常计费。

## 在你的 AI 里用（MCP）

先接好 MCP 服务，然后直接说你要什么。智能体会自己找到这些接口、看清价格，再用你的余额调用。

可以这样说：在小红书按最热搜“防晒霜”，打开点赞最多的那篇笔记看全文，查一下作者的主页信息和最近发的笔记，再读这篇笔记下第一页评论，告诉我评论区大家在问什么。

```json
{
  "endpoint": "xiaohongshu.notes.search",
  "params": {
    "query": "防晒霜 推荐"
  },
  "idempotency_key": "<新的 UUID>"
}
```

MCP：`https://api.okdata.online/mcp`

## 本指南用到的接口

- [小红书笔记搜索](https://okdata.online/zh/apis/xiaohongshu/notes/search/) `xiaohongshu.search.notes`：$0.045/次 · 每页约 20 篇笔记
- [小红书笔记详情](https://okdata.online/zh/apis/xiaohongshu/notes/get/) `xiaohongshu.get.note`：$0.045/次
- [小红书博主信息](https://okdata.online/zh/apis/xiaohongshu/users/get/) `xiaohongshu.get.user`：$0.022/次
- [小红书博主笔记列表](https://okdata.online/zh/apis/xiaohongshu/users/notes/list/) `xiaohongshu.list.user_notes`：$0.035/次 · 每页约 20 篇笔记
- [小红书笔记评论](https://okdata.online/zh/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.list.note_comments`：$0.045/次 · 每页约 10 条评论

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [小红书笔记搜索 API 多少钱？笔记和评论每 1,000 条怎么算](https://okdata.online/zh/answers/xiaohongshu-note-search-api-price/)
- [有没有不用扫码登录的小红书 MCP？](https://okdata.online/zh/answers/xiaohongshu-mcp-qr-login-expires/)
- [留学选校：怎么批量看小红书和知乎上学生怎么聊一所海外大学？](https://okdata.online/zh/answers/chinese-students-university-xiaohongshu-zhihu/)
- [海外景区和酒店怎么看中国游客在小红书上发了什么？](https://okdata.online/zh/answers/chinese-travelers-xiaohongshu-posts/)
- [小红书有没有官方 API 可以搜笔记、读评论？](https://okdata.online/zh/answers/xiaohongshu-official-api/)
- [小红书开放平台有哪些接口？谁能申请？保证金和限流是多少？](https://okdata.online/zh/answers/xiaohongshu-open-platform-api/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

- [小红书电商开放平台](https://open.xiaohongshu.com/) (读取于 2026-11-12)
