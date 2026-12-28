网页版：https://okdata.online/zh/answers/1688-shop-all-products-export/

# 1688 一个店铺的全部商品怎么导出？能按销量排吗？

> 用 1688 供应商的会员 ID（b2b- 开头），分页导出这家店的全部商品：标题、批发价、销量和链接，可按销量、价格、上新时间排序。实跑数据和每页价格。

**简短回答：**把 1688 供应商的会员 ID（b2b- 开头）交给 okdata 社媒数据 API 的 1688 店铺商品接口，每页约 20 个商品，带标题、批发价、销量和商品链接，可按销量、价格或上新时间排序，$0.035 一页，不用登录 1688。一家店 200 个商品翻 10 页，$0.35。

找货源时看中一家 1688 工厂，下一步通常是把它店里所有商品拉出来，看主营什么、哪几款卖得最好、价格区间多少，再决定拿哪几款。1688 店铺页只能一页页翻，复制到表格里很费事，排序也只能在网页上看。

## 拿到会员 ID

接口要的是供应商的会员 ID，形如 `b2b-2222843280068b7e78`。从哪儿拿：

1. 用 [1688 商品搜索](/zh/apis/alibaba_1688/products/search/)搜关键词，每个商品的 `shop.id` 就是。
2. 已经有商品链接的，交给 [1688 商品详情](/zh/apis/alibaba_1688/products/get/)，返回里也有 `shop.id`。

## 返回什么

调 [1688 店铺商品](/zh/apis/alibaba_1688/shops/products/list/)，`id` 填会员 ID。`sort` 可选：`default`（店铺默认顺序）、`sales`（销量）、`price_asc` / `price_desc`（价格）、`newest` / `oldest`（上新时间）。每个商品有：

- `id`、`url`：商品 ID 和 detail.1688.com 链接
- `title`：标题
- `price`：批发价，人民币
- `sold`：销量

翻页传上一页的 `page.next_cursor`。

## 实跑一次

2026 年 11 月 29 日拉了一家徐州的玻璃制品厂（会员 ID b2b-2222843280068b7e78），按销量排第一页，20 个商品，花了 $0.022。卖得最好的是一款 3.4 元的自动开合玻璃油壶，销量 1,286；第二是 22.5 元的 USB 充电电动胡椒研磨器，492；第三是 1.88 元的不锈钢研磨瓶，390。20 个商品里有 13 个是研磨器或油壶，最便宜 0.98 元，最贵 23 元，一眼就能看出这家厂的主营和价位。按销量排的结果偶尔有前后两条顺序颠倒（195 排在 197 前面），以 1688 自己的排序为准，要严格排序就自己在表格里再排一遍。

## 导出和比较

脚本按 cursor 翻页，把标题、价格、销量、链接写进 CSV。想同时比几家工厂，先用商品搜索按关键词找出候选店铺，再对每家拉第一页销量榜，5 家是 $0.175。看中的款再用商品详情看完整信息。注册送试用额度。

## 用到的接口

- [1688 店铺商品](https://okdata.online/zh/apis/alibaba_1688/shops/products/list/) `alibaba_1688.shops.products.list`：$0.035/次 · 每页约 20 个商品
- [1688 商品搜索](https://okdata.online/zh/apis/alibaba_1688/products/search/) `alibaba_1688.products.search`：$0.035/次 · 每页约 20 个商品
- [1688 商品详情](https://okdata.online/zh/apis/alibaba_1688/products/get/) `alibaba_1688.products.get`：$0.035/次

## 更多1688内容

- [1688 API](https://okdata.online/zh/apis/alibaba_1688/)
- [人在海外做亚马逊或独立站，怎么让 AI 或脚本去 1688 找货源、查工厂价？](https://okdata.online/zh/answers/1688-supplier-search-outside-china/)
- [1688 按销量排，前面一排都是「10 万+」，怎么看出哪款真卖得最多？](https://okdata.online/zh/answers/1688-best-sellers-yearly-sales/)
- [如何通过接口获取 1688 商品的阶梯批发价、起批量和运费？](https://okdata.online/zh/answers/1688-tiered-price-moq-shipping-fee/)
- [人在海外，怎么把同一个商品在 1688、淘宝、闲鱼上的价格放在一起比？](https://okdata.online/zh/answers/china-price-levels-1688-taobao-xianyu/)
- [人在海外，如何在 1688 找到真正的源头工厂，而非贸易商？](https://okdata.online/zh/answers/1688-find-factory-api/)
- [商品详情接口](https://okdata.online/zh/roles/products-get/)
- [商品搜索接口](https://okdata.online/zh/roles/products-search/)
- [1688 热搜词：今日榜单](https://okdata.online/zh/tools/hot-search/1688/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-29）：

- https://okdata.online/zh/apis/alibaba_1688/shops/products/list/

更新于 2026-11-29
