# All platforms API

> Hot lists from several platforms in one call: Weibo, Zhihu, Baidu, Toutiao, Douyin, Bilibili, Xiaohongshu and Kuaishou.

Canonical page: https://okdata.online/apis/all/

11 endpoints, $0.0025 to $0.06 per call. Region: Mainland China. No All platforms login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Banned-word check for Chinese post copy](https://okdata.online/apis/all/texts/check/) | `all.texts.check` | TextCheck | $0.028 per call |
| [All hot lists in one call](https://okdata.online/apis/all/trends/list/) | `all.trends.list` | Trend[] | $0.035 per call · about 400 board entries per page |
| [Weather now in a Chinese city](https://okdata.online/apis/all/weather/get/) | `all.get.weather` | Weather | $0.0025 per call |
| [7-day weather forecast for a Chinese city](https://okdata.online/apis/all/weather/forecast/) | `all.list.weather_forecasts` | Weather[] | $0.0025 per call · about 7 results per page |
| [Hourly weather for a Chinese city](https://okdata.online/apis/all/weather/hourly/) | `all.list.hourly_weather_forecasts` | Weather[] | $0.0025 per call · about 25 results per page |
| [Shanghai Gold Exchange prices](https://okdata.online/apis/all/gold/prices/) | `all.list.gold_prices` | Quote[] | $0.0025 per call · about 11 results per page |
| [Crude oil price: WTI or Brent](https://okdata.online/apis/all/crude_oil/get/) | `all.get.crude_oil_price` | Quote | $0.0025 per call |
| [A Chinese bank's exchange rates](https://okdata.online/apis/all/exchange_rates/list/) | `all.list.bank_exchange_rates` | Quote[] | $0.0025 per call · about 50 results per page |
| [Product by barcode](https://okdata.online/apis/all/barcodes/get/) | `all.get.barcode_product` | BarcodeProduct | $0.007 per call |
| [Plate-number traffic restrictions in a Chinese city](https://okdata.online/apis/all/traffic_restrictions/list/) | `all.list.traffic_restrictions` | TrafficRestriction[] | $0.007 per call · about 10 results per page |
| [Search posts across Chinese platforms](https://okdata.online/apis/all/posts/search/) | `all.search.posts` | Post[] | $0.06 per call · about 10 posts per page |

## Good for

- Content research: `all.texts.check`, `all.get.weather`, `all.list.weather_forecasts`, `all.list.hourly_weather_forecasts`, `all.list.traffic_restrictions`
- Trend research: `all.trends.list`, `all.list.gold_prices`, `all.get.crude_oil_price`, `all.list.bank_exchange_rates`, `all.search.posts`
- Product research: `all.get.barcode_product`
- Word of mouth: `all.search.posts`
- Competitor monitoring: `all.search.posts`
