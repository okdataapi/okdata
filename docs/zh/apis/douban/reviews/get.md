# 豆瓣影评全文 API

> 按影评 ID 取一篇豆瓣长影评全文，带星级、时间和有用数。不含评论者信息。

网页版：https://okdata.online/zh/apis/douban/reviews/get/

- **接口**：`GET /v1/douban/reviews/get`
- **ID**：`douban.reviews.get`
- **价格**：$0.035/次
- **返回**：一个 Review 对象（`data.item`）
- **状态**：预览
- **适合**：口碑分析

## 价格

每次调用 $0.035，返回一个结果。查 1,000 次共 $35.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | 影评 ID：douban.titles.reviews.list 里的 id，或 movie.douban.com/review/<id>/ 里的数字。（例：`17051234`） |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Review](https://okdata.online/zh/docs/objects/review/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 评价 ID。 |
| `product_id` | string | 被评价商品的 ID。 |
| `rating` | number \| null | 星级，1 到 5。 |
| `text` | string | 评价内容；只打星没写字时为空字符串。 |
| `translation` | string \| null | 商城给出的英文译文；商城没给译文时为 null。 |
| `published_at` | string \| null | 发布时间，ISO 8601，UTC（平台只显示日期的为当天）。 |
| `author_name` | string \| null | 商城显示的评价人昵称，常为打码。 |
| `variant` | string \| null | 购买的款式规格。 |
| `images` | string[] \| null | 晒图地址。 |
| `likes` | integer \| null | 评价的点赞数。 |
| `verified_purchase` | boolean \| null | 商城是否标为已验证购买。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/douban/reviews/get" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=17051234'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/douban/reviews/get",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "17051234"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row["rating"], row["text"][:80])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/douban/reviews/get');
url.searchParams.set('id', "17051234");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row.rating, row.text.slice(0, 80));
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "douban.reviews.get",
    "id": "17051234"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「豆瓣影评全文」读前两页评价，总结买家满意和不满意的地方。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "17051234",
      "product_id": "37657706",
      "rating": 4,
      "text": "节奏舒服，结尾克制。",
      "translation": null,
      "published_at": "2026-11-20T12:00:00Z",
      "author_name": null,
      "variant": null,
      "images": null,
      "likes": 12,
      "verified_purchase": null
    }
  },
  "warnings": [],
  "meta": {
    "capability": "douban.reviews.get",
    "result_status": "complete",
    "billing": {
      "amount": "0.035",
      "currency": "USD",
      "balance_after": "9.965"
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

### 豆瓣影评全文接口多少钱？

每次调用 $0.035，返回一个结果。查 1,000 次共 $35.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 需要豆瓣电影账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是豆瓣电影上的公开数据，不会用到你自己的豆瓣电影账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 豆瓣电影不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 豆瓣电影的其他接口

- [豆瓣近期热门电影](https://okdata.online/zh/apis/douban/movies/trending/)：$0.035/次 · 每页约 20 条结果
- [豆瓣近期热门剧集](https://okdata.online/zh/apis/douban/tv/trending/)：$0.035/次 · 每页约 20 条结果
- [豆瓣条目详情](https://okdata.online/zh/apis/douban/titles/get/)：$0.035/次
- [豆瓣影评](https://okdata.online/zh/apis/douban/titles/reviews/list/)：$0.035/次 · 每页约 20 条评价
- [豆瓣短评](https://okdata.online/zh/apis/douban/titles/comments/list/)：$0.035/次 · 每页约 20 条评价
- [豆瓣官方榜单](https://okdata.online/zh/apis/douban/charts/titles/list/)：$0.016/次 · 每页约 20 条结果
- [豆瓣小组资料](https://okdata.online/zh/apis/douban/groups/get/)：$0.0025/次
- [豆瓣小组帖子](https://okdata.online/zh/apis/douban/groups/topics/list/)：$0.06/次 · 每页约 20 条帖子
- [豆瓣小组帖子详情](https://okdata.online/zh/apis/douban/groups/topics/get/)：$0.0035/次
- [豆瓣小组帖子回复](https://okdata.online/zh/apis/douban/groups/topics/replies/list/)：$0.0035/次 · 每页约 100 条评论
