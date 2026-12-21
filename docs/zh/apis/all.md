# 全网 API

> 一次拿到多个平台的热榜：微博、知乎、百度、头条、抖音、B站、小红书、快手。

网页版：https://okdata.online/zh/apis/all/

2 个接口，每次 $0.028 到 $0.035。地区：中国大陆。不需要全网账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [文案违禁词检测](https://okdata.online/zh/apis/all/texts/check/) | `all.texts.check` | TextCheck | $0.028/次 |
| [全网热榜](https://okdata.online/zh/apis/all/trends/list/) | `all.trends.list` | Trend[] | $0.035/次 · 每页约 400 条榜单 |

## 适合做什么

- 内容调研: `all.texts.check`
- 热点研究: `all.trends.list`
