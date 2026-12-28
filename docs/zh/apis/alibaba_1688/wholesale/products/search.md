# 1688 批发选品 API

> 按关键词、类目或两者一起找 1688 批发选品，每页 50 个。每个商品：ID、标题、价格（元）、图片和店铺；sold 是月销量，ext 里有近 30 天代发件数、回头率（百分比）、质量分、24 和 48 小时揽收率、支持的密文面单平台、是否代发包邮、先采后付和商家类目排名。可用 alibaba_1688.list.dropship_filters 里的筛选项、价格区间和排序缩小范围。

网页版：https://okdata.online/zh/apis/alibaba_1688/wholesale/products/search/

- **接口**：`GET /v1/alibaba_1688/search/wholesale_products`
- **ID**：`alibaba_1688.search.wholesale_products`
- **价格**：$0.012/次 · 每页约 50 个商品
- **返回**：一页约 50 个商品（`data.items`，Product 对象）
- **状态**：预览
- **适合**：选品定价

## 价格

每次调用 $0.012，返回一页，约 50 个商品。抓 1,000 个商品大约要 20 次调用，合计 $0.24。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `query` | string | 否 |  | 中文关键词，最多 60 个字。query 和 category_id 至少给一个。（例：`保温杯`） |
| `category_id` | string | 否 |  | alibaba_1688.list.dropship_categories 里最细一级的类目 ID。query 和 category_id 至少给一个。（例：`122210007`） |
| `filters` | string | 否 |  | 最多 12 个 alibaba_1688.list.dropship_filters 里的筛选项 ID，用逗号分隔。（例：`industry_offer_tags:441218`） |
| `sort` | string: default / price_asc / price_desc / dropship_sales_30d / dropship_sales_7d / newest | 否 | `default` | 综合排序（默认）、价格从低到高或从高到低、近 30 天或 7 天代发件数最多，或最新上架。 |
| `price_min` | string | 否 |  | 最低价（元），含。（例：`10`） |
| `price_max` | string | 否 |  | 最高价（元），含。（例：`50`） |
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
curl "https://api.okdata.online/v1/alibaba_1688/search/wholesale_products" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/alibaba_1688/search/wholesale_products",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={},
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
const url = new URL('https://api.okdata.online/v1/alibaba_1688/search/wholesale_products');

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
    "capability": "alibaba_1688.search.wholesale_products"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「1688 批发选品」看价格区间和销量前五的商品，附链接。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "1083411694147",
        "url": "https://detail.1688.com/offer/1083411694147.html",
        "title": "跨境户外露营迷你便携手摇咖啡研磨器",
        "price": 9.8,
        "original_price": null,
        "currency": "CNY",
        "sold": 100,
        "rating": 5,
        "reviews": null,
        "images": [
          "https://cdn.example.com/product/1.jpg"
        ],
        "shop": {
          "id": "b2b-2222843280068b7e78",
          "name": "徐州朗安玻璃制品有限公司",
          "url": "http://shop058381625t017.1688.com"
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
    "capability": "alibaba_1688.search.wholesale_products",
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

### 1688 批发选品接口多少钱？

每次调用 $0.012，返回一页，约 50 个商品。抓 1,000 个商品大约要 20 次调用，合计 $0.24。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.012 的调用。

### 需要1688账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是1688上的公开数据，不会用到你自己的1688账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 1688不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 1688的其他接口

- [1688 商品搜索](https://okdata.online/zh/apis/alibaba_1688/products/search/)：$0.035/次 · 每页约 20 个商品
- [1688 商品详情](https://okdata.online/zh/apis/alibaba_1688/products/get/)：$0.035/次
- [1688 商品评价](https://okdata.online/zh/apis/alibaba_1688/products/reviews/list/)：$0.035/次 · 每页约 10 条评价
- [1688 店铺商品](https://okdata.online/zh/apis/alibaba_1688/shops/products/list/)：$0.035/次 · 每页约 20 个商品
- [1688 以图搜货](https://okdata.online/zh/apis/alibaba_1688/products/search_by_image/)：$0.035/次 · 每页约 20 个商品
- [1688 跨境商品搜索](https://okdata.online/zh/apis/alibaba_1688/cross_border/products/search/)：$0.035/次 · 每页约 20 个商品
- [1688 跨境以图搜货](https://okdata.online/zh/apis/alibaba_1688/cross_border/products/search_by_image/)：$0.035/次 · 每页约 20 个商品
- [1688 找工厂](https://okdata.online/zh/apis/alibaba_1688/factories/search/)：$0.035/次 · 每页约 20 条结果
- [1688 类目](https://okdata.online/zh/apis/alibaba_1688/categories/list/)：$0.035/次 · 每页约 52 条结果
- [1688 类目商品](https://okdata.online/zh/apis/alibaba_1688/categories/products/list/)：$0.035/次 · 每页约 20 个商品
- [1688 供应商资料](https://okdata.online/zh/apis/alibaba_1688/shops/get/)：$0.035/次
- [1688 店铺分类](https://okdata.online/zh/apis/alibaba_1688/shops/categories/list/)：$0.035/次 · 每页约 10 条结果
- [1688 运费](https://okdata.online/zh/apis/alibaba_1688/products/shipping/get/)：$0.035/次
- [1688 图片上传（以图搜货用）](https://okdata.online/zh/apis/alibaba_1688/images/upload/)：$0.035/次
- [1688 商品详情图](https://okdata.online/zh/apis/alibaba_1688/products/detail_images/get/)：$0.035/次
- [1688 珠峰榜商家排行](https://okdata.online/zh/apis/alibaba_1688/shops/rankings/list/)：$0.06/次 · 每页约 50 条结果
- [1688 珠峰榜类目](https://okdata.online/zh/apis/alibaba_1688/shops/rankings/categories/list/)：$0.007/次 · 每页约 340 条结果
- [1688 一件代发选品](https://okdata.online/zh/apis/alibaba_1688/dropship/products/search/)：$0.06/次 · 每页约 50 个商品
- [1688 跨境选品](https://okdata.online/zh/apis/alibaba_1688/cross_border/products/list/)：$0.028/次 · 每页约 30 个商品
- [1688 跨境推荐](https://okdata.online/zh/apis/alibaba_1688/cross_border/recommendations/list/)：$0.06/次 · 每页约 30 个商品
- [1688 一件代发筛选项](https://okdata.online/zh/apis/alibaba_1688/dropship/filters/list/)：$0.007/次 · 每页约 34 条结果
- [1688 一件代发类目](https://okdata.online/zh/apis/alibaba_1688/dropship/categories/list/)：$0.007/次 · 每页约 30 条结果
- [1688 企业采购商城类目](https://okdata.online/zh/apis/alibaba_1688/mall/categories/list/)：$0.007/次 · 每页约 173 条结果
- [1688 企业采购商城商品](https://okdata.online/zh/apis/alibaba_1688/mall/products/list/)：$0.06/次 · 每页约 20 个商品
- [1688 行家精选类目](https://okdata.online/zh/apis/alibaba_1688/expert/categories/list/)：$0.007/次 · 每页约 1288 条结果
- [1688 行家精选](https://okdata.online/zh/apis/alibaba_1688/expert/products/list/)：$0.06/次 · 每页约 10 个商品
- [1688 严选类目](https://okdata.online/zh/apis/alibaba_1688/strict/categories/list/)：$0.007/次 · 每页约 24 条结果
- [1688 严选](https://okdata.online/zh/apis/alibaba_1688/strict/products/list/)：$0.06/次 · 每页约 50 个商品
- [1688 限时拿样](https://okdata.online/zh/apis/alibaba_1688/samples/products/list/)：$0.06/次 · 每页约 10 个商品
- [1688 工厂档案](https://okdata.online/zh/apis/alibaba_1688/factories/get/)：$0.0035/次
- [1688 工厂评价](https://okdata.online/zh/apis/alibaba_1688/factories/reviews/list/)：$0.035/次 · 每页约 10 条评价
- [1688 金牌制造工厂](https://okdata.online/zh/apis/alibaba_1688/factories/gold/list/)：$0.06/次 · 每页约 20 条结果
- [1688 金牌制造类目](https://okdata.online/zh/apis/alibaba_1688/factories/gold/categories/list/)：$0.007/次 · 每页约 40 条结果
- [1688 工厂排行榜](https://okdata.online/zh/apis/alibaba_1688/factories/rankings/list/)：$0.06/次 · 每页约 20 条结果
- [1688 工厂榜单目录](https://okdata.online/zh/apis/alibaba_1688/factories/rankings/categories/list/)：$0.007/次 · 每页约 28 条结果
- [1688 找工厂推荐](https://okdata.online/zh/apis/alibaba_1688/factories/recommended/list/)：$0.06/次 · 每页约 20 条结果
- [1688 找工厂筛选项](https://okdata.online/zh/apis/alibaba_1688/factories/filters/list/)：$0.007/次 · 每页约 450 条结果
- [1688 相似工厂](https://okdata.online/zh/apis/alibaba_1688/factories/similar/list/)：$0.06/次 · 每页约 15 条结果
- [1688 必采好店榜](https://okdata.online/zh/apis/alibaba_1688/shops/picks/list/)：$0.06/次 · 每页约 12 条结果
- [1688 必采好店榜类目](https://okdata.online/zh/apis/alibaba_1688/shops/picks/categories/list/)：$0.007/次 · 每页约 2322 条结果
- [1688 商品评价概览](https://okdata.online/zh/apis/alibaba_1688/products/review_summary/get/)：$0.0035/次
- [1688 定制货盘类目](https://okdata.online/zh/apis/alibaba_1688/custom/categories/list/)：$0.007/次 · 每页约 48 条结果
- [1688 定制货盘](https://okdata.online/zh/apis/alibaba_1688/custom/products/list/)：$0.009/次 · 每页约 20 个商品
- [1688 热搜词](https://okdata.online/zh/apis/alibaba_1688/trends/list/)：$0.007/次 · 每页约 10 条榜单
- [1688 搜索联想词](https://okdata.online/zh/apis/alibaba_1688/suggestions/list/)：$0.012/次 · 每页约 14 条榜单
