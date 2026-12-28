# 大众点评热门榜 API

> 大众点评的一个热门榜（某个城市、区或商圈里某类店的排行，比如某区打卡最多的火锅），按名次每页 18 家：店名、链接、品类、5 分制评分、人均和上榜理由；ext 里有商圈、榜单依据（比如近 7 天打卡人数）、收藏数和是否已歇业。

网页版：https://okdata.online/zh/apis/dianping/rankings/shops/list/

- **接口**：`GET /v1/dianping/list/ranking_shops`
- **ID**：`dianping.list.ranking_shops`
- **价格**：$0.06/次 · 每页约 18 条结果
- **返回**：一页约 18 条结果（`data.items`，Place 对象）
- **状态**：预览
- **适合**：竞品监控、热点研究

## 价格

每次调用 $0.06，返回一页，约 18 条结果。抓 1,000 条结果大约要 56 次调用，合计 $3.36。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | 哪个榜：dianping.get.shop 的 ext 里或 dianping.list.ranking_areas 给的 rank_key，或带 rankKey= 的榜单链接。（例：`5bbf3e2e3e28991f39078736bbf9647bf3fea9d10f7865e48494b1e037872f0d`） |
| `cursor` | string | 否 |  | 上一次返回的 page.next_cursor，原样传回。每翻一页都是一次单独的调用。 |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Place](https://okdata.online/zh/docs/objects/place/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | string | 地点在平台上的 ID（Google 地图上是 Google 的地点 ID）。 |
| `name` | string | 商户名称。 |
| `url` | string \| null | 平台上的地点页。 |
| `category` | string \| null | 主类别，平台原文。 |
| `categories` | string[] \| null | 所有类别。 |
| `address` | string \| null | 地址。 |
| `phone` | string \| null | 商户电话。 |
| `website` | string \| null | 商户官网。 |
| `rating` | number \| null | 平均星级，1 到 5。 |
| `reviews` | integer \| null | 评价数。 |
| `price_level` | string \| null | 价位（如「$$」），平台显示的话。 |
| `latitude` | number \| null | 纬度。 |
| `longitude` | number \| null | 经度。 |
| `hours` | object \| null | 按星期的营业时间，Google 原文。 |
| `open_state` | string \| null | 抓取时是否营业，Google 原文。 |
| `description` | string \| null | 平台对该地点的简介。 |
| `thumbnail_url` | string \| null | 照片。 |
| `rank` | integer \| null | 在结果里的位置，从 1 开始。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/dianping/list/ranking_shops" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=5bbf3e2e3e28991f39078736bbf9647bf3fea9d10f7865e48494b1e037872f0d'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/dianping/list/ranking_shops",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "5bbf3e2e3e28991f39078736bbf9647bf3fea9d10f7865e48494b1e037872f0d"},
    timeout=60,
)
body = resp.json()
if body["code"] != "ok":
    raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")

for row in body["data"]["items"]:
    print(row)
print("cost: $" + body["meta"]["billing"]["amount"])
```

### TypeScript

```ts
const url = new URL('https://api.okdata.online/v1/dianping/list/ranking_shops');
url.searchParams.set('id', "5bbf3e2e3e28991f39078736bbf9647bf3fea9d10f7865e48494b1e037872f0d");

const res = await fetch(url, {
  headers: {
    Authorization: `Bearer ${process.env.OKDATA_API_KEY}`,
  },
});
const body = await res.json();
if (body.code !== 'ok') throw new Error(`${body.code}: ${body.message}`);

for (const row of body.data.items) {
  console.log(row);
}
console.log('cost: $' + body.meta.billing.amount);
```

### MCP

```json
{
  "name": "call",
  "arguments": {
    "capability": "dianping.list.ranking_shops",
    "id": "5bbf3e2e3e28991f39078736bbf9647bf3fea9d10f7865e48494b1e037872f0d"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「大众点评热门榜」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "57770318",
        "name": "阿东永安粿条",
        "url": "https://www.dianping.com/shop/57770318",
        "category": "快餐简餐",
        "categories": [
          "快餐简餐"
        ],
        "address": null,
        "phone": null,
        "website": null,
        "rating": 4,
        "reviews": null,
        "price_level": "¥27/人",
        "latitude": 26.393961,
        "longitude": 117.791512,
        "hours": {
          "monday": "7 AM–12 AM"
        },
        "open_state": "营业中",
        "description": null,
        "thumbnail_url": null,
        "rank": null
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
    "capability": "dianping.list.ranking_shops",
    "result_status": "complete",
    "billing": {
      "amount": "0.06",
      "currency": "USD",
      "balance_after": "9.94"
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

### 大众点评热门榜接口多少钱？

每次调用 $0.06，返回一页，约 18 条结果。抓 1,000 条结果大约要 56 次调用，合计 $3.36。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.06 的调用。

### 需要大众点评账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是大众点评上的公开数据，不会用到你自己的大众点评账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 大众点评不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 大众点评的其他接口

- [大众点评店铺详情](https://okdata.online/zh/apis/dianping/shops/get/)：$0.007/次
- [大众点评按店名找店铺](https://okdata.online/zh/apis/dianping/shops/search/)：$0.06/次 · 每页约 5 条结果
- [大众点评探店笔记](https://okdata.online/zh/apis/dianping/notes/get/)：$0.035/次
- [大众点评必吃榜](https://okdata.online/zh/apis/dianping/must_eat/shops/list/)：$0.06/次 · 每页约 157 条结果
- [大众点评必吃榜城市](https://okdata.online/zh/apis/dianping/must_eat/cities/list/)：$0.007/次 · 每页约 264 条结果
- [大众点评必玩榜](https://okdata.online/zh/apis/dianping/must_play/places/list/)：$0.06/次 · 每页约 101 条结果
- [大众点评必玩榜城市](https://okdata.online/zh/apis/dianping/must_play/cities/list/)：$0.007/次 · 每页约 230 条结果
- [大众点评必住榜](https://okdata.online/zh/apis/dianping/must_stay/hotels/list/)：$0.06/次 · 每页约 47 条结果
- [大众点评必住榜城市](https://okdata.online/zh/apis/dianping/must_stay/cities/list/)：$0.007/次 · 每页约 33 条结果
- [大众点评热门榜分区](https://okdata.online/zh/apis/dianping/rankings/areas/list/)：$0.007/次 · 每页约 10 条结果
