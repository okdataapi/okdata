# 阿里巴巴国际站商品评价 API

> 买家对阿里巴巴国际站某个商品的评价，每页 20 条：星级、内容和英文翻译、日期、图片、有用数、是否验证购买，以及供应商的回复。可按星级或带图评价筛选。不含评价人姓名。

网页版：https://okdata.online/zh/apis/alibaba_intl/products/reviews/list/

- **接口**：`GET /v1/alibaba_intl/list/product_reviews`
- **ID**：`alibaba_intl.list.product_reviews`
- **价格**：$0.016/次 · 每页约 20 条评价
- **返回**：一页约 20 条评价（`data.items`，Review 对象）
- **状态**：预览
- **适合**：口碑分析、选品定价

## 价格

每次调用 $0.016，返回一页，约 20 条评价。抓 1,000 条评价大约要 50 次调用，合计 $0.80。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 否 |  | 商品 ID（一串数字）：alibaba.com/product-detail/ 链接末尾的数字。id 和 url 二选一。（例：`1601725735477`） |
| `url` | string | 否 |  | 分享链接或网页地址，会从中解析出 ID。（例：`https://www.alibaba.com/product-detail/Phone-Case_1601725735477.html`） |
| `filter` | string: all / rating_5 / rating_4 / rating_3 / rating_2 / rating_1 / with_media | 否 | `all` | all（全部，默认）、某个星级（rating_5 … rating_1），或 with_media（带图片或视频）。 |
| `cursor` | string | 否 |  | 上一次返回的 page.next_cursor，原样传回。每翻一页都是一次单独的调用。 |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

id 和 url 给一个就行。 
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
curl -G "https://api.okdata.online/v1/alibaba_intl/list/product_reviews" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=1601725735477'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/alibaba_intl/list/product_reviews",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "1601725735477"},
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
const url = new URL('https://api.okdata.online/v1/alibaba_intl/list/product_reviews');
url.searchParams.set('id', "1601725735477");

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
    "capability": "alibaba_intl.list.product_reviews",
    "id": "1601725735477"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「阿里巴巴国际站商品评价」读前两页评价，总结买家满意和不满意的地方。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "6000084004301",
        "product_id": "1601098063148",
        "rating": 5,
        "text": "Quick reply and on-time delivery. Reliable supplier.",
        "translation": "Great grinder, the espresso comes out much better.",
        "published_at": "2026-12-18T00:00:00Z",
        "author_name": null,
        "variant": null,
        "images": [
          "https://cdn.example.com/review/1.jpg"
        ],
        "likes": 42,
        "verified_purchase": false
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
    "capability": "alibaba_intl.list.product_reviews",
    "result_status": "complete",
    "billing": {
      "amount": "0.016",
      "currency": "USD",
      "balance_after": "9.984"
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

### 阿里巴巴国际站商品评价接口多少钱？

每次调用 $0.016，返回一页，约 20 条评价。抓 1,000 条评价大约要 50 次调用，合计 $0.80。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.016 的调用。

### 需要阿里巴巴国际站账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是阿里巴巴国际站上的公开数据，不会用到你自己的阿里巴巴国际站账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 阿里巴巴国际站不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 阿里巴巴国际站的其他接口

- [阿里巴巴国际站采购需求（RFQ）](https://okdata.online/zh/apis/alibaba_intl/buying_requests/list/)：$0.06/次 · 每页约 20 条帖子
- [阿里巴巴国际站采购需求详情](https://okdata.online/zh/apis/alibaba_intl/buying_requests/get/)：$0.0025/次
- [阿里巴巴国际站相关商品](https://okdata.online/zh/apis/alibaba_intl/products/related/)：$0.06/次 · 每页约 100 个商品
- [阿里巴巴国际站可定制商品](https://okdata.online/zh/apis/alibaba_intl/products/customizable/list/)：$0.06/次 · 每页约 120 个商品
- [阿里巴巴国际站以图搜货](https://okdata.online/zh/apis/alibaba_intl/products/search_by_image/)：$0.007/次 · 每页约 20 个商品
- [阿里巴巴国际站运费估算](https://okdata.online/zh/apis/alibaba_intl/products/shipping/get/)：$0.035/次
- [阿里巴巴国际站供应商搜索](https://okdata.online/zh/apis/alibaba_intl/suppliers/search/)：$0.035/次 · 每页约 20 条结果
- [阿里巴巴国际站类目供应商排行](https://okdata.online/zh/apis/alibaba_intl/suppliers/top/list/)：$0.06/次 · 每页约 20 条结果
- [阿里巴巴国际站供应商评价](https://okdata.online/zh/apis/alibaba_intl/suppliers/reviews/list/)：$0.045/次 · 每页约 20 条评价
- [阿里巴巴国际站供应商详情](https://okdata.online/zh/apis/alibaba_intl/suppliers/get/)：$0.0025/次
- [阿里巴巴国际站供应商商品](https://okdata.online/zh/apis/alibaba_intl/suppliers/products/list/)：$0.028/次 · 每页约 16 个商品
- [阿里巴巴国际站商品搜索](https://okdata.online/zh/apis/alibaba_intl/products/search/)：$0.005/次 · 每页约 48 个商品
- [阿里巴巴国际站商品详情](https://okdata.online/zh/apis/alibaba_intl/products/get/)：$0.0025/次
- [阿里巴巴国际站类目](https://okdata.online/zh/apis/alibaba_intl/categories/list/)：$0.007/次 · 每页约 50 条结果
- [阿里巴巴国际站类目商品](https://okdata.online/zh/apis/alibaba_intl/categories/products/list/)：$0.06/次 · 每页约 48 个商品
- [阿里巴巴国际站搜索联想词](https://okdata.online/zh/apis/alibaba_intl/keywords/related/)：$0.007/次 · 每页约 10 条结果
- [阿里巴巴国际站热门搜索](https://okdata.online/zh/apis/alibaba_intl/trends/list/)：$0.007/次 · 每页约 18 条榜单
