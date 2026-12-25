# 百度地图地点搜索 API

> 在百度地图上按城市（可只看某个区县）和关键词搜商户和地点，每页 10 个，一次搜索最多约 200 个：ID、名称、链接、分类（categories 为分类路径）、地址、电话、坐标（latitude、longitude 为 GCJ-02 坐标，即高德、腾讯地图用的那套；ext 里有百度自己的 BD-09 坐标）、评论数和图片；ext 里有省、市、区县、街道、行政区划代码、页面写的营业时间、标签和更多图片。ID 可传给 baidu.get.map_place。

网页版：https://okdata.online/zh/apis/baidu/maps/places/search/

- **接口**：`GET /v1/baidu/search/map_places`
- **ID**：`baidu.search.map_places`
- **价格**：$0.012/次 · 每页约 10 条结果
- **返回**：一页约 10 条结果（`data.items`，Place 对象）
- **状态**：预览
- **适合**：竞品监控、选品定价

## 价格

每次调用 $0.012，返回一页，约 10 条结果。抓 1,000 条结果大约要 100 次调用，合计 $1.20。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `query` | string | 是 |  | 要找什么，用中文，如 星巴克、美容院，最多 200 个字符。（例：`星巴克`） |
| `city` | string | 是 |  | 城市中文名，如 广州；县级市也可以。（例：`广州`） |
| `region` | string | 否 |  | 只看城市里的一个区县，用中文，如 天河区；不填为全市。（例：`天河区`） |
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
curl -G "https://api.okdata.online/v1/baidu/search/map_places" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=星巴克' \
  --data-urlencode 'city=广州'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/baidu/search/map_places",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"query": "星巴克", "city": "广州"},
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
const url = new URL('https://api.okdata.online/v1/baidu/search/map_places');
url.searchParams.set('query', "星巴克");
url.searchParams.set('city', "广州");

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
    "capability": "baidu.search.map_places",
    "query": "星巴克",
    "city": "广州"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「百度地图地点搜索」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "ChIJTWZhRFW1RIYRrdGa7DPzT7w",
        "name": "Mozart's Coffee Roasters",
        "url": "https://www.google.com/maps/place/?q=place_id:ChIJTWZhRFW1RIYRrdGa7DPzT7w",
        "category": "Coffee shop",
        "categories": [
          "Coffee shop",
          "Espresso bar"
        ],
        "address": "3825 Lake Austin Blvd, Austin, TX 78703",
        "phone": "+15124772900",
        "website": "https://mozartscoffee.com/",
        "rating": 4.5,
        "reviews": 11042,
        "price_level": null,
        "latitude": 30.2954696,
        "longitude": -97.7839512,
        "hours": {
          "monday": "7 AM–12 AM"
        },
        "open_state": "Open · Closes 12 AM",
        "description": "Lakeside coffee and desserts, beans roasted on site.",
        "thumbnail_url": null,
        "rank": 1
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
    "capability": "baidu.search.map_places",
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

### 百度地图地点搜索接口多少钱？

每次调用 $0.012，返回一页，约 10 条结果。抓 1,000 条结果大约要 100 次调用，合计 $1.20。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.012 的调用。

### 需要百度账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是百度上的公开数据，不会用到你自己的百度账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 百度不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 百度的其他接口

- [百度指数关键词搜索指数](https://okdata.online/zh/apis/baidu/index/keywords/history/)：$0.075/次
- [百度贴吧热议榜](https://okdata.online/zh/apis/baidu/tieba/trends/list/)：$0.035/次 · 每页约 30 条榜单
- [百度收录量查询](https://okdata.online/zh/apis/baidu/get/site_index/)：$0.005/次
- [百度热搜](https://okdata.online/zh/apis/baidu/trends/list/)：$0.0025/次 · 每页约 50 条榜单
- [百度地图地点详情](https://okdata.online/zh/apis/baidu/maps/places/get/)：$0.022/次
