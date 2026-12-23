# 知乎问题回答 API

> 按问题 ID 或链接取问题下的回答，每页 20 条，按知乎自己的顺序：标题（即问题）、全文、作者和粉丝数、赞同、评论、收藏和发布时间。用 cursor 往下翻能取全部回答。这个接口的 cursor 只有 10 分钟有效（不是一天），要一口气翻完。

网页版：https://okdata.online/zh/apis/zhihu/questions/answers/list/

- **接口**：`GET /v1/zhihu/list/question_answers`
- **ID**：`zhihu.list.question_answers`
- **价格**：$0.0025/次 · 每页约 20 条帖子
- **返回**：一页约 20 条帖子（`data.items`，Post 对象）
- **状态**：预览
- **适合**：口碑分析、内容调研

## 价格

每次调用 $0.0025，返回一页，约 20 条帖子。抓 1,000 条帖子大约要 50 次调用，合计 $0.125。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 否 |  | 问题 ID（一串数字）：zhihu.com/question/ 后面的数字。id 和 url 二选一。（例：`55043447`） |
| `url` | string | 否 |  | 问题链接（问题下某条回答的链接也行）：zhihu.com/question/…。（例：`https://www.zhihu.com/question/55043447`） |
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
curl -G "https://api.okdata.online/v1/zhihu/list/question_answers" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=55043447'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/zhihu/list/question_answers",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "55043447"},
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
const url = new URL('https://api.okdata.online/v1/zhihu/list/question_answers');
url.searchParams.set('id', "55043447");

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
    "capability": "zhihu.list.question_answers",
    "id": "55043447"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「知乎问题回答」找出点赞最多的五条内容，附链接。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "3283784039",
        "url": "https://www.zhihu.com/question/568657112/answer/3283784039",
        "type": "text",
        "title": "预算 3000 元左右，有哪些不错的露营装备推荐？",
        "text": "先说结论：帐篷和睡袋别省，其他都可以慢慢换。",
        "lang": "zh",
        "published_at": "2026-11-02T09:30:00Z",
        "author": {
          "id": "b32409944256dfd62a963434fcda6aa9",
          "username": "qingzhuang-tubu",
          "name": "轻装徒步",
          "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
          "followers": 15700,
          "verified": true
        },
        "metrics": {
          "views": null,
          "likes": 48200,
          "comments": 1312,
          "shares": null,
          "favorites": 9650,
          "reposts": null
        },
        "images": null,
        "hashtags": null
      }
    ]
  },
  "page": {
    "next_cursor": "c1.k3Vq9TzR0bYw2LmXe8NdPa",
    "cursor_expires_at": "2026-11-11T08:10:00Z",
    "has_more": true,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "zhihu.list.question_answers",
    "result_status": "complete",
    "billing": {
      "amount": "0.0025",
      "currency": "USD",
      "balance_after": "9.9975"
    },
    "unavailable": {
      "metrics.views": "platform",
      "metrics.shares": "platform",
      "metrics.reposts": "platform"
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

### 知乎问题回答接口多少钱？

每次调用 $0.0025，返回一页，约 20 条帖子。抓 1,000 条帖子大约要 50 次调用，合计 $0.125。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.0025 的调用。

### 需要知乎账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是知乎上的公开数据，不会用到你自己的知乎账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 知乎不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 知乎的其他接口

- [知乎内容搜索](https://okdata.online/zh/apis/zhihu/posts/search/)：$0.0025/次 · 每页约 20 条帖子
- [知乎问题详情](https://okdata.online/zh/apis/zhihu/questions/get/)：$0.0025/次
- [知乎相关问题](https://okdata.online/zh/apis/zhihu/questions/related/list/)：$0.0025/次 · 每页约 5 条帖子
- [知乎回答详情](https://okdata.online/zh/apis/zhihu/answers/get/)：$0.0025/次
- [知乎回答评论](https://okdata.online/zh/apis/zhihu/answers/comments/list/)：$0.0025/次 · 每页约 10 条评论
- [知乎评论回复](https://okdata.online/zh/apis/zhihu/comments/replies/list/)：$0.0025/次 · 每页约 20 条评论
- [知乎文章详情](https://okdata.online/zh/apis/zhihu/articles/get/)：$0.0025/次
- [知乎专栏文章列表](https://okdata.online/zh/apis/zhihu/columns/articles/list/)：$0.0025/次 · 每页约 20 篇文章
- [知乎想法详情](https://okdata.online/zh/apis/zhihu/pins/get/)：$0.0025/次
- [知乎热榜](https://okdata.online/zh/apis/zhihu/trends/list/)：$0.0025/次 · 每页约 30 条榜单
- [知乎用户资料](https://okdata.online/zh/apis/zhihu/users/get/)：$0.0025/次
- [知乎用户搜索](https://okdata.online/zh/apis/zhihu/users/search/)：$0.0025/次 · 每页约 20 个账号
- [知乎用户回答](https://okdata.online/zh/apis/zhihu/users/answers/list/)：$0.0025/次 · 每页约 20 条帖子
- [知乎用户文章](https://okdata.online/zh/apis/zhihu/users/articles/list/)：$0.0025/次 · 每页约 20 篇文章
- [知乎用户想法](https://okdata.online/zh/apis/zhihu/users/pins/list/)：$0.0025/次 · 每页约 20 条帖子
- [知乎话题搜索](https://okdata.online/zh/apis/zhihu/topics/search/)：$0.0025/次 · 每页约 20 条结果
- [知乎搜索联想词](https://okdata.online/zh/apis/zhihu/keywords/related/)：$0.022/次 · 每页约 10 条结果
- [知乎用户提问](https://okdata.online/zh/apis/zhihu/users/questions/list/)：$0.06/次 · 每页约 20 条帖子
- [知乎用户专栏](https://okdata.online/zh/apis/zhihu/users/columns/list/)：$0.06/次 · 每页约 20 条结果
- [知乎用户收藏夹](https://okdata.online/zh/apis/zhihu/users/collections/list/)：$0.06/次 · 每页约 20 条结果
- [知乎收藏夹内容](https://okdata.online/zh/apis/zhihu/collections/items/list/)：$0.06/次 · 每页约 20 条帖子
- [知乎专栏搜索](https://okdata.online/zh/apis/zhihu/columns/search/)：$0.0025/次 · 每页约 20 条结果
- [知乎想法评论](https://okdata.online/zh/apis/zhihu/pins/comments/list/)：$0.0025/次 · 每页约 20 条评论
- [知乎问题评论](https://okdata.online/zh/apis/zhihu/questions/comments/list/)：$0.0025/次 · 每页约 10 条评论
- [知乎文章评论](https://okdata.online/zh/apis/zhihu/articles/comments/list/)：$0.0025/次 · 每页约 20 条评论
- [知乎直答 AI 回答](https://okdata.online/zh/apis/zhihu/ai_answers/get/)：$0.012/次
- [知乎视频搜索](https://okdata.online/zh/apis/zhihu/videos/search/)：$0.0025/次 · 每页约 20 条视频
- [知乎论文搜索](https://okdata.online/zh/apis/zhihu/papers/search/)：$0.0025/次 · 每页约 20 条帖子
- [知乎电子书搜索](https://okdata.online/zh/apis/zhihu/ebooks/search/)：$0.0025/次 · 每页约 20 条帖子
- [知乎盐选内容搜索](https://okdata.online/zh/apis/zhihu/paid_stories/search/)：$0.0025/次 · 每页约 20 条帖子
- [知乎文章的推荐阅读](https://okdata.online/zh/apis/zhihu/articles/related/)：$0.0025/次 · 每页约 12 篇文章
- [知乎搜索发现](https://okdata.online/zh/apis/zhihu/search_discoveries/list/)：$0.0025/次 · 每页约 12 条榜单
- [知乎用户被收录的文章](https://okdata.online/zh/apis/zhihu/users/included_articles/list/)：$0.0025/次 · 每页约 20 条帖子
- [知乎首页推荐](https://okdata.online/zh/apis/zhihu/home/posts/list/)：$0.0025/次 · 每页约 6 条帖子
- [知乎热搜（带热度）](https://okdata.online/zh/apis/zhihu/hot_searches/list/)：$0.022/次 · 每页约 30 条榜单
