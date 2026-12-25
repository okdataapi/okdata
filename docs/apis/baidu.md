# Baidu API

> China's biggest search engine: the hot search list with heat, Baidu Index for a keyword, how many pages of a site Baidu has indexed, the Tieba hot list, and Baidu Maps place search and one place's details with recent reviews.

Canonical page: https://okdata.online/apis/baidu/

6 endpoints, $0.0025 to $0.075 per call. Region: Mainland China. No Baidu login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Baidu Index: keyword search index](https://okdata.online/apis/baidu/index/keywords/history/) | `baidu.index.keywords.history` | KeywordHistory | $0.075 per call |
| [Baidu Tieba hot list](https://okdata.online/apis/baidu/tieba/trends/list/) | `baidu.tieba.trends.list` | Trend[] | $0.035 per call · about 30 board entries per page |
| [Baidu index count for a domain](https://okdata.online/apis/baidu/get/site_index/) | `baidu.get.site_index` | SiteIndex | $0.005 per call |
| [Baidu hot search](https://okdata.online/apis/baidu/trends/list/) | `baidu.trends.list` | Trend[] | $0.0025 per call · about 50 board entries per page |
| [Baidu Maps place search](https://okdata.online/apis/baidu/maps/places/search/) | `baidu.search.map_places` | Place[] | $0.012 per call · about 10 results per page |
| [Baidu Maps place details](https://okdata.online/apis/baidu/maps/places/get/) | `baidu.get.map_place` | Place | $0.022 per call |

## Good for

- Trend research: `baidu.index.keywords.history`, `baidu.tieba.trends.list`, `baidu.trends.list`
- Content research: `baidu.get.site_index`
- Competitor monitoring: `baidu.search.map_places`, `baidu.get.map_place`
- Product research: `baidu.search.map_places`
- Word of mouth: `baidu.get.map_place`
