# Naver 地点评价 API

> Naver 地图上某个地点（餐厅、咖啡馆、商店……）的访客评价，从新到旧，每页 50 条：星级、内容、是否凭小票或支付记录证明到店（verified_purchase），ext 里有地点名、Naver 写法的评价时间和到店时间（posted_label、visited_label，如 12.19.토）、评价者到店次数和评价被阅读次数。不含评价者的信息。

网页版：https://okdata.online/zh/apis/naver/places/reviews/list/

- **接口**：`GET /v1/naver/list/place_reviews`
- **ID**：`naver.list.place_reviews`
- **价格**：$0.0035/次 · 每页约 50 条评价
- **返回**：一页约 50 条评价（`data.items`，Review 对象）
- **状态**：预览
- **适合**：口碑分析、竞品监控

## 价格

每次调用 $0.0035，返回一页，约 50 条评价。抓 1,000 条评价大约要 20 次调用，合计 $0.07。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 否 |  | 地点 ID：map.naver.com/p/entry/place/<id> 链接里的数字。id 和 url 二选一。（例：`2048090882`） |
| `url` | string | 否 |  | 分享链接或网页地址，会从中解析出 ID。（例：`https://map.naver.com/p/entry/place/2048090882`） |
| `cursor` | string | 否 |  | 上一次返回的 page.next_cursor，原样传回。每翻一页都是一次单独的调用。 |
| `view` | string: brief / compact / standard / full | 否 | `full` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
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
curl -G "https://api.okdata.online/v1/naver/list/place_reviews" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=2048090882'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/naver/list/place_reviews",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "2048090882"},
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
const url = new URL('https://api.okdata.online/v1/naver/list/place_reviews');
url.searchParams.set('id', "2048090882");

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
    "capability": "naver.list.place_reviews",
    "id": "2048090882"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Naver 地点评价」读前两页评价，总结买家满意和不满意的地方。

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
    "capability": "naver.list.place_reviews",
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

### Naver 地点评价接口多少钱？

每次调用 $0.0035，返回一页，约 50 条评价。抓 1,000 条评价大约要 20 次调用，合计 $0.07。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.0035 的调用。

### 需要Naver账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Naver上的公开数据，不会用到你自己的Naver账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Naver不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Naver的其他接口

- [Naver 博客搜索](https://okdata.online/zh/apis/naver/posts/search/)：$0.0035/次 · 每页约 10 条帖子
- [Naver 博客文章详情](https://okdata.online/zh/apis/naver/posts/get/)：$0.0035/次
- [Naver 博客评论](https://okdata.online/zh/apis/naver/posts/comments/list/)：$0.06/次 · 每页约 20 条评论
- [Naver 博客的文章](https://okdata.online/zh/apis/naver/blogs/posts/list/)：$0.095/次 · 每页约 20 条帖子
- [Naver 新闻分版块](https://okdata.online/zh/apis/naver/news/section/list/)：$0.022/次 · 每页约 30 条结果
- [Naver 新闻评论](https://okdata.online/zh/apis/naver/news/comments/list/)：$0.0025/次 · 每页约 50 条评论
- [Naver 新闻阅读排行](https://okdata.online/zh/apis/naver/news/trending/)：$0.045/次 · 每页约 50 条结果
- [Naver 知识iN 问答搜索](https://okdata.online/zh/apis/naver/questions/search/)：$0.009/次 · 每页约 10 条帖子
- [Naver 搜索联想词](https://okdata.online/zh/apis/naver/suggestions/list/)：$0.0035/次 · 每页约 10 条榜单
