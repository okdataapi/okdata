# Baidu API

> Baidu’s hot search: what China is searching for right now, with heat.

Canonical page: https://okdata.online/apis/baidu/

3 endpoints, $0.002 to $0.06 per call. Region: Mainland China. No Baidu login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Baidu Index: keyword search index](https://okdata.online/apis/baidu/index/keywords/history/) | `baidu.index.keywords.history` | KeywordHistory | $0.06 per call |
| [Baidu Tieba hot list](https://okdata.online/apis/baidu/tieba/trends/list/) | `baidu.tieba.trends.list` | Trend[] | $0.03 per call · about 30 board entries per page |
| [Baidu hot search](https://okdata.online/apis/baidu/trends/list/) | `baidu.trends.list` | Trend[] | $0.002 per call · about 50 board entries per page |

## Good for

- Trend research: `baidu.index.keywords.history`, `baidu.tieba.trends.list`, `baidu.trends.list`
