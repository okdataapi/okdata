# Weather

> The weather for a place in China, now, for a day or for an hour: conditions, temperature, wind, humidity, precipitation, visibility, UV, air quality, sunrise and sunset, and the warnings in force.

Canonical page: https://okdata.online/docs/objects/weather/

The same shape on every platform. A field a platform does not have is null, and meta.unavailable says why. Use fields= to keep only what you need.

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

### WeatherAlert

| Field | Type | Description |
|---|---|---|
| `type` | string \| null | What the warning is for, in Chinese (大雾, 寒潮…). |
| `level` | string \| null | Its colour level, in Chinese (蓝色, 黄色, 橙色, 红色). |
| `text` | string \| null | The warning as issued. |
| `issued_at` | string \| null | When it was issued, ISO 8601 in UTC. |

## Endpoints that return a Weather

- [Weather now in a Chinese city](https://okdata.online/apis/all/weather/get/) (`all.get.weather`): $0.0025 per call
- [7-day weather forecast for a Chinese city](https://okdata.online/apis/all/weather/forecast/) (`all.list.weather_forecasts`): $0.0025 per call · about 7 results per page
- [Hourly weather for a Chinese city](https://okdata.online/apis/all/weather/hourly/) (`all.list.hourly_weather_forecasts`): $0.0025 per call · about 25 results per page
