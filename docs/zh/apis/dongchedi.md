# 懂车帝 API

> 字节跳动旗下汽车平台：作品搜索和详情、创作者搜索和作品、新车上市日历，以及车型在某个城市的经销商报价和车主成交价。

网页版：https://okdata.online/zh/apis/dongchedi/

6 个接口，每次 $0.028 到 $0.095。地区：中国大陆。不需要懂车帝账号或 Cookie。

| 接口 | ID | 返回 | 价格 |
|---|---|---|---|
| [懂车帝作品搜索](https://okdata.online/zh/apis/dongchedi/posts/search/) | `dongchedi.posts.search` | Post[] | $0.028/次 · 每页约 10 条帖子 |
| [懂车帝作品详情](https://okdata.online/zh/apis/dongchedi/posts/get/) | `dongchedi.posts.get` | Post | $0.028/次 |
| [懂车帝账号搜索](https://okdata.online/zh/apis/dongchedi/users/search/) | `dongchedi.users.search` | Account[] | $0.028/次 · 每页约 10 个账号 |
| [懂车帝账号作品列表](https://okdata.online/zh/apis/dongchedi/users/posts/list/) | `dongchedi.users.posts.list` | Post[] | $0.028/次 · 每页约 100 条帖子 |
| [懂车帝新车上市](https://okdata.online/zh/apis/dongchedi/cars/new/list/) | `dongchedi.list.new_cars` | Product[] | $0.095/次 · 每页约 20 个商品 |
| [懂车帝车型本地报价](https://okdata.online/zh/apis/dongchedi/cars/prices/list/) | `dongchedi.list.car_prices` | Sku[] | $0.06/次 · 每页约 50 条结果 |

## 适合做什么

- 口碑分析: `dongchedi.posts.search`
- 竞品监控: `dongchedi.posts.search`, `dongchedi.users.posts.list`, `dongchedi.list.new_cars`, `dongchedi.list.car_prices`
- 内容调研: `dongchedi.posts.search`, `dongchedi.posts.get`
- 找博主: `dongchedi.users.search`, `dongchedi.users.posts.list`
- 选品定价: `dongchedi.list.new_cars`, `dongchedi.list.car_prices`
