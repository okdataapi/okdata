# 快手小店商品详情 API

> 按商品 ID 或 app.kwaixiaodian.com 链接取一个快手小店商品：标题、链接、价格（元，有划线价时带划线价）、销量和评价人数、主图，以及所属店铺的卖家 ID、店名和链接（shop.id 可传给 kuaishou.get.shop）。快手会把大数取整（如 237.6万），ext.sold_estimated、ext.reviews_estimated 为 true 时即取整过。ext 里还有卖点、几条评价摘录（只有文字），以及店铺头像、店铺体验分和等级、快手写法的店铺销量和粉丝数（如 1564.3万）。不含各规格价格、库存和评分。商品 ID 即 kuaishou.live.products.trending 结果里的 id。

网页版：https://okdata.online/zh/apis/kuaishou/products/get/

- **接口**：`GET /v1/kuaishou/get/product`
- **ID**：`kuaishou.get.product`
- **价格**：$0.035/次
- **返回**：一个 Product 对象（`data.item`）
- **状态**：预览
- **适合**：选品定价、竞品监控

## 价格

每次调用 $0.035，返回一个结果。查 1,000 次共 $35.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | 商品 ID（一串数字，即 kuaishou.live.products.trending 结果里的 id），或它的 app.kwaixiaodian.com 链接。（例：`3853620558032`） |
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
curl -G "https://api.okdata.online/v1/kuaishou/get/product" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=3853620558032'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/kuaishou/get/product",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "3853620558032"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

row = body["data"]["item"]
print(row["price"], row["currency"], row["sold"], row["title"][:60])
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/kuaishou/get/product');
url.searchParams.set('id', "3853620558032");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

const row = body.data.item;
console.log(row.price, row.currency, row.sold, row.title.slice(0, 60));
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "kuaishou.get.product",
    "id": "3853620558032"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「快手小店商品详情」看价格区间和销量前五的商品，附链接。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "item": {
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
  },
  "warnings": [],
  "meta": {
    "capability": "kuaishou.get.product",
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

### 快手小店商品详情接口多少钱？

每次调用 $0.035，返回一个结果。查 1,000 次共 $35.00。请求到了平台的查询，查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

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
- [快手小店商品带图评价](https://okdata.online/zh/apis/kuaishou/products/reviews/list/)：$0.035/次 · 每页约 10 条评价
- [快手小店店铺资料](https://okdata.online/zh/apis/kuaishou/shops/get/)：$0.012/次
