# 快手小店商品带图评价 API

> 某个快手小店商品带图或带视频的评价，每页 10 条，可一页页翻：评价内容、图片、所购规格和点赞数；ext 里有视频链接和封面、评价标签（如 很满意、味道好）和规格的 SKU ID。只有文字的评价不在其中，评价不带星级和时间，也不含评价人。没有这类评价的商品返回空。某页不满 10 条不代表到底。

网页版：https://okdata.online/zh/apis/kuaishou/products/reviews/list/

- **接口**：`GET /v1/kuaishou/list/product_reviews`
- **ID**：`kuaishou.list.product_reviews`
- **价格**：$0.035/次 · 每页约 10 条评价
- **返回**：一页约 10 条评价（`data.items`，Review 对象）
- **状态**：预览
- **适合**：口碑分析、选品定价

## 价格

每次调用 $0.035，返回一页，约 10 条评价。抓 1,000 条评价大约要 100 次调用，合计 $3.50。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | 商品 ID（一串数字）或它的 app.kwaixiaodian.com 链接，和 kuaishou.get.product 用的一样。（例：`3853620558032`） |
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
curl -G "https://api.okdata.online/v1/kuaishou/list/product_reviews" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=3853620558032'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/kuaishou/list/product_reviews",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "3853620558032"},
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
const url = new URL('https://api.okdata.online/v1/kuaishou/list/product_reviews');
url.searchParams.set('id', "3853620558032");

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
    "capability": "kuaishou.list.product_reviews",
    "id": "3853620558032"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「快手小店商品带图评价」读前两页评价，总结买家满意和不满意的地方。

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
    "capability": "kuaishou.list.product_reviews",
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

### 快手小店商品带图评价接口多少钱？

每次调用 $0.035，返回一页，约 10 条评价。抓 1,000 条评价大约要 100 次调用，合计 $3.50。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.035 的调用。

### 需要快手账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是快手上的公开数据，不会用到你自己的快手账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 快手不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 快手的其他接口

- [快手视频搜索](https://okdata.online/zh/apis/kuaishou/videos/search/)：$0.022/次 · 每页约 10 条视频
- [快手作品详情](https://okdata.online/zh/apis/kuaishou/videos/get/)：$0.0025/次
- [快手作品评论](https://okdata.online/zh/apis/kuaishou/videos/comments/list/)：$0.0025/次 · 每页约 20 条评论
- [快手评论回复](https://okdata.online/zh/apis/kuaishou/comments/replies/list/)：$0.0025/次 · 每页约 20 条评论
- [快手账号信息](https://okdata.online/zh/apis/kuaishou/users/get/)：$0.022/次
- [快手账号搜索](https://okdata.online/zh/apis/kuaishou/users/search/)：$0.022/次 · 每页约 20 个账号
- [快手账号作品](https://okdata.online/zh/apis/kuaishou/users/videos/list/)：$0.022/次 · 每页约 20 条视频
- [快手热榜](https://okdata.online/zh/apis/kuaishou/trends/list/)：$0.0025/次 · 每页约 51 条榜单
- [快手账号开播状态](https://okdata.online/zh/apis/kuaishou/live/users/get/)：$0.0025/次
- [快手直播榜](https://okdata.online/zh/apis/kuaishou/live/rooms/trending/)：$0.0025/次 · 每页约 50 条结果
- [快手购物榜热销商品](https://okdata.online/zh/apis/kuaishou/live/products/trending/)：$0.0025/次 · 每页约 50 个商品
- [快手视频转文字](https://okdata.online/zh/apis/kuaishou/videos/transcript/get/)：$0.06/次
- [快手视频文件地址](https://okdata.online/zh/apis/kuaishou/videos/media/get/)：$0.0025/次
- [快手分类热榜](https://okdata.online/zh/apis/kuaishou/hotspots/list/)：$0.0025/次 · 每页约 50 条榜单
- [快手品牌榜](https://okdata.online/zh/apis/kuaishou/brands/trending/)：$0.0025/次 · 每页约 50 条榜单
- [快手音乐榜](https://okdata.online/zh/apis/kuaishou/music/trending/)：$0.0025/次 · 每页约 25 条结果
- [快手直播搜索](https://okdata.online/zh/apis/kuaishou/live/search/)：$0.022/次 · 每页约 10 条结果
- [快手热搜人物榜](https://okdata.online/zh/apis/kuaishou/users/trending/)：$0.0025/次 · 每页约 50 个账号
- [快手精选推荐](https://okdata.online/zh/apis/kuaishou/home/videos/list/)：$0.0025/次 · 每页约 4 条视频
- [快手音乐搜索](https://okdata.online/zh/apis/kuaishou/music/search/)：$0.022/次 · 每页约 48 条结果
- [快手图文作品搜索](https://okdata.online/zh/apis/kuaishou/images/search/)：$0.022/次 · 每页约 20 条帖子
- [快手小店商品详情](https://okdata.online/zh/apis/kuaishou/products/get/)：$0.035/次
- [快手小店店铺资料](https://okdata.online/zh/apis/kuaishou/shops/get/)：$0.012/次
