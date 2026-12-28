# Facebook 小组帖子 API

> Facebook 公开小组里的帖子，每页几条，按最新或热门：正文、图片或视频、各类回应数、评论数、播放数和时间。不含发帖人：小组成员是普通个人。

网页版：https://okdata.online/zh/apis/facebook/groups/posts/list/

- **接口**：`GET /v1/facebook/list/group_posts`
- **ID**：`facebook.list.group_posts`
- **价格**：$0.005/次 · 每页约 5 条帖子
- **返回**：一页约 5 条帖子（`data.items`，Post 对象）
- **状态**：预览
- **适合**：口碑分析、内容调研

## 价格

每次调用 $0.005，返回一页，约 5 条帖子。抓 1,000 条帖子大约要 200 次调用，合计 $1.00。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 否 |  | 小组编号或名称，即 facebook.com/groups/<id> 里那一段。id 和 url 二选一。（例：`1270525996445602`） |
| `url` | string | 否 |  | 分享链接或网页地址，会从中解析出 ID。（例：`https://www.facebook.com/groups/1270525996445602/`） |
| `sort` | string: latest / top | 否 | `latest` | 最新（默认）或热门。 |
| `cursor` | string | 否 |  | 上一次返回的 page.next_cursor，原样传回。每翻一页都是一次单独的调用。 |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

id 和 url 给一个就行。 
cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Post](https://okdata.online/zh/docs/objects/post/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 内容在平台上的 ID。 |
| `url` | string | 内容链接。 |
| `type` | string | 内容类型。 |
| `title` | string \| null | 标题（视频、笔记、文章才有）。 |
| `text` | string | 文案、正文或简介，纯文本；文章为 Markdown。 |
| `lang` | string \| null | 语言代码，平台给出或检测得到。 |
| `published_at` | string \| null | 发布时间，ISO 8601，UTC；只有平台不给时间（wechat_mp.articles.metrics、wechat_channels.videos.metrics、youtube.channels.videos.list 取 Shorts 时）或某次回答里缺了时间（youtube.videos.get 偶尔会）时为 null，并列在 meta.unavailable 里。不会是空字符串。 |
| `author` | AccountRef | 发布者。 |
| `metrics` | Metrics | 抓取时的数据；平台不公开的为 null。 |
| `images` | string[] \| null | 图文内容的图片地址。 |
| `hashtags` | string[] \| null | 话题标签，不带 #。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/facebook/list/group_posts" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=1270525996445602'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/facebook/list/group_posts",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "1270525996445602"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["id"], row["metrics"]["likes"], row["text"][:60])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/facebook/list/group_posts');
url.searchParams.set('id', "1270525996445602");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.id, row.metrics.likes, row.text.slice(0, 60));
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "facebook.list.group_posts",
    "id": "1270525996445602"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Facebook 小组帖子」找出点赞最多的五条内容，附链接。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "1027384756123456",
        "url": "https://www.facebook.com/trailkit/posts/1027384756123456",
        "type": "image",
        "title": null,
        "text": "Two nights, one backpack. Full list in the comments.",
        "lang": "en",
        "published_at": "2026-11-02T09:30:00Z",
        "author": {
          "id": "100064812345678",
          "username": "trailkit",
          "name": "Trail Kit",
          "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
          "followers": 182300,
          "verified": true
        },
        "metrics": {
          "views": 1250000,
          "likes": 48200,
          "comments": 1312,
          "shares": 2210,
          "favorites": null,
          "reposts": 640
        },
        "images": [
          "https://scontent.example.com/fb/1.jpg"
        ],
        "hashtags": null
      }
    ]
  },
  "page": {
    "next_cursor": "c1.k3Vq9TzR0bYw2LmXe8NdPa",
    "cursor_expires_at": "2026-11-12T08:00:00Z",
    "has_more": true,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "facebook.list.group_posts",
    "result_status": "complete",
    "billing": {
      "amount": "0.005",
      "currency": "USD",
      "balance_after": "9.995"
    },
    "unavailable": {
      "metrics.favorites": "platform"
    },
    "cached": false,
    "replayed": false,
    "fetched_at": "2026-11-11T08:00:00Z"
  }
}
```

## 错误

所有错误同一种结构：code、request_id、message 和 message_zh（每个 code 一句固定的话）、charged、retry、retry_after_seconds、param 和 docs_url，具体问题写在 problems 里。请求到了平台的调用出错（查不到、平台失败或超时）时，按这个接口的价格计一次费，charged 为 true，并给出 amount；参数错误这类还没请求到平台的错误不扣费。只有 settlement_unknown 的扣费结果要查询后才知道。完整列表：https://okdata.online/zh/docs/errors/

## 常见问题

### Facebook 小组帖子接口多少钱？

每次调用 $0.005，返回一页，约 5 条帖子。抓 1,000 条帖子大约要 200 次调用，合计 $1.00。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.005 的调用。

### 需要Facebook账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Facebook上的公开数据，不会用到你自己的Facebook账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Facebook不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Facebook的其他接口

- [Facebook 帖子搜索](https://okdata.online/zh/apis/facebook/posts/search/)：$0.075/次 · 每页约 10 条帖子
- [Facebook 主页 ID 查询](https://okdata.online/zh/apis/facebook/pages/get/)：$0.075/次
- [Facebook 主页帖子](https://okdata.online/zh/apis/facebook/pages/posts/list/)：$0.075/次 · 每页约 3 条帖子
- [Facebook 帖子评论](https://okdata.online/zh/apis/facebook/posts/comments/list/)：$0.075/次 · 每页约 10 条评论
- [Facebook 视频字幕](https://okdata.online/zh/apis/facebook/videos/transcript/get/)：$0.005/次
- [Facebook 主页 Reels](https://okdata.online/zh/apis/facebook/pages/reels/list/)：$0.005/次 · 每页约 10 条帖子
- [Facebook 帖子详情](https://okdata.online/zh/apis/facebook/posts/get/)：$0.005/次
- [Facebook 公共主页搜索](https://okdata.online/zh/apis/facebook/pages/search/)：$0.0035/次 · 每页约 10 个账号
- [Facebook Marketplace 商品搜索](https://okdata.online/zh/apis/facebook/marketplace/items/search/)：$0.0035/次 · 每页约 20 个商品
- [Facebook Marketplace 商品详情](https://okdata.online/zh/apis/facebook/marketplace/items/get/)：$0.0025/次
- [Facebook 活动详情](https://okdata.online/zh/apis/facebook/events/get/)：$0.0025/次
- [Facebook 活动搜索](https://okdata.online/zh/apis/facebook/events/search/)：$0.0025/次 · 每页约 10 条结果
- [Facebook 主页活动](https://okdata.online/zh/apis/facebook/pages/events/list/)：$0.0025/次 · 每页约 8 条结果
- [Facebook 主页评价](https://okdata.online/zh/apis/facebook/pages/reviews/list/)：$0.0035/次 · 每页约 20 条评价
- [Facebook Answers 问答页](https://okdata.online/zh/apis/facebook/answers/get/)：$0.005/次
- [Facebook 主页视频](https://okdata.online/zh/apis/facebook/pages/videos/list/)：$0.005/次 · 每页约 10 条视频
