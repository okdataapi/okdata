# Pinterest 账号资料 API

> Pinterest 公开账号的资料：名字、简介、头像、网站、粉丝数、Pin 数、画板数、月浏览量、认证和商家状态，以及注册时间。私密账号查不到。

网页版：https://okdata.online/zh/apis/pinterest/users/get/

- **接口**：`GET /v1/pinterest/get/user`
- **ID**：`pinterest.get.user`
- **价格**：$0.0035/次
- **返回**：一个 Account 对象（`data.item`）
- **状态**：预览
- **适合**：竞品监控、找博主

## 价格

每次调用 $0.0035，返回一个结果。查 1,000 次共 $3.50。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `username` | string | 是 |  | 账号用户名，即 pinterest.com/<用户名>/ 里的名字，带不带 @ 都行。（例：`pinterest`） |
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
curl -G "https://api.okdata.online/v1/pinterest/get/user" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'username=pinterest'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/pinterest/get/user",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"username": "pinterest"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row["name"], row["followers"])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/pinterest/get/user');
url.searchParams.set('username', "pinterest");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row.name, row.followers);
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "pinterest.get.user",
    "username": "pinterest"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Pinterest 账号资料」查这个账号的粉丝数，说说它主要发什么。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "1031127102000000",
      "url": "https://www.pinterest.com/trailkit/",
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
  },
  "warnings": [],
  "meta": {
    "capability": "pinterest.get.user",
    "result_status": "complete",
    "billing": {
      "amount": "0.0035",
      "currency": "USD",
      "balance_after": "9.9965"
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

### Pinterest 账号资料接口多少钱？

每次调用 $0.0035，返回一个结果。查 1,000 次共 $3.50。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 需要Pinterest账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Pinterest上的公开数据，不会用到你自己的Pinterest账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Pinterest不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Pinterest的其他接口

- [Pinterest Pin 搜索](https://okdata.online/zh/apis/pinterest/pins/search/)：$0.005/次 · 每页约 20 条帖子
- [Pinterest Pin 详情](https://okdata.online/zh/apis/pinterest/pins/get/)：$0.005/次
- [Pinterest 画板 Pin](https://okdata.online/zh/apis/pinterest/boards/pins/list/)：$0.005/次 · 每页约 16 条帖子
- [Pinterest 账号发布的 Pin](https://okdata.online/zh/apis/pinterest/users/pins/list/)：$0.005/次 · 每页约 15 条帖子
- [Pinterest 账号创意 Pin](https://okdata.online/zh/apis/pinterest/users/idea_pins/list/)：$0.06/次 · 每页约 15 条帖子
- [Pinterest 账号内搜索](https://okdata.online/zh/apis/pinterest/users/pins/search/)：$0.06/次 · 每页约 25 条帖子
- [Pinterest 相关 Pin](https://okdata.online/zh/apis/pinterest/pins/related/)：$0.005/次 · 每页约 12 条帖子
- [Pinterest 画板推荐 Pin](https://okdata.online/zh/apis/pinterest/boards/pins/related/)：$0.045/次 · 每页约 25 条帖子
- [Pinterest 以图搜图](https://okdata.online/zh/apis/pinterest/pins/search_by_image/)：$0.06/次 · 每页约 25 条帖子
- [Pinterest Pin 关联搜索词](https://okdata.online/zh/apis/pinterest/pins/keywords/list/)：$0.06/次 · 每页约 20 条结果
- [Pinterest 热门搜索词](https://okdata.online/zh/apis/pinterest/keywords/trending/)：$0.095/次 · 每页约 50 条榜单
- [Pinterest 商品类目](https://okdata.online/zh/apis/pinterest/product_categories/list/)：$0.0025/次 · 每页约 400 条结果
- [Pinterest 商品类目趋势](https://okdata.online/zh/apis/pinterest/product_categories/history/)：$0.007/次
- [Pinterest 今日灵感](https://okdata.online/zh/apis/pinterest/today/articles/list/)：$0.06/次 · 每页约 10 篇文章
- [Pinterest 精选画板](https://okdata.online/zh/apis/pinterest/boards/featured/list/)：$0.06/次 · 每页约 10 条结果
- [Pinterest 商家认证](https://okdata.online/zh/apis/pinterest/merchants/get/)：$0.012/次
- [Pinterest 兴趣分类搜索](https://okdata.online/zh/apis/pinterest/interests/search/)：$0.06/次 · 每页约 25 条结果
- [Pinterest 商品搜索](https://okdata.online/zh/apis/pinterest/products/search/)：$0.06/次 · 每页约 15 个商品
- [Pinterest 画板详情](https://okdata.online/zh/apis/pinterest/boards/get/)：$0.0035/次
- [Pinterest 画板搜索](https://okdata.online/zh/apis/pinterest/boards/search/)：$0.06/次 · 每页约 50 条结果
- [Pinterest 账号的画板](https://okdata.online/zh/apis/pinterest/users/boards/list/)：$0.0035/次 · 每页约 20 条结果
- [Pinterest 画板最新 Pin](https://okdata.online/zh/apis/pinterest/boards/pins/newest/list/)：$0.0035/次 · 每页约 50 条帖子
- [Pinterest 画板分区](https://okdata.online/zh/apis/pinterest/boards/sections/list/)：$0.095/次 · 每页约 25 条结果
- [Pinterest 分区里的 Pin](https://okdata.online/zh/apis/pinterest/boards/sections/pins/list/)：$0.035/次 · 每页约 25 条帖子
- [Pinterest Pin 评论](https://okdata.online/zh/apis/pinterest/pins/comments/list/)：$0.035/次 · 每页约 20 条评论
- [Pinterest 评论的回复](https://okdata.online/zh/apis/pinterest/comments/replies/list/)：$0.075/次 · 每页约 20 条评论
- [Pinterest 搜索框联想词](https://okdata.online/zh/apis/pinterest/keywords/related/)：$0.005/次 · 每页约 12 条结果
- [Pinterest 搜索细分词](https://okdata.online/zh/apis/pinterest/keywords/refinements/list/)：$0.0035/次 · 每页约 40 条结果
- [Pinterest 关键词人群](https://okdata.online/zh/apis/pinterest/keywords/audience/get/)：$0.035/次
- [Pinterest 相关搜索的走势](https://okdata.online/zh/apis/pinterest/keywords/related/history/)：$0.0025/次 · 每页约 5 条结果
- [Pinterest 节日与季节](https://okdata.online/zh/apis/pinterest/seasonal_moments/list/)：$0.0025/次 · 每页约 20 条结果
- [Pinterest 兴趣分类](https://okdata.online/zh/apis/pinterest/interests/list/)：$0.0025/次 · 每页约 20 条结果
- [Pinterest 兴趣详情](https://okdata.online/zh/apis/pinterest/interests/get/)：$0.0025/次
- [Pinterest 兴趣下的 Pin](https://okdata.online/zh/apis/pinterest/interests/pins/list/)：$0.06/次 · 每页约 80 条帖子
- [Pinterest 趋势报告](https://okdata.online/zh/apis/pinterest/trend_reports/list/)：$0.0025/次 · 每页约 10 条结果
- [Pinterest 上升话题](https://okdata.online/zh/apis/pinterest/topics/trending/)：$0.0025/次 · 每页约 10 条结果
- [Pinterest 上升商品类目](https://okdata.online/zh/apis/pinterest/product_categories/trending/)：$0.0025/次 · 每页约 60 条结果
- [Pinterest 账号搜索](https://okdata.online/zh/apis/pinterest/users/search/)：$0.06/次 · 每页约 50 个账号
- [Pinterest 账号保存的 Pin](https://okdata.online/zh/apis/pinterest/users/saved_pins/list/)：$0.0025/次 · 每页约 25 条帖子
