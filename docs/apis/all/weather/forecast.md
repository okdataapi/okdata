# 7-day weather forecast for a Chinese city API

> The 7-day forecast for a place in China, a day a row from today: conditions, temperature, low and high, wind, humidity, precipitation, visibility, UV index, sunrise and sunset. The weather now is all.get.weather; the next 24 hours all.list.hourly_weather_forecasts.

Canonical page: https://okdata.online/apis/all/weather/forecast/

- **Endpoint**: `GET /v1/all/list/weather_forecasts`
- **ID**: `all.list.weather_forecasts`
- **Price**: $0.0025 per call · about 7 results per page
- **Returns**: a page of about 7 results (`data.items`, Weather objects)
- **Status**: preview
- **Good for**: Content research

## Price

One call costs $0.0025 and returns one page of about 7 results. Collecting 1,000 results takes about 143 calls, $0.3575 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

## Parameters

| Name | Type | Required | Default | Description |
|---|---|---|---|---|
| `city` | string | yes |  | A place in China: its name (杭州), its weather city ID (101210101) or its 6-digit administrative code (330100). (e.g. `杭州`) |
| `view` | string: brief / compact / standard / full | no | `standard` | How much of each object comes back. brief: IDs, title, the first 100 characters of the text, link, time and the main counts, for scanning a list (then get what you need by ID). compact leaves out empty fields and cuts long text at 500 characters. full adds platform-specific fields under ext. |
| `fields` | string[] | no |  | Fields to keep, by path (author.name), to save tokens. In a query string: comma-separated. |

cursor, view and fields work as described in [Requests](https://okdata.online/docs/requests/).

## Returned fields

Each item is a [Weather](https://okdata.online/docs/objects/weather/).

| Field | Type | Description |
|---|---|---|
| `area` | string | The place the weather is for, as the forecast names it. |
| `area_id` | string \| null | Its weather city ID (101210101 for Hangzhou); city takes it. |
| `province` | string \| null | Its province. |
| `date` | string \| null | The day, YYYY-MM-DD in China time. |
| `at` | string \| null | The hour, ISO 8601 in UTC, for hourly rows; null for the current weather and for days. |
| `condition` | string \| null | The weather in words, in Chinese (晴, 多云, 阴, 小雨…). |
| `condition_code` | string \| null | The same as a code (qing, duoyun, yin…). |
| `temperature` | number \| null | Temperature in °C: now for the current weather, the hour's for hourly rows, the forecast's for a day. |
| `low` | number \| null | The day's low, °C. |
| `high` | number \| null | The day's high, °C. |
| `wind_direction` | string \| null | Wind direction, in Chinese (西北风). |
| `wind_scale` | string \| null | Wind force as forecast (2级, 1-3级, <3级). |
| `wind_speed` | number \| null | Wind speed, km/h. |
| `humidity` | number \| null | Relative humidity, %. |
| `precipitation` | number \| null | Precipitation, mm. |
| `visibility` | number \| null | Visibility, km. |
| `uv_index` | string \| null | UV index, as forecast (0级, 2). |
| `aqi` | number \| null | Air quality index (AQI); the current weather only. |
| `air_quality` | string \| null | The AQI band, in Chinese (优, 良, 轻度污染…); the current weather only. |
| `sunrise` | string \| null | Sunrise, HH:mm China time. |
| `sunset` | string \| null | Sunset, HH:mm China time. |
| `alerts` | WeatherAlert[] \| null | Weather warnings in force; the current weather only. |
| `ext` | object | Platform-specific extras. Only returned with view=full. |

## Request examples

### cURL

```bash
curl -G "https://api.okdata.online/v1/all/list/weather_forecasts" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'city=杭州'
```

### Python

```python
import os
import requests

resp = requests.get(
    "https://api.okdata.online/v1/all/list/weather_forecasts",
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
const url = new URL('https://api.okdata.online/v1/all/list/weather_forecasts');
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
    "capability": "all.list.weather_forecasts",
    "city": "杭州"
  }
}
```

Or ask an agent that has the MCP server connected:

> Use 7-day weather forecast for a Chinese city and sum up what comes back.

## Response example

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
    "capability": "all.list.weather_forecasts",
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

## Errors

Errors share one shape: code, request_id, message and message_zh (a fixed sentence per code), charged, retry, retry_after_seconds, param and docs_url, with the specifics in problems. An error from a call that reached the platform (not found, a failure or a timeout on the platform's side) is charged once at this endpoint's price, with charged: true and amount; errors before that, such as bad parameters, are not charged. Only settlement_unknown is unknown until looked up. The full table: https://okdata.online/docs/errors/

## Questions

### How much does the 7-day weather forecast for a Chinese city API cost?

One call costs $0.0025 and returns one page of about 7 results. Collecting 1,000 results takes about 143 calls, $0.3575 in total. Each page is a separate call. A call that reached the platform is charged even when it comes back empty, not found or failed; calls stopped before reaching the platform are free.

### How do I get the next page?

Pass page.next_cursor from the response back as the cursor parameter. When page.has_more is false there is nothing left. Every page is its own call at $0.0025.

### Do I need a All platforms account, cookies or a QR login?

No. You send only your okdata API key. The data is public data from All platforms; nothing is fetched with your own All platforms account.

### Am I charged when a call fails?

Yes, once, when the call reached the platform: an empty answer, a not_found, a failure or a timeout on the platform's side costs one call (one item for per-item endpoints), and the error says charged: true with amount. Calls refused before reaching the platform, such as bad parameters or a low balance, cost nothing.

### What if All platforms does not show a field?

The field is null, and meta.unavailable names it with the reason: platform (the platform never shows it) or capability (we cannot fetch it yet).

## More All platforms endpoints

- [Banned-word check for Chinese post copy](https://okdata.online/apis/all/texts/check/): $0.028 per call
- [All hot lists in one call](https://okdata.online/apis/all/trends/list/): $0.035 per call · about 400 board entries per page
- [Weather now in a Chinese city](https://okdata.online/apis/all/weather/get/): $0.0025 per call
- [Hourly weather for a Chinese city](https://okdata.online/apis/all/weather/hourly/): $0.0025 per call · about 25 results per page
- [Shanghai Gold Exchange prices](https://okdata.online/apis/all/gold/prices/): $0.0025 per call · about 11 results per page
- [Crude oil price: WTI or Brent](https://okdata.online/apis/all/crude_oil/get/): $0.0025 per call
- [A Chinese bank's exchange rates](https://okdata.online/apis/all/exchange_rates/list/): $0.0025 per call · about 50 results per page
- [Product by barcode](https://okdata.online/apis/all/barcodes/get/): $0.007 per call
- [Plate-number traffic restrictions in a Chinese city](https://okdata.online/apis/all/traffic_restrictions/list/): $0.007 per call · about 10 results per page
- [Search posts across Chinese platforms](https://okdata.online/apis/all/posts/search/): $0.06 per call · about 10 posts per page
