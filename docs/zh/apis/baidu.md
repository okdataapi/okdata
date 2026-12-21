# 百度 API

> 百度热搜：全国网民当下在搜什么，带热度。

网页版：https://okdata.online/zh/apis/baidu/

4 个接口，每次 $0.0025 到 $0.075。地区：中国大陆。不需要百度账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [百度指数关键词搜索指数](https://okdata.online/zh/apis/baidu/index/keywords/history/) | `baidu.index.keywords.history` | KeywordHistory | $0.075/次 |
| [百度贴吧热议榜](https://okdata.online/zh/apis/baidu/tieba/trends/list/) | `baidu.tieba.trends.list` | Trend[] | $0.035/次 · 每页约 30 条榜单 |
| [百度收录量查询](https://okdata.online/zh/apis/baidu/get/site_index/) | `baidu.get.site_index` | SiteIndex | $0.005/次 |
| [百度热搜](https://okdata.online/zh/apis/baidu/trends/list/) | `baidu.trends.list` | Trend[] | $0.0025/次 · 每页约 50 条榜单 |

## 适合做什么

- 热点研究: `baidu.index.keywords.history`, `baidu.tieba.trends.list`, `baidu.trends.list`
- 内容调研: `baidu.get.site_index`
