# Facebook Marketplace 商品详情 API

> 按 ID 或链接取一条 Marketplace 商品：标题、价格、全部图片，ext 里有描述、成色、属性（品牌、尺寸等）、所在地、上架时间、是否已售或交易中、是否可寄送以及交付方式。不返回卖家。

网页版：https://okdata.online/zh/apis/facebook/marketplace/items/get/

- **接口**：`GET /v1/facebook/get/marketplace_item`
- **ID**：`facebook.get.marketplace_item`
- **价格**：$0.0025/次
- **返回**：一个 Product 对象（`data.item`）
- **状态**：预览
- **适合**：选品定价

## 价格

每次调用 $0.0025，返回一个结果。查 1,000 次共 $2.50。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 否 |  | 商品 ID（一串数字）。id 和 url 二选一。（例：`1520379046694832`） |
| `url` | string | 否 |  | 分享链接或网页地址，会从中解析出 ID。（例：`https://www.facebook.com/marketplace/item/1520379046694832/`） |
| `view` | string: brief / compact / standard / full | 否 | `full` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

id 和 url 给一个就行。 
cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Product](https://okdata.online/zh/docs/objects/product/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 商品在商城里的 ID。 |
| `url` | string | 商品页面。 |
| `title` | string | 商品标题。 |
| `price` | number \| null | 现价（最低规格），单位见 currency。 |
| `original_price` | number \| null | 折前原价（有的话）。 |
| `currency` | string \| null | ISO 4217 货币代码。 |
| `sold` | integer \| null | 销量，以商城显示为准。 |
| `rating` | number \| null | 平均星级，0 到 5。 |
| `reviews` | integer \| null | 评价数。 |
| `images` | string[] \| null | 商品图片地址。 |
| `shop` | ShopRef | 卖家店铺。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/facebook/get/marketplace_item" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=1520379046694832'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/facebook/get/marketplace_item",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "1520379046694832"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row["price"], row["currency"], row["sold"], row["title"][:60])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/facebook/get/marketplace_item');
url.searchParams.set('id', "1520379046694832");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row.price, row.currency, row.sold, row.title.slice(0, 60));
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "facebook.get.marketplace_item",
    "id": "1520379046694832"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Facebook Marketplace 商品详情」看价格区间和销量前五的商品，附链接。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "1732296652516463425",
      "url": "https://www.tiktok.com/shop/pdp/1732296652516463425",
      "title": "Fanttik Cafein 11 Portable Espresso Machine",
      "price": 181.99,
      "original_price": 207.99,
      "currency": "USD",
      "sold": 2092,
      "rating": 4.7,
      "reviews": 214,
      "images": [
        "https://cdn.example.com/product/1.jpg"
      ],
      "shop": {
        "id": "7495128284160625473",
        "name": "Fanttik",
        "url": null
      }
    }
  },
  "warnings": [],
  "meta": {
    "capability": "facebook.get.marketplace_item",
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

### Facebook Marketplace 商品详情接口多少钱？

每次调用 $0.0025，返回一个结果。查 1,000 次共 $2.50。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 可以直接传分享链接吗？

可以。把链接放进 url 参数，okdata 会从中解析出 ID，短链接也行。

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
- [Facebook 小组帖子](https://okdata.online/zh/apis/facebook/groups/posts/list/)：$0.005/次 · 每页约 5 条帖子
- [Facebook 主页 Reels](https://okdata.online/zh/apis/facebook/pages/reels/list/)：$0.005/次 · 每页约 10 条帖子
- [Facebook 帖子详情](https://okdata.online/zh/apis/facebook/posts/get/)：$0.005/次
- [Facebook 公共主页搜索](https://okdata.online/zh/apis/facebook/pages/search/)：$0.0035/次 · 每页约 10 个账号
- [Facebook Marketplace 商品搜索](https://okdata.online/zh/apis/facebook/marketplace/items/search/)：$0.0035/次 · 每页约 20 个商品
- [Facebook 活动详情](https://okdata.online/zh/apis/facebook/events/get/)：$0.0025/次
- [Facebook 活动搜索](https://okdata.online/zh/apis/facebook/events/search/)：$0.0025/次 · 每页约 10 条结果
- [Facebook 主页活动](https://okdata.online/zh/apis/facebook/pages/events/list/)：$0.0025/次 · 每页约 8 条结果
- [Facebook 主页评价](https://okdata.online/zh/apis/facebook/pages/reviews/list/)：$0.0035/次 · 每页约 20 条评价
- [Facebook Answers 问答页](https://okdata.online/zh/apis/facebook/answers/get/)：$0.005/次
- [Facebook 主页视频](https://okdata.online/zh/apis/facebook/pages/videos/list/)：$0.005/次 · 每页约 10 条视频
