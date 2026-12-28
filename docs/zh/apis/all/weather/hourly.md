# 城市逐小时天气 API

> 中国某地未来 24 小时的天气，从当前整点起每小时一行：天气状况、气温、风向和风力。实时天气见 all.get.weather，未来 7 天见 all.list.weather_forecasts。

网页版：https://okdata.online/zh/apis/all/weather/hourly/

- **接口**：`GET /v1/all/list/hourly_weather_forecasts`
- **ID**：`all.list.hourly_weather_forecasts`
- **价格**：$0.0025/次 · 每页约 25 条结果
- **返回**：一页约 25 条结果（`data.items`，Weather 对象）
- **状态**：预览
- **适合**：内容调研

## 价格

每次调用 $0.0025，返回一页，约 25 条结果。抓 1,000 条结果大约要 40 次调用，合计 $0.10。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

## 参数

| 参数名 | 类型 | 必填 | 默认值 | 说明 |
|---|---|---|---|---|
| `city` | string | 是 |  | 中国的地点：名称（杭州）、天气城市 ID（101210101）或 6 位行政区划代码（330100）。（例：`杭州`） |
| `view` | string: brief / compact / standard / full | 否 | `standard` | 返回多少字段。brief：只给 ID、标题、正文前 100 字、链接、时间和主要数字，适合先扫一遍列表，再按 ID 取详情；compact 去掉空字段、长正文截到 500 字；full 会在 ext 里带上平台特有字段。 |
| `fields` | string[] | 否 |  | 只保留这些字段，按路径写（如 author.name），用来省 token。放在查询参数里时用逗号分隔。 |

cursor、view、fields 的用法见 [请求说明](https://okdata.online/zh/docs/requests/)。

## 返回字段

每一条都是一个 [Weather](https://okdata.online/zh/docs/objects/weather/)。

| 字段 | 类型 | 说明 |
|---|---|---|
| `area` | string | 天气对应的地点，按预报的叫法。 |
| `area_id` | string \| null | 该地的天气城市 ID（杭州是 101210101），city 参数可以直接用它。 |
| `province` | string \| null | 所属省份。 |
| `date` | string \| null | 日期，YYYY-MM-DD，北京时间。 |
| `at` | string \| null | 逐小时数据的整点时间，ISO 8601，UTC；实时天气和按天的预报为 null。 |
| `condition` | string \| null | 天气状况（晴、多云、阴、小雨等）。 |
| `condition_code` | string \| null | 天气状况的代码（qing、duoyun、yin 等）。 |
| `temperature` | number \| null | 气温，℃：实时天气为当前气温，逐小时为该小时气温，按天预报为当天的预报气温。 |
| `low` | number \| null | 当天最低气温，℃。 |
| `high` | number \| null | 当天最高气温，℃。 |
| `wind_direction` | string \| null | 风向（西北风）。 |
| `wind_scale` | string \| null | 风力，按预报的写法（2级、1-3级、<3级）。 |
| `wind_speed` | number \| null | 风速，千米/小时。 |
| `humidity` | number \| null | 相对湿度，%。 |
| `precipitation` | number \| null | 降水量，毫米。 |
| `visibility` | number \| null | 能见度，千米。 |
| `uv_index` | string \| null | 紫外线强度，按预报的写法（0级、2）。 |
| `aqi` | number \| null | 空气质量指数（AQI）；只有实时天气有。 |
| `air_quality` | string \| null | 空气质量等级（优、良、轻度污染等）；只有实时天气有。 |
| `sunrise` | string \| null | 日出时间，HH:mm，北京时间。 |
| `sunset` | string \| null | 日落时间，HH:mm，北京时间。 |
| `alerts` | WeatherAlert[] \| null | 生效中的天气预警；只有实时天气有。 |
| `ext` | object | 平台特有字段，只在 view=full 时返回。 |

## 请求示例

### cURL

```bash
curl -G "https://api.okdata.online/v1/all/list/hourly_weather_forecasts" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'city=杭州'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/all/list/hourly_weather_forecasts",
    headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
    params={"city": "杭州"},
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
const url = new URL('https://api.okdata.online/v1/all/list/hourly_weather_forecasts');
url.searchParams.set('city', "杭州");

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
    "capability": "all.list.hourly_weather_forecasts",
    "city": "杭州"
  }
}
```

或者对接好 MCP 的智能体直接说：

> 用「城市逐小时天气」查一下，总结返回的结果。

## 返回示例

```json
{
  "code": "ok",
  "request_id": "0f6c2a8e-4b1d-4e0a-9a51-3c7d2b9e1f20",
  "data": {
    "items": [
      {
        "area": "杭州",
        "area_id": "101210101",
        "province": "浙江",
        "date": "2026-12-22",
        "at": null,
        "condition": "晴",
        "condition_code": "qing",
        "temperature": 8.6,
        "low": 1,
        "high": 9,
        "wind_direction": "南风",
        "wind_scale": "2级",
        "wind_speed": 8,
        "humidity": 53,
        "precipitation": 0,
        "visibility": 12,
        "uv_index": "0级",
        "aqi": 48,
        "air_quality": "优",
        "sunrise": "06:51",
        "sunset": "17:04",
        "alerts": [
          {
            "type": "大雾",
            "level": "黄色",
            "text": "上海中心气象台发布大雾黄色预警信号：预计今天下半夜到明天早晨本市大部郊区将出现能见度小于500米的雾。",
            "issued_at": "2026-12-22T12:30:00.000Z"
          }
        ]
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
    "capability": "all.list.hourly_weather_forecasts",
    "result_status": "complete",
    "billing": {
      "amount": "0.0025",
      "currency": "USD",
      "balance_after": "9.9975"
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

### 城市逐小时天气接口多少钱？

每次调用 $0.0025，返回一页，约 25 条结果。抓 1,000 条结果大约要 40 次调用，合计 $0.10。每翻一页是一次单独的调用。请求到了平台的调用，返回为空、查不到或出错也照常计费；还没请求到平台就被拦下的不扣费。

### 怎么翻页？

把返回里的 page.next_cursor 原样作为 cursor 参数传回去。page.has_more 为 false 时就没有下一页了。每一页都是一次 $0.0025 的调用。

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
- [上海黄金交易所金银价格](https://okdata.online/zh/apis/all/gold/prices/)：$0.0025/次 · 每页约 11 条结果
- [国际原油价格（WTI 或布伦特）](https://okdata.online/zh/apis/all/crude_oil/get/)：$0.0025/次
- [银行外汇牌价](https://okdata.online/zh/apis/all/exchange_rates/list/)：$0.0025/次 · 每页约 50 条结果
- [商品条码查询](https://okdata.online/zh/apis/all/barcodes/get/)：$0.007/次
- [城市机动车尾号限行](https://okdata.online/zh/apis/all/traffic_restrictions/list/)：$0.007/次 · 每页约 10 条结果
- [全网内容搜索](https://okdata.online/zh/apis/all/posts/search/)：$0.06/次 · 每页约 10 条帖子
