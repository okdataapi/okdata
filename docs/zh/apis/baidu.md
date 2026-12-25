# 百度 API

> 国内最大的搜索引擎：百度热搜（带热度）、关键词的百度指数、网站收录量、贴吧热议榜，以及百度地图地点搜索和地点详情（含最近评价）。

网页版：https://okdata.online/zh/apis/baidu/

6 个接口，每次 $0.0025 到 $0.075。地区：中国大陆。不需要百度账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [百度指数关键词搜索指数](https://okdata.online/zh/apis/baidu/index/keywords/history/) | `baidu.index.keywords.history` | KeywordHistory | $0.075/次 |
| [百度贴吧热议榜](https://okdata.online/zh/apis/baidu/tieba/trends/list/) | `baidu.tieba.trends.list` | Trend[] | $0.035/次 · 每页约 30 条榜单 |
| [百度收录量查询](https://okdata.online/zh/apis/baidu/get/site_index/) | `baidu.get.site_index` | SiteIndex | $0.005/次 |
| [百度热搜](https://okdata.online/zh/apis/baidu/trends/list/) | `baidu.trends.list` | Trend[] | $0.0025/次 · 每页约 50 条榜单 |
| [百度地图地点搜索](https://okdata.online/zh/apis/baidu/maps/places/search/) | `baidu.search.map_places` | Place[] | $0.012/次 · 每页约 10 条结果 |
| [百度地图地点详情](https://okdata.online/zh/apis/baidu/maps/places/get/) | `baidu.get.map_place` | Place | $0.022/次 |

## 适合做什么

- 热点研究: `baidu.index.keywords.history`, `baidu.tieba.trends.list`, `baidu.trends.list`
- 内容调研: `baidu.get.site_index`
- 竞品监控: `baidu.search.map_places`, `baidu.get.map_place`
- 选品定价: `baidu.search.map_places`
- 口碑分析: `baidu.get.map_place`
