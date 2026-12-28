# 京东商品评价 API

> 京东某个商品的买家评价，每页 10 条：星级、内容、时间、购买的款式、图片和觉得有用的人数；ext 里有回复数、是否置顶、有追评时的追评内容和时间，以及该商品各类评价的数量（全部、好评、中评、差评，有显示时还有有图、有视频、追评）和好评率。可只看好评、中评、差评或有图、有视频、有追评的评价，也可按最新排序。同一商品其他款式的评价也会出现（product_id 是被评价的款式）。不提供评价人的信息。

网页版：https://okdata.online/zh/apis/jd/products/reviews/list/

- **接口**：`GET /v1/jd/list/product_reviews`
- **ID**：`jd.list.product_reviews`
- **价格**：$0.035/次 · 每页约 10 条评价
- **返回**：一页约 10 条评价（`data.items`，Review 对象）
- **状态**：预览
- **适合**：口碑分析、选品定价

## 价格

每次调用 $0.035，返回一页，约 10 条评价。抓 1,000 条评价大约要 100 次调用，合计 $3.50。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | 商品 ID，即 item.jd.com/<ID>.html 里的数字。（例：`100012043978`） |
| `filter` | string: all / positive / neutral / negative / with_photos / with_videos / with_followup | 否 | `all` | 看哪些评价：all 全部（默认）、positive 好评、neutral 中评、negative 差评、with_photos 有图、with_videos 有视频、with_followup 有追评。 |
| `sort` | string: default / newest | 否 | `default` | 京东默认排序（默认）或最新的在前。 |
| `cursor` | string | 否 |  | 上一次返回的 page.next_cursor，原样传回。每翻一页都是一次单独的调用。 |
| `view` | string: brief / compact / standard / full | 否 | `full` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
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
curl -G "https://api.okdata.online/v1/jd/list/product_reviews" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=100012043978'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/jd/list/product_reviews",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "100012043978"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["rating"], row["text"][:80])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/jd/list/product_reviews');
url.searchParams.set('id', "100012043978");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.rating, row.text.slice(0, 80));
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "jd.list.product_reviews",
    "id": "100012043978"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「京东商品评价」读前两页评价，总结买家满意和不满意的地方。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "7667220239340095245",
        "product_id": "1732296652516463425",
        "rating": 5,
        "text": "Charges on the USB in my car. Excellent for coffee on the go.",
        "translation": "Great grinder, the espresso comes out much better.",
        "published_at": "2026-07-27T14:10:24Z",
        "author_name": "T** M**h",
        "variant": "Default",
        "images": [
          "https://cdn.example.com/review/1.jpg"
        ],
        "likes": 42,
        "verified_purchase": true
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
    "capability": "jd.list.product_reviews",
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

### 京东商品评价接口多少钱？

每次调用 $0.035，返回一页，约 10 条评价。抓 1,000 条评价大约要 100 次调用，合计 $3.50。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.035 的调用。

### 需要京东账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是京东上的公开数据，不会用到你自己的京东账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 京东不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 京东的其他接口

- [京东商品搜索](https://okdata.online/zh/apis/jd/products/search/)：$0.06/次 · 每页约 48 个商品
- [京东商品详情](https://okdata.online/zh/apis/jd/products/get/)：$0.15/次
- [京东商品详情图](https://okdata.online/zh/apis/jd/products/description/get/)：$0.06/次
- [京东查价](https://okdata.online/zh/apis/jd/products/prices/get/)：$0.48/次 · 每页约 1 个商品
- [京东店铺商品](https://okdata.online/zh/apis/jd/shops/products/list/)：$0.075/次 · 每页约 24 个商品
- [京东热搜词](https://okdata.online/zh/apis/jd/trends/list/)：$0.007/次 · 每页约 14 条榜单
- [京东商品类目](https://okdata.online/zh/apis/jd/categories/list/)：$0.007/次 · 每页约 233 条结果
- [京东店铺信息](https://okdata.online/zh/apis/jd/shops/get/)：$0.005/次
- [京东商品问答](https://okdata.online/zh/apis/jd/products/questions/list/)：$0.005/次 · 每页约 10 条评论
- [京东问题的全部回答](https://okdata.online/zh/apis/jd/questions/answers/list/)：$0.005/次 · 每页约 10 条评论
- [京东商品评价概览](https://okdata.online/zh/apis/jd/products/review_summary/get/)：$0.035/次
- [京东搜索联想词](https://okdata.online/zh/apis/jd/suggestions/list/)：$0.007/次 · 每页约 13 条榜单
