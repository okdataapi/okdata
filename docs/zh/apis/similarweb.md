# Similarweb API

> 按域名查网站流量估算：月访问量、排名、访问质量、流量来源、访客画像和相似网站。

网页版：https://okdata.online/zh/apis/similarweb/

3 个接口，每次 $0.0035。地区：海外。不需要Similarweb账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [网站流量](https://okdata.online/zh/apis/similarweb/sites/get/) | `similarweb.sites.get` | SiteTraffic | $0.0035/次 |
| [网站访客画像](https://okdata.online/zh/apis/similarweb/sites/audience/get/) | `similarweb.sites.audience.get` | SiteTraffic | $0.0035/次 |
| [相似网站](https://okdata.online/zh/apis/similarweb/sites/competitors/list/) | `similarweb.sites.competitors.list` | SiteTraffic[] | $0.0035/次 · 每页约 20 条结果 |

## 适合做什么

- 竞品监控: `similarweb.sites.get`, `similarweb.sites.audience.get`, `similarweb.sites.competitors.list`
- 热点研究: `similarweb.sites.get`
