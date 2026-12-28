# 1688 工厂档案 API

> 按会员 ID 查一家 1688 工厂：名称、所在地和服务分，ext 里有地址和经纬度、成立日期、员工数、生产线和设备、厂房面积、产量和年交易额、加工方式、品牌、专利、认证和验厂、合作客户（公司）、回头率、响应率和履约率（百分比）、上榜情况、可定制项、图片和视频，以及工商信息（信用代码、注册资本、类型、经营范围、登记机关）。不含联系方式。

网页版：https://okdata.online/zh/apis/alibaba_1688/factories/get/

- **接口**：`GET /v1/alibaba_1688/get/factory`
- **ID**：`alibaba_1688.get.factory`
- **价格**：$0.0035/次
- **返回**：一个 Shop 对象（`data.item`）
- **状态**：预览
- **适合**：选品定价、竞品监控

## 价格

每次调用 $0.0035，返回一个结果。查 1,000 次共 $3.50。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | 工厂的会员 ID，多数以 b2b- 开头：工厂或店铺结果里的 id，或 1688 商品里的 shop.id。（例：`b2b-2204524020`） |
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
curl -G "https://api.okdata.online/v1/alibaba_1688/get/factory" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=b2b-2204524020'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/alibaba_1688/get/factory",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "b2b-2204524020"},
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
const url = new URL('https://api.okdata.online/v1/alibaba_1688/get/factory');
url.searchParams.set('id', "b2b-2204524020");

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
    "capability": "alibaba_1688.get.factory",
    "id": "b2b-2204524020"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「1688 工厂档案」查一下，总结返回的结果。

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
    "capability": "alibaba_1688.get.factory",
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

### 1688 工厂档案接口多少钱？

每次调用 $0.0035，返回一个结果。查 1,000 次共 $3.50。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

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
- [1688 批发选品](https://okdata.online/zh/apis/alibaba_1688/wholesale/products/search/)：$0.012/次 · 每页约 50 个商品
- [1688 企业采购商城类目](https://okdata.online/zh/apis/alibaba_1688/mall/categories/list/)：$0.007/次 · 每页约 173 条结果
- [1688 企业采购商城商品](https://okdata.online/zh/apis/alibaba_1688/mall/products/list/)：$0.06/次 · 每页约 20 个商品
- [1688 行家精选类目](https://okdata.online/zh/apis/alibaba_1688/expert/categories/list/)：$0.007/次 · 每页约 1288 条结果
- [1688 行家精选](https://okdata.online/zh/apis/alibaba_1688/expert/products/list/)：$0.06/次 · 每页约 10 个商品
- [1688 严选类目](https://okdata.online/zh/apis/alibaba_1688/strict/categories/list/)：$0.007/次 · 每页约 24 条结果
- [1688 严选](https://okdata.online/zh/apis/alibaba_1688/strict/products/list/)：$0.06/次 · 每页约 50 个商品
- [1688 限时拿样](https://okdata.online/zh/apis/alibaba_1688/samples/products/list/)：$0.06/次 · 每页约 10 个商品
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
