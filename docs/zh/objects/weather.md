# Weather

> 中国某地的天气，实时、某一天或某一小时：天气状况、气温、风、湿度、降水、能见度、紫外线、空气质量、日出日落和生效中的预警。

网页版：https://okdata.online/zh/docs/objects/weather/

所有平台同一种结构。平台没有的字段为 null，meta.unavailable 会说明原因。用 fields= 只取需要的字段。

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

### WeatherAlert

| 字段 | 类型 | 说明 |
|---|---|---|
| `type` | string \| null | 预警类型（大雾、寒潮等）。 |
| `level` | string \| null | 预警级别（蓝色、黄色、橙色、红色）。 |
| `text` | string \| null | 预警原文。 |
| `issued_at` | string \| null | 发布时间，ISO 8601，UTC。 |

## 返回 Weather 的接口

- [城市实时天气](https://okdata.online/zh/apis/all/weather/get/) (`all.get.weather`): $0.0025/次
- [城市 7 天天气预报](https://okdata.online/zh/apis/all/weather/forecast/) (`all.list.weather_forecasts`): $0.0025/次 · 每页约 7 条结果
- [城市逐小时天气](https://okdata.online/zh/apis/all/weather/hourly/) (`all.list.hourly_weather_forecasts`): $0.0025/次 · 每页约 25 条结果
