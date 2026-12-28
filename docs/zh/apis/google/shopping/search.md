# Google 购物搜索 API

> 搜 Google 购物，跨商店比价：商品、现价和原价、卖家店铺、星级、评价数、配送和促销标签。每页约 40 个。

网页版：https://okdata.online/zh/apis/google/shopping/search/

- **接口**：`GET /v1/google/shopping/search`
- **ID**：`google.shopping.search`
- **价格**：$0.012/次 · 每页约 40 个商品
- **返回**：一页约 40 个商品（`data.items`，Product 对象）
- **状态**：预览
- **适合**：选品定价、竞品监控

## 价格

每次调用 $0.012，返回一页，约 40 个商品。抓 1,000 个商品大约要 25 次调用，合计 $0.30。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `query` | string | 是 |  | 关键词，和在平台搜索框里输入的一样。（例：`running shoes`） |
| `country` | string | 否 |  | 从哪个国家搜，两位国家代码（us、gb、de、jp……），结果按这个国家本地化；不填用 Google 默认。（例：`us`） |
| `language` | string | 否 |  | 界面语言，两位语言代码（en、fr、zh-cn……）。（例：`en`） |
| `cursor` | string | 否 |  | 上一次返回的 page.next_cursor，原样传回。每翻一页都是一次单独的调用。 |
| `view` | string: brief / compact / standard / full | 否 | `full` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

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
curl -G "https://api.okdata.online/v1/google/shopping/search" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=running shoes'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/google/shopping/search",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "running shoes"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row["price"], row["currency"], row["sold"], row["title"][:60])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/google/shopping/search');
url.searchParams.set('query', "running shoes");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row.price, row.currency, row.sold, row.title.slice(0, 60));
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "google.shopping.search",
    "query": "running shoes"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Google 购物搜索」看价格区间和销量前五的商品，附链接。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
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
    "capability": "google.shopping.search",
    "result_status": "complete",
    "billing": {
      "amount": "0.012",
      "currency": "USD",
      "balance_after": "9.988"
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

### Google 购物搜索接口多少钱？

每次调用 $0.012，返回一页，约 40 个商品。抓 1,000 个商品大约要 25 次调用，合计 $0.30。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.012 的调用。

### 需要Google账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Google上的公开数据，不会用到你自己的Google账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Google不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Google的其他接口

- [Google 广告透明中心广告主搜索](https://okdata.online/zh/apis/google/advertisers/search/)：$0.005/次 · 每页约 10 个广告主
- [Google 广告主的广告](https://okdata.online/zh/apis/google/advertisers/ads/list/)：$0.005/次 · 每页约 40 条广告
- [Google 网页搜索](https://okdata.online/zh/apis/google/search/)：$0.012/次
- [Google 新闻搜索](https://okdata.online/zh/apis/google/news/search/)：$0.007/次 · 每页约 100 条结果
- [Google 图片搜索](https://okdata.online/zh/apis/google/images/search/)：$0.012/次 · 每页约 20 条结果
- [Google 地图商户搜索](https://okdata.online/zh/apis/google/maps/places/search/)：$0.007/次 · 每页约 20 条结果
- [Google 趋势：当下热搜](https://okdata.online/zh/apis/google/trends/trending/list/)：$0.012/次 · 每页约 100 条榜单
- [Google 搜索联想词](https://okdata.online/zh/apis/google/suggestions/list/)：$0.012/次 · 每页约 15 条榜单
- [Google 视频搜索](https://okdata.online/zh/apis/google/videos/search/)：$0.012/次
- [Google 学术搜索](https://okdata.online/zh/apis/google/scholar/search/)：$0.012/次
- [Google 专利搜索](https://okdata.online/zh/apis/google/patents/search/)：$0.012/次
- [Google 招聘搜索](https://okdata.online/zh/apis/google/jobs/search/)：$0.012/次 · 每页约 10 条结果
- [Google 地图地点详情](https://okdata.online/zh/apis/google/maps/places/get/)：$0.0035/次
- [Google 地图评论](https://okdata.online/zh/apis/google/maps/places/reviews/list/)：$0.0035/次 · 每页约 20 条评价
- [Google 广告详情](https://okdata.online/zh/apis/google/ads/get/)：$0.005/次
- [Google 下架广告](https://okdata.online/zh/apis/google/ads/removed/list/)：$0.19/次 · 每页约 100 条广告
- [Google 下架广告详情](https://okdata.online/zh/apis/google/ads/removed/get/)：$0.035/次
- [Google 选举广告](https://okdata.online/zh/apis/google/ads/political/list/)：$0.016/次 · 每页约 100 条广告
- [Google 选举广告主排行](https://okdata.online/zh/apis/google/advertisers/political/list/)：$0.012/次 · 每页约 100 个广告主
- [Google 广告主资料](https://okdata.online/zh/apis/google/advertisers/get/)：$0.0035/次
- [Google Trends 搜索热度走势](https://okdata.online/zh/apis/google/trends/interest/history/)：$0.022/次 · 每页约 5 条结果
- [Google 新闻头条](https://okdata.online/zh/apis/google/news/headlines/list/)：$0.016/次 · 每页约 20 条结果
- [Google 新闻话题](https://okdata.online/zh/apis/google/news/topics/list/)：$0.007/次 · 每页约 10 条结果
- [Google 新闻分话题](https://okdata.online/zh/apis/google/news/topic_articles/list/)：$0.016/次 · 每页约 20 条结果
- [Google 新闻本地新闻](https://okdata.online/zh/apis/google/news/local/list/)：$0.035/次 · 每页约 20 条结果
- [Google 新闻上某家媒体的报道](https://okdata.online/zh/apis/google/news/publisher/list/)：$0.016/次 · 每页约 20 条结果
- [Google 新闻同一事件的报道](https://okdata.online/zh/apis/google/news/story/list/)：$0.016/次 · 每页约 20 条结果
- [Google 新闻突发](https://okdata.online/zh/apis/google/news/breaking/list/)：$0.016/次 · 每页约 20 条结果
- [Google 新闻：某个人物、公司或地点](https://okdata.online/zh/apis/google/news/entity/list/)：$0.016/次 · 每页约 20 条结果
- [Google 新闻话题分栏](https://okdata.online/zh/apis/google/news/topic_sections/list/)：$0.007/次 · 每页约 10 条结果
- [Google 新闻分栏新闻](https://okdata.online/zh/apis/google/news/section/list/)：$0.016/次 · 每页约 20 条结果
- [Google News 版本列表](https://okdata.online/zh/apis/google/news/editions/list/)：$0.007/次 · 每页约 50 条结果
- [Google 地图搜索联想词](https://okdata.online/zh/apis/google/maps/suggestions/list/)：$0.0025/次 · 每页约 5 条榜单
- [Google Lens 以图搜图](https://okdata.online/zh/apis/google/images/search_by_image/)：$0.007/次 · 每页约 60 条结果
- [Google Trends 分地区搜索热度](https://okdata.online/zh/apis/google/trends/interest/regions/list/)：$0.007/次 · 每页约 50 条结果
