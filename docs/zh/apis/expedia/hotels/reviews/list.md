# Expedia 酒店评价 API

> Expedia 上某家酒店的住客评价，每页 20 条：评分（换算为 5 星制，10 分制原分在 ext.score）及评语、标题和正文、发表时间、Expedia 显示的住客名字（只有名）、入住月份和晚数（ext.stayed、ext.nights）、喜欢和不喜欢的方面、是否为已核实入住、语言、图片，以及酒店的回复。sort 和 since（日期）决定排序和起始时间。不提供住客的同行人。

网页版：https://okdata.online/zh/apis/expedia/hotels/reviews/list/

- **接口**：`GET /v1/expedia/list/hotel_reviews`
- **ID**：`expedia.list.hotel_reviews`
- **价格**：$0.0035/次 · 每页约 20 条评价
- **返回**：一页约 20 条评价（`data.items`，Review 对象）
- **状态**：预览
- **适合**：口碑分析、竞品监控

## 价格

每次调用 $0.0035，返回一页，约 20 条评价。抓 1,000 条评价大约要 50 次调用，合计 $0.175。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `url` | string | 是 |  | 酒店的 Expedia 页面链接，和 expedia.search.hotels 结果里的 url 一样（Hotels.com 的酒店链接也可以）。（例：`https://www.expedia.com/Tokyo-Hotels-Park-Hyatt-Tokyo.h969939.Hotel-Information`） |
| `sort` | string: newest / relevance / top_rated / most_helpful | 否 | `newest` | 排序：最新 newest（默认）、相关度 relevance、评分最高 top_rated 或最有帮助 most_helpful。 |
| `since` | string | 否 |  | 只要这一天及以后写的评价，格式 YYYY-MM-DD。（例：`2026-06-01`） |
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
curl -G "https://api.okdata.online/v1/expedia/list/hotel_reviews" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://www.expedia.com/Tokyo-Hotels-Park-Hyatt-Tokyo.h969939.Hotel-Information'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/expedia/list/hotel_reviews",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://www.expedia.com/Tokyo-Hotels-Park-Hyatt-Tokyo.h969939.Hotel-Information"},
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
const url = new URL('https://api.okdata.online/v1/expedia/list/hotel_reviews');
url.searchParams.set('url', "https://www.expedia.com/Tokyo-Hotels-Park-Hyatt-Tokyo.h969939.Hotel-Information");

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
    "capability": "expedia.list.hotel_reviews",
    "url": "https://www.expedia.com/Tokyo-Hotels-Park-Hyatt-Tokyo.h969939.Hotel-Information"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Expedia 酒店评价」读前两页评价，总结买家满意和不满意的地方。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "6b0162c91239fb3f889895e3",
        "product_id": "969939",
        "rating": 5,
        "text": "There are truly phenomenal hotels in this world and the Park Hyatt and it’s staff are absolutely one of them.",
        "translation": "Great grinder, the espresso comes out much better.",
        "published_at": "2026-11-21T00:00:00Z",
        "author_name": "Robert",
        "variant": null,
        "images": null,
        "likes": null,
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
    "capability": "expedia.list.hotel_reviews",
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

### Expedia 酒店评价接口多少钱？

每次调用 $0.0035，返回一页，约 20 条评价。抓 1,000 条评价大约要 50 次调用，合计 $0.175。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.0035 的调用。

### 需要Expedia 亿客行账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Expedia 亿客行上的公开数据，不会用到你自己的Expedia 亿客行账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Expedia 亿客行不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Expedia 亿客行的其他接口

- [Expedia 酒店搜索](https://okdata.online/zh/apis/expedia/hotels/search/)：$0.0035/次 · 每页约 24 条结果
- [Expedia 酒店详情](https://okdata.online/zh/apis/expedia/hotels/get/)：$0.0035/次
- [Expedia 租车搜索](https://okdata.online/zh/apis/expedia/car_rentals/search/)：$0.0035/次 · 每页约 20 个商品
