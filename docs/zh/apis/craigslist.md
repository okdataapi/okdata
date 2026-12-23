# Craigslist API

> 美国等地的城市分类信息网站：城市站点和类目、搜索联想词，按关键词、版块和价格搜某个城市的帖子，以及单个帖子的全文、价格和详情。不提供发帖人、电话、邮箱和地图位置；简历、社区帖、零工、合租和求购帖不在范围内。

网页版：https://okdata.online/zh/apis/craigslist/

5 个接口，每次 $0.0025 到 $0.0035。地区：海外。不需要Craigslist账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [Craigslist 城市站点](https://okdata.online/zh/apis/craigslist/areas/list/) | `craigslist.list.areas` | SearchFilter[] | $0.0025/次 · 每页约 707 条结果 |
| [Craigslist 类目](https://okdata.online/zh/apis/craigslist/categories/list/) | `craigslist.list.categories` | SearchFilter[] | $0.0025/次 · 每页约 178 条结果 |
| [Craigslist 搜索联想词](https://okdata.online/zh/apis/craigslist/suggestions/list/) | `craigslist.list.search_suggestions` | Trend[] | $0.0025/次 · 每页约 12 条榜单 |
| [Craigslist 帖子搜索](https://okdata.online/zh/apis/craigslist/posts/search/) | `craigslist.search.posts` | Post[] | $0.0035/次 · 每页约 20 条帖子 |
| [Craigslist 帖子详情](https://okdata.online/zh/apis/craigslist/posts/get/) | `craigslist.get.post` | Post | $0.0025/次 |

## 适合做什么

- 选品定价: `craigslist.list.areas`, `craigslist.list.categories`, `craigslist.list.search_suggestions`, `craigslist.search.posts`, `craigslist.get.post`
- 热点研究: `craigslist.list.search_suggestions`
- 竞品监控: `craigslist.search.posts`
