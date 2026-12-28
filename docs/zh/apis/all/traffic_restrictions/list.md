# 城市机动车尾号限行 API

> 中国某城市某天的机动车尾号限行（不填 date 为今天），每条规则一行：当天是否限行、限行尾号（比如 1和6）、按车牌哪一位算、限行时段、区域和规则原文，按城市的写法。收录约 60 个城市，包括北京、天津、成都、杭州、武汉、西安，以及河北、河南的很多城市；其他城市会返回错误说明。

网页版：https://okdata.online/zh/apis/all/traffic_restrictions/list/

- **接口**：`GET /v1/all/list/traffic_restrictions`
- **ID**：`all.list.traffic_restrictions`
- **价格**：$0.007/次 · 每页约 10 条结果
- **返回**：一页约 10 条结果（`data.items`，TrafficRestriction 对象）
- **状态**：预览
- **适合**：内容调研

## 价格

每次调用 $0.007，返回一页，约 10 条结果。抓 1,000 条结果大约要 100 次调用，合计 $0.70。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `city` | string | 是 |  | 城市：名称（北京）或 6 位行政区划代码（110100）。（例：`北京`） |
| `date` | string | 否 |  | 日期，YYYY-MM-DD；不填为今天。（例：`2026-12-23`） |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [TrafficRestriction](https://okdata.online/zh/docs/objects/traffic_restriction/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `city` | string | 城市名称。 |
| `city_code` | string | 城市的 6 位行政区划代码。 |
| `date` | string | 日期，YYYY-MM-DD，北京时间。 |
| `weekday` | string \| null | 星期几（星期二）。 |
| `vehicle_type` | string \| null | 规则针对哪类车，按城市的写法（通用表示所有车）。 |
| `restricted` | boolean \| null | 当天是否按尾号限行；城市写「不限行」时为 false。 |
| `plates` | string \| null | 当天限行的尾号，按城市的写法（1和6）；不限行时为 null。 |
| `plate_rule` | string \| null | 按车牌哪一位算，按城市的写法。 |
| `hours` | string[] \| null | 限行时段，按城市给出的写法（07:00-20:00）；城市给了名称的，名称写在前面。 |
| `zone` | string \| null | 限行区域，按城市的写法。 |
| `rule` | string \| null | 规则原文。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/all/list/traffic_restrictions" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'city=北京'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/all/list/traffic_restrictions",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"city": "北京"},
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
const url = new URL('https://api.okdata.online/v1/all/list/traffic_restrictions');
url.searchParams.set('city', "北京");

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
    "capability": "all.list.traffic_restrictions",
    "city": "北京"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「城市机动车尾号限行」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "city": "北京",
        "city_code": "110100",
        "date": "2026-12-22",
        "weekday": "星期二",
        "vehicle_type": "通用",
        "restricted": true,
        "plates": "1和6",
        "plate_rule": "车牌号码最后一位数字，尾号为字母的按0号处理",
        "hours": [
          "07:00-20:00"
        ],
        "zone": "五环路（不含）以内道路",
        "rule": "本市号牌尾号限行;外地号牌工作日(07:00-09:00、17:00-20:00)全部限行，禁止载客汽车进入五环路（含）以内道路行驶，其他限行时间内尾号限行;法定上班的周六周日不限行。"
      }
    ]
  },
  "page": {
    "next_cursor": null,
    "cursor_expires_at": null,
    "has_more": false,
    "returned": 1
  },
  "warnings": [],
  "meta": {
    "capability": "all.list.traffic_restrictions",
    "result_status": "complete",
    "billing": {
      "amount": "0.007",
      "currency": "USD",
      "balance_after": "9.993"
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

### 城市机动车尾号限行接口多少钱？

每次调用 $0.007，返回一页，约 10 条结果。抓 1,000 条结果大约要 100 次调用，合计 $0.70。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.007 的调用。

### 需要全网账号、Cookie 或扫码登录吗？

不需要。只要带上 okdata 的 API key。返回的是全网上的公开数据，不会用到你自己的全网账号。

### 调用失败会扣费吗？

请求到了平台就会扣一次：返回为空、查不到、平台出错或超时，都按一次调用计费（按条计价的按 1 条），错误里 charged 为 true，并给出 amount。参数错误、余额不足这类还没请求到平台就被拦下的不扣费。

### 全网不展示某个字段怎么办？

这个字段会是 null，meta.unavailable 里会列出它和原因：platform（平台本来就不展示）或 capability（我们暂时取不到）。

## 全网的其他接口

- [文案违禁词检测](https://okdata.online/zh/apis/all/texts/check/)：$0.028/次
- [全网热榜](https://okdata.online/zh/apis/all/trends/list/)：$0.035/次 · 每页约 400 条榜单
- [城市实时天气](https://okdata.online/zh/apis/all/weather/get/)：$0.0025/次
- [城市 7 天天气预报](https://okdata.online/zh/apis/all/weather/forecast/)：$0.0025/次 · 每页约 7 条结果
- [城市逐小时天气](https://okdata.online/zh/apis/all/weather/hourly/)：$0.0025/次 · 每页约 25 条结果
- [上海黄金交易所金银价格](https://okdata.online/zh/apis/all/gold/prices/)：$0.0025/次 · 每页约 11 条结果
- [国际原油价格（WTI 或布伦特）](https://okdata.online/zh/apis/all/crude_oil/get/)：$0.0025/次
- [银行外汇牌价](https://okdata.online/zh/apis/all/exchange_rates/list/)：$0.0025/次 · 每页约 50 条结果
- [商品条码查询](https://okdata.online/zh/apis/all/barcodes/get/)：$0.007/次
- [全网内容搜索](https://okdata.online/zh/apis/all/posts/search/)：$0.06/次 · 每页约 10 条帖子
