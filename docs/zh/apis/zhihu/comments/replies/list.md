# 知乎评论回复 API

> 按一级评论 ID 和它所在的回答、文章或问题（post_id）取知乎评论下的回复，每页 20 条：内容、时间、回复者、点赞数和 IP 属地；post_id 是回答、文章或问题，parent_id 是这条评论。

网页版：https://okdata.online/zh/apis/zhihu/comments/replies/list/

- **接口**：`GET /v1/zhihu/list/comment_replies`
- **ID**：`zhihu.list.comment_replies`
- **价格**：$0.0025/次 · 每页约 20 条评论
- **返回**：一页约 20 条评论（`data.items`，Comment 对象）
- **状态**：预览
- **适合**：口碑分析

## 价格

每次调用 $0.0025，返回一页，约 20 条评论。抓 1,000 条评论大约要 50 次调用，合计 $0.125。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | 一级评论 ID（一串数字），来自 zhihu.list.answer_comments、zhihu.list.article_comments 或 zhihu.list.question_comments。（例：`10170561243`） |
| `post_id` | string | 是 |  | 评论所在位置：回答链接（zhihu.com/question/…/answer/…）、文章链接（zhuanlan.zhihu.com/p/…）或问题链接（zhihu.com/question/…），也可以填回答 ID。（例：`https://www.zhihu.com/answer/2509154330`） |
| `cursor` | string | 否 |  | 上一次返回的 page.next_cursor，原样传回。每翻一页都是一次单独的调用。 |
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
curl -G "https://api.okdata.online/v1/zhihu/list/comment_replies" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=10170561243' \
  --data-urlencode 'post_id=https://www.zhihu.com/answer/2509154330'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/zhihu/list/comment_replies",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "10170561243", "post_id": "https://www.zhihu.com/answer/2509154330"},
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
const url = new URL('https://api.okdata.online/v1/zhihu/list/comment_replies');
url.searchParams.set('id', "10170561243");
url.searchParams.set('post_id', "https://www.zhihu.com/answer/2509154330");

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
    "capability": "zhihu.list.comment_replies",
    "id": "10170561243",
    "post_id": "https://www.zhihu.com/answer/2509154330"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「知乎评论回复」读前两页评论，总结大家夸什么、吐槽什么。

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
        "text": "这个帐篷收起来好小，求链接",
        "published_at": "2026-11-02T11:04:00Z",
        "author": {
          "id": "b32409944256dfd62a963434fcda6aa9",
          "username": "qingzhuang-tubu",
          "name": "轻装徒步",
          "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
          "followers": 15700,
          "verified": true
        },
        "likes": 214,
        "replies": 9,
        "ip_location": "浙江"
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
    "capability": "zhihu.list.comment_replies",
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

### 知乎评论回复接口多少钱？

每次调用 $0.0025，返回一页，约 20 条评论。抓 1,000 条评论大约要 50 次调用，合计 $0.125。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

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
- [知乎问题回答](https://okdata.online/zh/apis/zhihu/questions/answers/list/)：$0.0025/次 · 每页约 20 条帖子
- [知乎问题详情](https://okdata.online/zh/apis/zhihu/questions/get/)：$0.0025/次
- [知乎相关问题](https://okdata.online/zh/apis/zhihu/questions/related/list/)：$0.0025/次 · 每页约 5 条帖子
- [知乎回答详情](https://okdata.online/zh/apis/zhihu/answers/get/)：$0.0025/次
- [知乎回答评论](https://okdata.online/zh/apis/zhihu/answers/comments/list/)：$0.0025/次 · 每页约 10 条评论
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
