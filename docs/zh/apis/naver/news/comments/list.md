# Naver 新闻评论 API

> Naver 新闻某篇文章下最多 50 条评论，默认按点赞最多排：正文、Naver 打码后的评论者名称（author.name）、点赞、踩（ext.dislikes）、回复数和时间，以及文章共有多少条评论（ext.total）。

网页版：https://okdata.online/zh/apis/naver/news/comments/list/

- **接口**：`GET /v1/naver/list/news_comments`
- **ID**：`naver.list.news_comments`
- **价格**：$0.0025/次 · 每页约 50 条评论
- **返回**：一页约 50 条评论（`data.items`，Comment 对象）
- **状态**：预览
- **适合**：口碑分析

## 价格

每次调用 $0.0025，返回一页，约 50 条评论。抓 1,000 条评论大约要 20 次调用，合计 $0.05。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `url` | string | 是 |  | 文章的 Naver 新闻链接：https://n.news.naver.com/mnews/article/<媒体>/<文章>。（例：`https://n.news.naver.com/mnews/article/009/0005781306`） |
| `sort` | string: top / newest / oldest / most_replied | 否 | `top` | 点赞最多（默认）、最新、最早或回复最多。 |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Comment](https://okdata.online/zh/docs/objects/comment/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 评论 ID。 |
| `post_id` | string | 所属内容的 ID。 |
| `parent_id` | string \| null | 回复的上级评论；一级评论为 null。 |
| `text` | string | 评论内容。 |
| `published_at` | string | 发布时间，ISO 8601，UTC。 |
| `author` | AccountRef | 评论者。 |
| `likes` | integer \| null | 评论点赞数。 |
| `replies` | integer \| null | 回复数。 |
| `ip_location` | string \| null | 平台显示的 IP 属地（有的话）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/naver/list/news_comments" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://n.news.naver.com/mnews/article/009/0005781306'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/naver/list/news_comments",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://n.news.naver.com/mnews/article/009/0005781306"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["likes"], row["text"])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/naver/list/news_comments');
url.searchParams.set('url', "https://n.news.naver.com/mnews/article/009/0005781306");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.likes, row.text);
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "naver.list.news_comments",
    "url": "https://n.news.naver.com/mnews/article/009/0005781306"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Naver 新闻评论」读前两页评论，总结大家夸什么、吐槽什么。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "7302000000000000001",
        "post_id": "7301234567890123456",
        "parent_id": null,
        "text": "좋은 정보 감사합니다!",
        "published_at": "2026-11-02T11:04:00Z",
        "author": {
          "id": "trailkit",
          "username": "trailkit",
          "name": "트레일킷",
          "avatar_url": null,
          "followers": null,
          "verified": null
        },
        "likes": 214,
        "replies": 9,
        "ip_location": null
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "naver.list.news_comments",
    "result_status": "complete",
    "billing": {
      "amount": "0.0025",
      "currency": "USD",
      "balance_after": "9.9975"
    },
    "unavailable": {},
    "cached": false,
    "replayed": false,
    "fetched_at": "2026-11-11T08:00:00Z"
  }
}
```

## 错误

所有错误同一种结构：code、request_id、message 和 message_zh（每个 code 一句固定的话）、charged、retry、retry_after_seconds、param 和 docs_url，具体问题写在 problems 里。请求到了平台的调用出错（查不到、平台失败或超时）时，按这个接口的价格计一次费，charged 为 true，并给出 amount；参数错误这类还没请求到平台的错误不扣费。只有 settlement_unknown 的扣费结果要查询后才知道。完整列表：https://okdata.online/zh/docs/errors/

## 常见问题

### Naver 新闻评论接口多少钱？

每次调用 $0.0025，返回一页，约 50 条评论。抓 1,000 条评论大约要 20 次调用，合计 $0.05。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.0025 的调用。

### 需要Naver账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Naver上的公开数据，不会用到你自己的Naver账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Naver不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Naver的其他接口

- [Naver 博客搜索](https://okdata.online/zh/apis/naver/posts/search/)：$0.0035/次 · 每页约 10 条帖子
- [Naver 博客文章详情](https://okdata.online/zh/apis/naver/posts/get/)：$0.0035/次
- [Naver 博客评论](https://okdata.online/zh/apis/naver/posts/comments/list/)：$0.06/次 · 每页约 20 条评论
- [Naver 博客的文章](https://okdata.online/zh/apis/naver/blogs/posts/list/)：$0.095/次 · 每页约 20 条帖子
- [Naver 新闻分版块](https://okdata.online/zh/apis/naver/news/section/list/)：$0.022/次 · 每页约 30 条结果
- [Naver 新闻阅读排行](https://okdata.online/zh/apis/naver/news/trending/)：$0.045/次 · 每页约 50 条结果
- [Naver 知识iN 问答搜索](https://okdata.online/zh/apis/naver/questions/search/)：$0.009/次 · 每页约 10 条帖子
- [Naver 搜索联想词](https://okdata.online/zh/apis/naver/suggestions/list/)：$0.0035/次 · 每页约 10 条榜单
- [Naver 地点评价](https://okdata.online/zh/apis/naver/places/reviews/list/)：$0.0035/次 · 每页约 50 条评价
