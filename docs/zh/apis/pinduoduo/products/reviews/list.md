# 拼多多商品评价 API

> 拼多多某个商品的买家评价，按平台的顺序每页 10 条：内容、星级、时间、购买的规格、晒图、点赞数，以及平台是否标为已购买；ext 里有评价下的回复数、买家给店铺的描述、物流、服务评分、SKU，以及追评和视频（有的话）。可以只看带图评价，或看按规格分的评价。不含评价人信息。

网页版：https://okdata.online/zh/apis/pinduoduo/products/reviews/list/

- **接口**：`GET /v1/pinduoduo/list/product_reviews`
- **ID**：`pinduoduo.list.product_reviews`
- **价格**：$0.035/次 · 每页约 10 条评价
- **返回**：一页约 10 条评价（`data.items`，Review 对象）
- **状态**：预览
- **适合**：口碑分析、选品定价

## 价格

每次调用 $0.035，返回一页，约 10 条评价。抓 1,000 条评价大约要 100 次调用，合计 $3.50。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | 商品 ID（goods_id，搜索和其他商品列表里的 id），或带 goods_id 的商品链接。（例：`895891365877`） |
| `filter` | string: all / picture / sku | 否 | `all` | all：全部评价（默认）；picture：只看带图的；sku：平台按规格分的评价。 |
| `cursor` | string | 否 |  | 上一次返回的 page.next_cursor，原样传回。每翻一页都是一次单独的调用。 |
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
curl -G "https://api.okdata.online/v1/pinduoduo/list/product_reviews" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=895891365877'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/pinduoduo/list/product_reviews",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "895891365877"},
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
const url = new URL('https://api.okdata.online/v1/pinduoduo/list/product_reviews');
url.searchParams.set('id', "895891365877");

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
    "capability": "pinduoduo.list.product_reviews",
    "id": "895891365877"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「拼多多商品评价」读前两页评价，总结买家满意和不满意的地方。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "770115568847314933",
        "product_id": "895891365877",
        "rating": 5,
        "text": "包装很严实，物流也快，口感顺，会回购。",
        "translation": "Great grinder, the espresso comes out much better.",
        "published_at": "2026-08-21T11:30:37Z",
        "author_name": null,
        "variant": "型号:500ml*2瓶",
        "images": [
          "https://review.pddpic.com/review-image-secure/example.jpeg"
        ],
        "likes": 57,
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
    "capability": "pinduoduo.list.product_reviews",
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

### 拼多多商品评价接口多少钱？

每次调用 $0.035，返回一页，约 10 条评价。抓 1,000 条评价大约要 100 次调用，合计 $3.50。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.035 的调用。

### 需要拼多多账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是拼多多上的公开数据，不会用到你自己的拼多多账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 拼多多不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 拼多多的其他接口

- [拼多多百亿补贴商品](https://okdata.online/zh/apis/pinduoduo/subsidy/products/list/)：$0.06/次 · 每页约 20 个商品
- [拼多多百亿补贴判定](https://okdata.online/zh/apis/pinduoduo/subsidy/checks/list/)：$0.012/次 · 每页约 2 个商品
- [拼多多限时秒杀商品](https://okdata.online/zh/apis/pinduoduo/flash_sales/products/list/)：$0.06/次 · 每页约 18 个商品
- [拼多多频道栏目](https://okdata.online/zh/apis/pinduoduo/channels/list/)：$0.007/次 · 每页约 320 条结果
- [拼多多频道栏目商品](https://okdata.online/zh/apis/pinduoduo/channels/products/list/)：$0.06/次 · 每页约 20 个商品
- [拼多多直播间榜](https://okdata.online/zh/apis/pinduoduo/live/rooms/list/)：$0.06/次 · 每页约 16 条结果
- [拼多多选品分类](https://okdata.online/zh/apis/pinduoduo/categories/selection/list/)：$0.007/次 · 每页约 218 条结果
- [拼多多商品搜索](https://okdata.online/zh/apis/pinduoduo/products/search/)：$0.012/次 · 每页约 20 个商品
- [拼多多搜索联想词](https://okdata.online/zh/apis/pinduoduo/keywords/related/)：$0.007/次 · 每页约 20 条结果
- [拼多多热搜词](https://okdata.online/zh/apis/pinduoduo/trends/list/)：$0.007/次 · 每页约 20 条榜单
- [拼多多商品类目树](https://okdata.online/zh/apis/pinduoduo/categories/list/)：$0.007/次 · 每页约 588 条结果
- [拼多多类目商品](https://okdata.online/zh/apis/pinduoduo/categories/products/list/)：$0.012/次 · 每页约 20 个商品
- [拼多多首页推荐](https://okdata.online/zh/apis/pinduoduo/home/products/list/)：$0.022/次 · 每页约 20 个商品
- [拼多多店铺详情](https://okdata.online/zh/apis/pinduoduo/shops/get/)：$0.012/次
- [拼多多店铺商品](https://okdata.online/zh/apis/pinduoduo/shops/products/list/)：$0.012/次 · 每页约 20 个商品
