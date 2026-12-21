# 猫眼影片逐日票房 API

> 猫眼专业版里某部影片的逐日全国票房，从早到晚每页 30 天：日期、票房（元）和上映天数；ext 里标出首映日和今天的实时数。不给日期时从上映首日起，最多往前一年。

网页版：https://okdata.online/zh/apis/maoyan/box_office/movies/history/

- **接口**：`GET /v1/maoyan/history/movie_box_office`
- **ID**：`maoyan.history.movie_box_office`
- **价格**：$0.06/次 · 每页约 30 条结果
- **返回**：一页约 30 条结果（`data.items`，BoxOffice 对象）
- **状态**：预览
- **适合**：热点研究、竞品监控

## 价格

每次调用 $0.06，返回一页，约 30 条结果。抓 1,000 条结果大约要 34 次调用，合计 $2.04。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `id` | string | 是 |  | 猫眼影片 ID（影片列表里的 id）或影片链接。（例：`1474442`） |
| `since` | string | 否 |  | 从哪天起（YYYY-MM-DD，北京时间），最多往前一年；不填从上映首日起。（例：`2026-10-01`） |
| `until` | string | 否 |  | 到哪天止（YYYY-MM-DD，北京时间）；不填到今天。（例：`2026-10-31`） |
| `cursor` | string | 否 |  | 上一次返回的 page.next_cursor，原样传回。每翻一页都是一次单独的调用。 |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [BoxOffice](https://okdata.online/zh/docs/objects/box_office/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `movie_id` | string | 影片在平台上的 ID，影片相关接口直接用它。 |
| `title` | string | 片名。 |
| `date` | string | 日期，YYYY-MM-DD，北京时间。 |
| `rank` | integer \| null | 在当天票房榜上的名次，从 1 开始；影片逐日票房里为 null。 |
| `box_office` | number \| null | 当日票房，单位是货币单位（元）；今天的是截至目前的票房。 |
| `currency` | string \| null | ISO 货币代码。 |
| `box_office_share` | number \| null | 占当日全部影片票房的比例，百分数（28.8 即 28.8%）。 |
| `shows` | integer \| null | 当日排片场次。 |
| `show_share` | number \| null | 排片占比，百分数。 |
| `occupancy` | number \| null | 上座率，百分数。 |
| `total_box_office` | number \| null | 上映以来的累计票房，单位是货币单位，按平台显示的取整。 |
| `days_released` | integer \| null | 上映天数，上映首日为 1。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/maoyan/history/movie_box_office" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=1474442'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/maoyan/history/movie_box_office",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"id": "1474442"},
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
const url = new URL('https://api.okdata.online/v1/maoyan/history/movie_box_office');
url.searchParams.set('id', "1474442");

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
    "capability": "maoyan.history.movie_box_office",
    "id": "1474442"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「猫眼影片逐日票房」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "movie_id": "1552906",
        "title": "神探之痕迹",
        "date": "2026-10-05",
        "rank": 1,
        "box_office": 71152129,
        "currency": "CNY",
        "box_office_share": 68.2,
        "shows": 260405,
        "show_share": 52.1,
        "occupancy": 18.3,
        "total_box_office": 801000000,
        "days_released": 5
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
    "capability": "maoyan.history.movie_box_office",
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

### 猫眼影片逐日票房接口多少钱？

每次调用 $0.06，返回一页，约 30 条结果。抓 1,000 条结果大约要 34 次调用，合计 $2.04。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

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
- [猫眼影片的放映影院](https://okdata.online/zh/apis/maoyan/movies/cinemas/list/)：$0.06/次 · 每页约 100 条结果
- [猫眼影片影院筛选项](https://okdata.online/zh/apis/maoyan/movies/cinemas/filters/list/)：$0.007/次 · 每页约 566 条结果
- [猫眼城市影院列表](https://okdata.online/zh/apis/maoyan/cinemas/list/)：$0.06/次 · 每页约 100 条结果
- [猫眼影院筛选项](https://okdata.online/zh/apis/maoyan/cinemas/filters/list/)：$0.007/次 · 每页约 589 条结果
- [猫眼影院场次和票价](https://okdata.online/zh/apis/maoyan/cinemas/get/)：$0.035/次
- [猫眼单日票房榜](https://okdata.online/zh/apis/maoyan/box_office/daily/list/)：$0.24/次 · 每页约 155 条结果
- [猫眼实时票房](https://okdata.online/zh/apis/maoyan/box_office/realtime/list/)：$0.15/次 · 每页约 102 条结果
