# 亚马逊达人店铺 API

> 达人在亚马逊上的店铺（amazon.com/shop/<名称>）：店铺名、亚马逊标注的 Top creator 标签（tags），ext 里有首页的推荐清单（标题、商品数、链接）、热门推荐商品（ASIN、价格、折扣、图片、链接）和合集（标题、内容数、链接）。链接去掉了达人的推广标记。

网页版：https://okdata.online/zh/apis/amazon/creators/storefront/get/

- **接口**：`GET /v1/amazon/get/creator_storefront`
- **ID**：`amazon.get.creator_storefront`
- **价格**：$0.005/次
- **返回**：一个 Shop 对象（`data.item`）
- **状态**：预览
- **适合**：找博主、选品定价

## 价格

每次调用 $0.005，返回一个结果。查 1,000 次共 $5.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `url` | string | 是 |  | 店铺链接 https://www.amazon.com/shop/<名称>。（例：`https://www.amazon.com/shop/sydneydelrey`） |
| `view` | string: brief / compact / standard / full | 否 | `full` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Shop](https://okdata.online/zh/docs/objects/shop/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 店铺或供应商 ID：淘宝是卖家 ID，1688 是会员 ID（b2b-…）。 |
| `url` | string \| null | 店铺页面。 |
| `name` | string | 店铺名或公司名。 |
| `logo_url` | string \| null | 店铺 logo。 |
| `location` | string \| null | 所在地，以商城显示为准。 |
| `followers` | integer \| null | 关注或收藏店铺的人数。 |
| `ratings` | object \| null | 商城给店铺的各项评分，按显示的名称，数值（5.0、4.7）。 |
| `tags` | string[] \| null | 商城给店铺的标签：工厂、旗舰店、入驻年限、服务等。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/amazon/get/creator_storefront" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://www.amazon.com/shop/sydneydelrey'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/amazon/get/creator_storefront",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"url": "https://www.amazon.com/shop/sydneydelrey"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row)
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/amazon/get/creator_storefront');
url.searchParams.set('url', "https://www.amazon.com/shop/sydneydelrey");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row);
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "amazon.get.creator_storefront",
    "url": "https://www.amazon.com/shop/sydneydelrey"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「亚马逊达人店铺」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "trailkit",
      "url": "https://www.amazon.com/shop/trailkit",
      "name": "Trail Kit",
      "logo_url": null,
      "location": null,
      "followers": null,
      "ratings": null,
      "tags": [
        "Top creator"
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "amazon.get.creator_storefront",
    "result_status": "complete",
    "billing": {
      "amount": "0.005",
      "currency": "USD",
      "balance_after": "9.995"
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

### 亚马逊达人店铺接口多少钱？

每次调用 $0.005，返回一个结果。查 1,000 次共 $5.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 可以直接传分享链接吗？

可以。把链接放进 url 参数，okdata 会从中解析出 ID，短链接也行。

### 需要亚马逊账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是亚马逊上的公开数据，不会用到你自己的亚马逊账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 亚马逊不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 亚马逊的其他接口

- [亚马逊商品搜索](https://okdata.online/zh/apis/amazon/products/search/)：$0.022/次 · 每页约 48 个商品
- [亚马逊商品详情](https://okdata.online/zh/apis/amazon/products/get/)：$0.022/次
- [亚马逊商品评论](https://okdata.online/zh/apis/amazon/products/reviews/list/)：$0.022/次 · 每页约 10 条评价
- [亚马逊畅销榜](https://okdata.online/zh/apis/amazon/bestsellers/list/)：$0.022/次 · 每页约 50 个商品
- [亚马逊类目商品](https://okdata.online/zh/apis/amazon/categories/products/list/)：$0.035/次 · 每页约 48 个商品
- [Amazon 商品卖家报价](https://okdata.online/zh/apis/amazon/products/offers/list/)：$0.016/次 · 每页约 10 条结果
- [Amazon 卖家在售商品](https://okdata.online/zh/apis/amazon/sellers/products/list/)：$0.022/次 · 每页约 16 个商品
- [Amazon 商品库存](https://okdata.online/zh/apis/amazon/products/stock/get/)：$0.016/次
- [Amazon 关键词搜索量](https://okdata.online/zh/apis/amazon/keywords/volume/list/)：$0.028/次 · 每页约 20 条结果
- [亚马逊商品排名关键词](https://okdata.online/zh/apis/amazon/products/keywords/list/)：$0.60/次 · 每页约 20 条结果
- [亚马逊多个商品的共同关键词](https://okdata.online/zh/apis/amazon/keywords/intersections/list/)：$0.028/次 · 每页约 100 条结果
- [亚马逊卖家反馈](https://okdata.online/zh/apis/amazon/sellers/reviews/list/)：$0.0035/次 · 每页约 5 条评价
- [亚马逊今日特价](https://okdata.online/zh/apis/amazon/deals/list/)：$0.0025/次 · 每页约 30 个商品
- [亚马逊搜索联想词](https://okdata.online/zh/apis/amazon/suggestions/list/)：$0.0025/次 · 每页约 10 条榜单
- [亚马逊畅销榜类目](https://okdata.online/zh/apis/amazon/bestsellers/categories/list/)：$0.0025/次 · 每页约 40 条结果
- [亚马逊商品评价概览](https://okdata.online/zh/apis/amazon/products/review_summary/get/)：$0.035/次
- [亚马逊卖家资料](https://okdata.online/zh/apis/amazon/sellers/get/)：$0.0025/次
