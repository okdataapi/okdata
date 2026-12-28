# Google Play 开发者的应用 API

> 某个开发者在 Google Play 上的全部应用，按开发者 ID 或准确名称查，每页最多 100 个：名称、价格、星级、安装量、分类、内容分级、图标和简介。

网页版：https://okdata.online/zh/apis/google_play/developers/apps/list/

- **接口**：`GET /v1/google_play/list/developer_apps`
- **ID**：`google_play.list.developer_apps`
- **价格**：$0.005/次 · 每页约 50 个商品
- **返回**：一页约 50 个商品（`data.items`，Product 对象）
- **状态**：预览
- **适合**：竞品监控、选品定价

## 价格

每次调用 $0.005，返回一页，约 50 个商品。抓 1,000 个商品大约要 20 次调用，合计 $0.10。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 否 |  | 开发者 ID（一串数字），即 Google Play 开发者链接（…/store/apps/dev?id=…）里 id= 后面的部分。id 和 name 二选一。（例：`5700313618786177705`） |
| `name` | string | 否 |  | 和商店显示完全一致的开发者名称。id 和 name 二选一。（例：`Google LLC`） |
| `country` | string: us / gb / de / fr / jp / kr / in / br / id / mx / ca / au | 否 | `us` | 哪个国家/地区的 Google Play：us（默认）、gb、de、jp 等。价格和评分随之变化。 |
| `language` | string: en / zh / ja / ko / de / fr / es / pt / id / ru / ar | 否 | `en` | 商店文字的语言：en（默认）、zh、ja 等。 |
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
curl -G "https://api.okdata.online/v1/google_play/list/developer_apps" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=5700313618786177705'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/google_play/list/developer_apps",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "5700313618786177705"},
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
const url = new URL('https://api.okdata.online/v1/google_play/list/developer_apps');
url.searchParams.set('id', "5700313618786177705");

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
    "capability": "google_play.list.developer_apps",
    "id": "5700313618786177705"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「Google Play 开发者的应用」看价格区间和销量前五的商品，附链接。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "com.spotify.music",
        "url": "https://play.google.com/store/apps/details?id=com.spotify.music",
        "title": "Spotify: Music and Podcasts",
        "price": 0,
        "original_price": null,
        "currency": "USD",
        "sold": null,
        "rating": 4.35,
        "reviews": 1860036,
        "images": [
          "https://cdn.example.com/product/1.jpg"
        ],
        "shop": {
          "id": "Spotify AB",
          "name": "Spotify AB",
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
    "capability": "google_play.list.developer_apps",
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

### Google Play 开发者的应用接口多少钱？

每次调用 $0.005，返回一页，约 50 个商品。抓 1,000 个商品大约要 20 次调用，合计 $0.10。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.005 的调用。

### 需要Google Play账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是Google Play上的公开数据，不会用到你自己的Google Play账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### Google Play不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## Google Play的其他接口

- [Google Play 应用搜索](https://okdata.online/zh/apis/google_play/apps/search/)：$0.0035/次 · 每页约 20 个商品
- [Google Play 应用详情](https://okdata.online/zh/apis/google_play/apps/get/)：$0.0035/次
- [Google Play 用户评论](https://okdata.online/zh/apis/google_play/apps/reviews/list/)：$0.0035/次 · 每页约 40 条评价
- [Google Play 热门榜](https://okdata.online/zh/apis/google_play/charts/apps/list/)：$0.007/次 · 每页约 200 个商品
- [Google Play 相似应用](https://okdata.online/zh/apis/google_play/apps/related/)：$0.007/次 · 每页约 50 个商品
- [Google Play 数据安全](https://okdata.online/zh/apis/google_play/apps/data_safety/get/)：$0.007/次
- [Google Play 应用权限](https://okdata.online/zh/apis/google_play/apps/permissions/get/)：$0.007/次
- [Google Play 图书详情](https://okdata.online/zh/apis/google_play/books/get/)：$0.007/次
- [Google Play 图书评论](https://okdata.online/zh/apis/google_play/books/reviews/list/)：$0.035/次 · 每页约 1000 条评价
- [Google Play 图书分类](https://okdata.online/zh/apis/google_play/books/categories/list/)：$0.007/次 · 每页约 70 条结果
- [Google Play 分类图书](https://okdata.online/zh/apis/google_play/categories/books/list/)：$0.007/次 · 每页约 100 个商品
- [Google Play 搜索联想词](https://okdata.online/zh/apis/google_play/suggestions/list/)：$0.016/次 · 每页约 5 条榜单
