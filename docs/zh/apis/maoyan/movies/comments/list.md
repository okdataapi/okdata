# 猫眼影片短评 API

> 猫眼上某部影片的短评，默认最新的在前、每页 15 条，最多能翻到最新的约 1000 条；sort 选 hot 时一次给出猫眼的 10 条热门短评。每条有内容、5 星制星级（猫眼 10 分制评分除以 2）、时间和点赞数，猫眼标为购票用户的 verified_purchase 为 true；ext 里有 10 分制评分、回复数、是否标了剧透和标签。不含评论者信息。

网页版：https://okdata.online/zh/apis/maoyan/movies/comments/list/

- **接口**：`GET /v1/maoyan/list/movie_comments`
- **ID**：`maoyan.list.movie_comments`
- **价格**：$0.035/次 · 每页约 15 条评价
- **返回**：一页约 15 条评价（`data.items`，Review 对象）
- **状态**：预览
- **适合**：口碑分析、竞品监控

## 价格

每次调用 $0.035，返回一页，约 15 条评价。抓 1,000 条评价大约要 67 次调用，合计 $2.345。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 否 |  | 猫眼影片 ID（影片列表和搜索结果里的 id）。id 和 url 二选一。（例：`1552906`） |
| `url` | string | 否 |  | 分享链接或网页地址，会从中解析出 ID。（例：`https://m.maoyan.com/movie/1552906`） |
| `sort` | string: latest / hot | 否 | `latest` | latest：最新的在前（默认）；hot：猫眼的 10 条热门短评，只有一页。 |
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
curl -G "https://api.okdata.online/v1/maoyan/list/movie_comments" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=1552906'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/maoyan/list/movie_comments",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "1552906"},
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
const url = new URL('https://api.okdata.online/v1/maoyan/list/movie_comments');
url.searchParams.set('id', "1552906");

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
    "capability": "maoyan.list.movie_comments",
    "id": "1552906"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「猫眼影片短评」读前两页评价，总结买家满意和不满意的地方。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "1231735382",
        "product_id": "1552906",
        "rating": 5,
        "text": "节奏紧凑，两个小时一点不拖，痕检的细节拍得很用心。",
        "translation": "Great grinder, the espresso comes out much better.",
        "published_at": "2026-12-20T12:25:33Z",
        "author_name": null,
        "variant": null,
        "images": null,
        "likes": 9,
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
    "capability": "maoyan.list.movie_comments",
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

### 猫眼影片短评接口多少钱？

每次调用 $0.035，返回一页，约 15 条评价。抓 1,000 条评价大约要 67 次调用，合计 $2.345。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.035 的调用。

### 需要猫眼账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是猫眼上的公开数据，不会用到你自己的猫眼账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 猫眼不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 猫眼的其他接口

- [猫眼城市列表](https://okdata.online/zh/apis/maoyan/cities/list/)：$0.007/次 · 每页约 1174 条结果
- [猫眼正在热映](https://okdata.online/zh/apis/maoyan/movies/showing/list/)：$0.06/次 · 每页约 86 条结果
- [猫眼即将上映](https://okdata.online/zh/apis/maoyan/movies/upcoming/list/)：$0.48/次 · 每页约 128 条结果
- [猫眼最受期待榜](https://okdata.online/zh/apis/maoyan/movies/anticipated/list/)：$0.035/次 · 每页约 10 条结果
- [猫眼影视搜索](https://okdata.online/zh/apis/maoyan/movies/search/)：$0.06/次 · 每页约 20 条结果
- [猫眼影片详情](https://okdata.online/zh/apis/maoyan/movies/get/)：$0.035/次
- [猫眼影片排片日期](https://okdata.online/zh/apis/maoyan/movies/dates/list/)：$0.007/次 · 每页约 14 条结果
- [猫眼影片的放映影院](https://okdata.online/zh/apis/maoyan/movies/cinemas/list/)：$0.06/次 · 每页约 100 条结果
- [猫眼影片影院筛选项](https://okdata.online/zh/apis/maoyan/movies/cinemas/filters/list/)：$0.007/次 · 每页约 566 条结果
- [猫眼城市影院列表](https://okdata.online/zh/apis/maoyan/cinemas/list/)：$0.06/次 · 每页约 100 条结果
- [猫眼影院筛选项](https://okdata.online/zh/apis/maoyan/cinemas/filters/list/)：$0.007/次 · 每页约 589 条结果
- [猫眼影院场次和票价](https://okdata.online/zh/apis/maoyan/cinemas/get/)：$0.035/次
- [猫眼单日票房榜](https://okdata.online/zh/apis/maoyan/box_office/daily/list/)：$0.24/次 · 每页约 155 条结果
- [猫眼实时票房](https://okdata.online/zh/apis/maoyan/box_office/realtime/list/)：$0.15/次 · 每页约 102 条结果
- [猫眼影片逐日票房](https://okdata.online/zh/apis/maoyan/box_office/movies/history/)：$0.06/次 · 每页约 30 条结果
