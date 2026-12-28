# 京东店铺信息 API

> 按店铺 ID 取京东店铺：店名、链接、店铺 logo、关注人数和店铺评分；tags 标明是否京东自营；ext 里有店铺横幅和是否已关店。店里的商品用 jd.shops.products.list。

网页版：https://okdata.online/zh/apis/jd/shops/get/

- **接口**：`GET /v1/jd/get/shop`
- **ID**：`jd.get.shop`
- **价格**：$0.005/次
- **返回**：一个 Shop 对象（`data.item`）
- **状态**：预览
- **适合**：竞品监控、选品定价

## 价格

每次调用 $0.005，返回一个结果。查 1,000 次共 $5.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | 京东店铺 ID：搜索结果或商品详情里的 shop.id，或 mall.jd.com/index-<id>.html 里的数字。（例：`269027491`） |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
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
curl -G "https://api.okdata.online/v1/jd/get/shop" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=269027491'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/jd/get/shop",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "269027491"},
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
const url = new URL('https://api.okdata.online/v1/jd/get/shop');
url.searchParams.set('id', "269027491");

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
    "capability": "jd.get.shop",
    "id": "269027491"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「京东店铺信息」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
      "id": "b2b-2222843280068b7e78",
      "url": "https://shop425752538.taobao.com",
      "name": "徐州朗安玻璃制品有限公司",
      "logo_url": null,
      "location": "江苏 铜山县",
      "followers": 67063,
      "ratings": {
        "综合体验": 4.7
      },
      "tags": [
        "源头工厂"
      ]
    }
  },
  "warnings": [],
  "meta": {
    "capability": "jd.get.shop",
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

所有错误同一种结构：code、request_id、message 和 message_zh（每个 code 一句固定的话）、charged、retry、retry_after_seconds、param 和 docs_url，具体问题写在 problems 里。请求到了平台的调用出错（查不到、平台失败或超时）时，按这个接口的价格计一次费，charged 为 true，并给出 amount；参数错误这类还没请求到平台的错误不扣费；这个接口的 not_found 至少收 $0.005。只有 settlement_unknown 的扣费结果要查询后才知道。完整列表：https://okdata.online/zh/docs/errors/

## 常见问题

### 京东店铺信息接口多少钱？

每次调用 $0.005，返回一个结果。查 1,000 次共 $5.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 需要京东账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是京东上的公开数据，不会用到你自己的京东账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 京东不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 京东的其他接口

- [京东商品搜索](https://okdata.online/zh/apis/jd/products/search/)：$0.06/次 · 每页约 48 个商品
- [京东商品详情](https://okdata.online/zh/apis/jd/products/get/)：$0.15/次
- [京东商品详情图](https://okdata.online/zh/apis/jd/products/description/get/)：$0.06/次
- [京东查价](https://okdata.online/zh/apis/jd/products/prices/get/)：$0.48/次 · 每页约 1 个商品
- [京东店铺商品](https://okdata.online/zh/apis/jd/shops/products/list/)：$0.075/次 · 每页约 24 个商品
- [京东热搜词](https://okdata.online/zh/apis/jd/trends/list/)：$0.007/次 · 每页约 14 条榜单
- [京东商品类目](https://okdata.online/zh/apis/jd/categories/list/)：$0.007/次 · 每页约 233 条结果
- [京东商品问答](https://okdata.online/zh/apis/jd/products/questions/list/)：$0.005/次 · 每页约 10 条评论
- [京东问题的全部回答](https://okdata.online/zh/apis/jd/questions/answers/list/)：$0.005/次 · 每页约 10 条评论
- [京东商品评价概览](https://okdata.online/zh/apis/jd/products/review_summary/get/)：$0.035/次
- [京东搜索联想词](https://okdata.online/zh/apis/jd/suggestions/list/)：$0.007/次 · 每页约 13 条榜单
- [京东商品评价](https://okdata.online/zh/apis/jd/products/reviews/list/)：$0.035/次 · 每页约 10 条评价
