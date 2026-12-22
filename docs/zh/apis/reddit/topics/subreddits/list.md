# Reddit 分类下的社区 API

> 把 Reddit 探索页某个分类下列出的社区当作账号返回，按 Reddit 的顺序：名称、简介、图标和每周访客数（ext.weekly_visitors）。most_visited 给出全站访问最多的社区。

网页版：https://okdata.online/zh/apis/reddit/topics/subreddits/list/

- **接口**：`GET /v1/reddit/list/topic_subreddits`
- **ID**：`reddit.list.topic_subreddits`
- **价格**：$0.0025/次 · 每页约 100 个账号
- **返回**：一页约 100 个账号（`data.items`，Account 对象）
- **状态**：预览
- **适合**：热点研究、找博主

## 价格

每次调用 $0.0025，返回一页，约 100 个账号。抓 1,000 个账号大约要 10 次调用，合计 $0.025。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | 分类 ID：reddit.topics.list 里分类的 id（如 tx1_29m4k39），或 most_visited。（例：`most_visited`） |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Account](https://okdata.online/zh/docs/objects/account/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 账号在平台上的 ID。 |
| `url` | string | 主页链接。 |
| `username` | string \| null | 用户名（平台有的话）。 |
| `name` | string | 昵称。 |
| `bio` | string \| null | 简介。 |
| `avatar_url` | string \| null | 头像图片地址。 |
| `verified` | boolean \| null | 平台是否显示认证标识。 |
| `followers` | integer \| null | 粉丝数。 |
| `following` | integer \| null | 关注数。 |
| `posts` | integer \| null | 发布的作品、笔记或文章数。 |
| `likes` | integer \| null | 累计获赞（平台展示的话）。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/reddit/list/topic_subreddits" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=most_visited'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/reddit/list/topic_subreddits",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "most_visited"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["name"], row["followers"])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/reddit/list/topic_subreddits');
url.searchParams.set('id', "most_visited");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.name, row.followers);
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "reddit.list.topic_subreddits",
    "id": "most_visited"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Reddit 分类下的社区」查这个账号的粉丝数，说说它主要发什么。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "t2_1dkvvygb",
        "url": "https://www.reddit.com/user/trailkit/",
        "username": "trailkit",
        "name": "Trail Kit",
        "bio": "Light packs, long walks.",
        "avatar_url": "https://cdn.example.com/avatar/trailkit.jpg",
        "verified": true,
        "followers": 182300,
        "following": 312,
        "posts": 486,
        "likes": null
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
    "capability": "reddit.list.topic_subreddits",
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

### Reddit 分类下的社区接口多少钱？

每次调用 $0.0025，返回一页，约 100 个账号。抓 1,000 个账号大约要 10 次调用，合计 $0.025。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.0025 的调用。

### 需要Reddit账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Reddit上的公开数据，不会用到你自己的Reddit账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Reddit不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Reddit的其他接口

- [Reddit 帖子搜索](https://okdata.online/zh/apis/reddit/posts/search/)：$0.005/次 · 每页约 25 条帖子
- [Reddit 帖子详情](https://okdata.online/zh/apis/reddit/posts/get/)：$0.0025/次
- [Reddit 帖子评论](https://okdata.online/zh/apis/reddit/posts/comments/list/)：$0.0025/次 · 每页约 10 条评论
- [Reddit 热门帖子](https://okdata.online/zh/apis/reddit/popular/posts/list/)：$0.0025/次 · 每页约 10 条帖子
- [Reddit 社区帖子](https://okdata.online/zh/apis/reddit/subreddits/posts/list/)：$0.005/次 · 每页约 25 条帖子
- [Reddit 社区资料](https://okdata.online/zh/apis/reddit/subreddits/get/)：$0.0025/次
- [Reddit 趋势搜索](https://okdata.online/zh/apis/reddit/trends/list/)：$0.0025/次 · 每页约 6 条榜单
- [Reddit 用户资料](https://okdata.online/zh/apis/reddit/users/get/)：$0.0025/次
- [Reddit 用户帖子](https://okdata.online/zh/apis/reddit/users/posts/list/)：$0.0025/次 · 每页约 25 条帖子
- [Reddit 用户活跃社区](https://okdata.online/zh/apis/reddit/users/subreddits/list/)：$0.0025/次 · 每页约 30 个账号
- [Reddit 视频字幕](https://okdata.online/zh/apis/reddit/posts/transcript/get/)：$0.005/次
- [Reddit 社区内搜索](https://okdata.online/zh/apis/reddit/subreddits/posts/search/)：$0.005/次 · 每页约 10 条帖子
- [Reddit 用户评论](https://okdata.online/zh/apis/reddit/users/comments/list/)：$0.0025/次 · 每页约 25 条评论
- [Reddit 评论回复](https://okdata.online/zh/apis/reddit/comments/replies/list/)：$0.0025/次 · 每页约 10 条评论
- [Reddit 新闻和游戏频道](https://okdata.online/zh/apis/reddit/feeds/posts/list/)：$0.0025/次 · 每页约 25 条帖子
- [Reddit 社区置顶帖](https://okdata.online/zh/apis/reddit/subreddits/highlights/list/)：$0.0025/次 · 每页约 4 条帖子
- [Reddit 探索分类](https://okdata.online/zh/apis/reddit/topics/list/)：$0.0025/次 · 每页约 26 条结果
- [Reddit 搜索联想词](https://okdata.online/zh/apis/reddit/suggestions/list/)：$0.0025/次 · 每页约 5 条榜单
