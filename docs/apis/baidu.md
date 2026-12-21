# Baidu API

> Baidu’s hot search: what China is searching for right now, with heat.

Canonical page: https://okdata.online/apis/baidu/

4 endpoints, $0.0025 to $0.075 per call. Region: Mainland China. No Baidu login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Baidu Index: keyword search index](https://okdata.online/apis/baidu/index/keywords/history/) | `baidu.index.keywords.history` | KeywordHistory | $0.075 per call |
| [Baidu Tieba hot list](https://okdata.online/apis/baidu/tieba/trends/list/) | `baidu.tieba.trends.list` | Trend[] | $0.035 per call · about 30 board entries per page |
| [Baidu index count for a domain](https://okdata.online/apis/baidu/get/site_index/) | `baidu.get.site_index` | SiteIndex | $0.005 per call |
| [Baidu hot search](https://okdata.online/apis/baidu/trends/list/) | `baidu.trends.list` | Trend[] | $0.0025 per call · about 50 board entries per page |

## Good for

- Trend research: `baidu.index.keywords.history`, `baidu.tieba.trends.list`, `baidu.trends.list`
- Content research: `baidu.get.site_index`
