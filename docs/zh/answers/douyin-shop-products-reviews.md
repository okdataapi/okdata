网页版：https://okdata.online/zh/answers/douyin-shop-products-reviews/

# 抖音电商（抖店）的商品和评价数据怎么拿？

> 不开店、不登录，按关键词查抖音电商商品的价格、月销量、佣金率和店铺分，再拿累计销量、好评率和买家评价。三个接口各返回什么、实测数据和费用。

**简短回答：**用 okdata 的抖音电商商品搜索按关键词查精选联盟里的商品，每页约 30 个，$0.095 一次，带价格、月销量、店铺和佣金率；商品详情给累计销量、好评率和服务保障，$0.06 一次；评价每页约 20 条，$0.06 一次。搜一页、细看 5 个商品并各拉 5 页评价，共 $1.895。

抖店后台只能看自己店的数据。想知道某个类目里别人卖什么价、卖了多少、达人带一单能拿多少佣金、买家在评价里说什么，要看的是公开的商品页。三个接口分别对应这三层：搜索拿一批商品和月销量，详情补累计销量和好评率，评价接口拉买家评价原文。全程不需要开店或登录。

## 调用步骤

1. **搜商品。** 调[抖音电商商品搜索](/zh/apis/douyin_shop/products/search/)，`query` 填关键词。搜索范围是精选联盟（达人带货选品的商品库），每页约 30 个，每条有商品 `id`、标题、`price`（到手价，元）、`sold` 和店铺。加 `view=full` 时 `ext` 里还有佣金率 `commission_rate`、每单佣金、在带这个商品的达人数、店铺分 `shop_score`、类目和标签。
2. **看详情。** 把商品 ID 交给[抖音电商商品详情](/zh/apis/douyin_shop/products/get/)，返回累计销量、`ext.good_review_rate`（好评率）、主图和详情图，以及运费险、7 天无理由这类服务保障。详情里没有价格，价格以搜索结果为准。
3. **拉评价。** [抖音电商商品评价](/zh/apis/douyin_shop/products/reviews/list/)按商品 ID 分页返回，每条有星级 `rating`、正文 `text` 和日期。翻页传 `page.next_cursor`。商品 ID 也可以从 `haohuo.jinritemai.com` 链接里 `id=` 后面的数字读到。

## 实测示例

2026 年 11 月 20 日用“挂耳咖啡”搜了一页，回来 30 个商品，其中混进了速溶咖啡、咖啡液、咖啡豆，甚至提货卡券。30 个商品的 `ext.sold_label` 都是 `month`，说明 `sold` 是月销。挑一个月销三万多的看：

```json
{
  "id": "3754835153223024662",
  "title": "夫卡顿蓝山咖啡卡布奇诺二合一速溶咖啡300g/袋-YY",
  "price": 10.9,
  "sold": 35226,
  "shop": { "name": "鼎瑞饮品专营店" },
  "ext": { "sold_label": "month", "commission_rate": 0.2, "commission_per_sale": 2.18, "creators_selling": 652, "shop_score": 86 }
}
```

同一个商品的详情里，`sold` 是 885289（累计），`good_review_rate` 是 0.894，服务保障有运费险、极速退款、7 天无理由退货等 5 项。评价第一页 20 条：12 条五星、3 条四星、2 条三星、1 条一星，还有 2 条没有星级；20 条里 18 条只打了星、没写字，写了字的是“口感不好，香气不浓”和“不是很好喝”。

## 费用

| 做法 | 调用次数 | 费用 |
|---|---|---|
| 搜 1 页（约 30 个商品） | 1 | $0.095 |
| 1 个商品：详情加 5 页评价 | 6 | $0.36 |
| 搜 1 页，细看 5 个商品，各 5 页评价 | 31 | $1.895 |

只想看一个类目的价格带和月销分布，搜索几页就够，不用逐个查详情。

## 注意事项

- **只搜得到精选联盟里的商品。** 没开放给达人带货的商品不在搜索结果里，有商品链接的话直接用 ID 查详情和评价。
- **两个销量口径不同。** 搜索里的 `sold` 是月销，详情里的是累计，别放进同一列。
- **价格只在搜索里。** 详情不返回价格；同一商品不同规格的价格要以商品页为准。
- **大部分评价没有字。** 这次 20 条里 18 条只有星级，做文本分析前先筛出有正文的，样本会比条数少很多。
- **关键词会带出相近类目。** 搜“挂耳咖啡”也会出速溶、咖啡液和卡券，按 `ext.category` 再筛一遍。
- **店铺经营数据拿不到。** 流量、转化、退款这些只在商家自己的抖店后台里。

## 相关

- 淘宝天猫的同类做法：[淘宝、天猫商品评价怎么批量导出做分析？](/zh/answers/taobao-tmall-reviews-export/)
- 拿到评价以后怎么分析：[怎么批量分析竞品的买家评价，找出差评痛点来选品？](/zh/answers/product-review-mining/)
- 直播间和带货主播的数据：[抖音直播间数据怎么拿：在线人数、小黄车商品数和带货榜主播](/zh/answers/douyin-live-room-data/)
- 选品和竞品研究：[选品研究](/zh/solutions/product-research/)

## 用到的接口

- [抖音电商商品搜索](https://okdata.online/zh/apis/douyin_shop/products/search/) `douyin_shop.products.search`：$0.095/次 · 每页约 30 个商品
- [抖音电商商品详情](https://okdata.online/zh/apis/douyin_shop/products/get/) `douyin_shop.products.get`：$0.06/次
- [抖音电商商品评价](https://okdata.online/zh/apis/douyin_shop/products/reviews/list/) `douyin_shop.products.reviews.list`：$0.06/次 · 每页约 20 条评价

## 更多抖音电商内容

- [抖音电商 API](https://okdata.online/zh/apis/douyin_shop/)
- [带货达人怎么找佣金高、又真卖得动的抖音精选联盟商品？](https://okdata.online/zh/answers/douyin-affiliate-high-commission-products/)
- [海外品牌怎么查自己的商品在淘宝、1688、抖音电商和闲鱼上卖多少钱？](https://okdata.online/zh/answers/brand-price-check-china-marketplaces/)
- [商品详情接口](https://okdata.online/zh/roles/products-get/)
- [商品评价接口](https://okdata.online/zh/roles/products-reviews-list/)
- [商品搜索接口](https://okdata.online/zh/roles/products-search/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-20）：

- https://www.v2ex.com/t/1199356
- https://www.52pojie.cn/thread-2130470-1-1.html

更新于 2026-11-20
