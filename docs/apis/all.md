# All platforms API

> Hot lists from several platforms in one call: Weibo, Zhihu, Baidu, Toutiao, Douyin, Bilibili, Xiaohongshu and Kuaishou.

Canonical page: https://okdata.online/apis/all/

2 endpoints, $0.028 to $0.035 per call. Region: Mainland China. No All platforms login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Banned-word check for Chinese post copy](https://okdata.online/apis/all/texts/check/) | `all.texts.check` | TextCheck | $0.028 per call |
| [All hot lists in one call](https://okdata.online/apis/all/trends/list/) | `all.trends.list` | Trend[] | $0.035 per call · about 400 board entries per page |

## Good for

- Content research: `all.texts.check`
- Trend research: `all.trends.list`
