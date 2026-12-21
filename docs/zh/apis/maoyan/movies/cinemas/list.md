# 猫眼影片的放映影院 API

> 某天某个城市放映某部影片的影院，每页 100 家，可用 maoyan.list.movie_cinema_filters 的筛选项缩小范围：影院名、地址、坐标（GCJ-02，国内地图用的坐标系）；ext 里有这部片在该影院的最低票价、近期场次、标签（可退、可改签、小吃、特殊厅）和优惠活动。

网页版：https://okdata.online/zh/apis/maoyan/movies/cinemas/list/

- **接口**：`GET /v1/maoyan/list/movie_cinemas`
- **ID**：`maoyan.list.movie_cinemas`
- **价格**：$0.06/次 · 每页约 100 条结果
- **返回**：一页约 100 条结果（`data.items`，Place 对象）
- **状态**：预览
- **适合**：竞品监控

## 价格

每次调用 $0.06，返回一页，约 100 条结果。抓 1,000 条结果大约要 10 次调用，合计 $0.60。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | 猫眼影片 ID（影片列表里的 id）或影片链接。（例：`1474442`） |
| `city_id` | string | 是 |  | 猫眼城市 ID，见 maoyan.list.cities：北京 1、上海 10、广州 20、深圳 30、杭州 50、成都 59。（例：`1`） |
| `date` | string | 否 |  | 哪一天，YYYY-MM-DD（北京时间），最多往后 120 天；不填是今天。哪些天有排片见 maoyan.list.movie_show_dates。（例：`2026-12-22`） |
| `filters` | string | 否 |  | maoyan.list.movie_cinema_filters 里的筛选项 ID，用逗号分隔，每组最多一个（品牌、行政区或商圈、地铁线或地铁站、特殊厅、服务、放映格式、语言）。（例：`district:14,format:3D`） |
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
curl -G "https://api.okdata.online/v1/maoyan/list/movie_cinemas" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=1474442' \
  --data-urlencode 'city_id=1'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/maoyan/list/movie_cinemas",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "1474442", "city_id": "1"},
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
const url = new URL('https://api.okdata.online/v1/maoyan/list/movie_cinemas');
url.searchParams.set('id', "1474442");
url.searchParams.set('city_id', "1");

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
    "capability": "maoyan.list.movie_cinemas",
    "id": "1474442",
    "city_id": "1"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「猫眼影片的放映影院」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "id": "26171",
        "name": "中影千幕影城（新津店）",
        "url": "https://m.maoyan.com/shows/26171",
        "category": null,
        "categories": null,
        "address": "新津区五津镇泰晖城市之星2幢2层",
        "phone": null,
        "website": null,
        "rating": null,
        "reviews": null,
        "price_level": null,
        "latitude": 30.41,
        "longitude": 103.81,
        "hours": {
          "monday": "7 AM–12 AM"
        },
        "open_state": null,
        "description": null,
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
    "capability": "maoyan.list.movie_cinemas",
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

### 猫眼影片的放映影院接口多少钱？

每次调用 $0.06，返回一页，约 100 条结果。抓 1,000 条结果大约要 10 次调用，合计 $0.60。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.06 的调用。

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
- [猫眼影片短评](https://okdata.online/zh/apis/maoyan/movies/comments/list/)：$0.035/次 · 每页约 15 条评价
- [猫眼影片排片日期](https://okdata.online/zh/apis/maoyan/movies/dates/list/)：$0.007/次 · 每页约 14 条结果
- [猫眼影片影院筛选项](https://okdata.online/zh/apis/maoyan/movies/cinemas/filters/list/)：$0.007/次 · 每页约 566 条结果
- [猫眼城市影院列表](https://okdata.online/zh/apis/maoyan/cinemas/list/)：$0.06/次 · 每页约 100 条结果
- [猫眼影院筛选项](https://okdata.online/zh/apis/maoyan/cinemas/filters/list/)：$0.007/次 · 每页约 589 条结果
- [猫眼影院场次和票价](https://okdata.online/zh/apis/maoyan/cinemas/get/)：$0.035/次
- [猫眼单日票房榜](https://okdata.online/zh/apis/maoyan/box_office/daily/list/)：$0.24/次 · 每页约 155 条结果
- [猫眼实时票房](https://okdata.online/zh/apis/maoyan/box_office/realtime/list/)：$0.15/次 · 每页约 102 条结果
- [猫眼影片逐日票房](https://okdata.online/zh/apis/maoyan/box_office/movies/history/)：$0.06/次 · 每页约 30 条结果
