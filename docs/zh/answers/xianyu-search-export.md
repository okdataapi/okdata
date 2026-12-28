网页版：https://okdata.online/zh/answers/xianyu-search-export/

# 闲鱼商品怎么按关键词搜索并导出？

> 按关键词搜闲鱼在售商品，导出标题、标价、发布地区、想要人数和发布时间，再按商品 ID 补成色、浏览量、收藏和运费。排序怎么选、哪些字段拿不到、要花多少钱。

**简短回答：**用 okdata 的闲鱼商品搜索按关键词查，每页约 10 条，$0.035 一次，带标题、标价、发布地区、想要人数和发布时间，可以按最新、价格或卖家信用排序；要成色、浏览量、收藏和运费，再按商品 ID 查闲鱼商品详情，每条 $0.035。一个关键词搜 10 页（约 100 条）共 $0.35。

想知道一款二手相机现在挂多少钱、哪个型号挂的人多，或者盯着自家品牌有没有人在闲鱼上低价出货，都要先把搜索结果拉成表。闲鱼网页版能搜，但结果没法导出，一页页抄也不现实。闲鱼商品搜索按关键词分页返回在售商品，搜索结果已经够做价格分布；要看成色、浏览和收藏的，再逐条查详情。

## 调用步骤

1. **搜索。** 调[闲鱼商品搜索](/zh/apis/xianyu/products/search/)，`query` 填关键词。`sort` 可选 `default`（闲鱼自己的排序）、`newest`（最新发布）、`price_asc`、`price_desc` 和 `credit`（卖家信用）。加 `view=full` 时，每条除了商品 `id`、链接、标题和 `price`（标价，元），`ext` 里还有发布地区 `area`、想要人数 `wants`、发布时间和一串标签 `tag`（比如“全新/包邮/极好”）。翻页传 `page.next_cursor`。
2. **查详情。** 把商品 ID 交给[闲鱼商品详情](/zh/apis/xianyu/products/get/)，返回完整描述、全部图片、`ext.condition`（成色）、`ext.labels`（品牌、型号、已用年限等）、浏览量 `views`、想要 `wants`、收藏 `favorites`、运费 `shipping_fee` 和在售状态，以及卖家所在城市和已卖出件数。商品 ID 也可以从 `goofish.com` 链接里的数字读到。

## 实测示例

2026 年 11 月 20 日用“拍立得”按最新发布搜了一页，10 条都是最近 27 个小时内挂出的，标价从 128 元到 1699 元，`wants` 全是 0，`original_price` 全是空的。查了其中一条的详情：

```json
{
  "id": "1102447248445",
  "title": "富士宽幅wide 400",
  "price": 904,
  "currency": "CNY",
  "ext": {
    "condition": "几乎全新",
    "labels": { "品牌": "Fujifilm/富士", "型号": "instax WIDE400", "已用年限": "6个月内" },
    "views": 16, "wants": 0, "favorites": 0, "shipping_fee": 0, "status": "在线"
  }
}
```

搜索结果里的 `sold`、`rating` 和 `reviews` 被标为 `platform`，闲鱼不公开这些。

## 费用

| 做法 | 调用次数 | 费用 |
|---|---|---|
| 搜 1 页 | 1 | $0.035 |
| 一个关键词搜 10 页（约 100 条） | 10 | $0.35 |
| 搜 10 页，挑 20 条查详情 | 30 | $1.05 |
| 每天按最新发布查 1 页，盯一个品牌 | 30（一个月） | $1.05 |

只看价格分布的话不用查详情，搜索结果里的标价就够。

## 注意事项

- **标价不是成交价。** 闲鱼可以议价，`price` 是卖家挂的价，实际成交多少看不到，也没有成交记录。
- **关键词会搜出配件和坏件。** 这次结果里就有一台标题写着“不通电.当配件出”的 mini8。算价格分布前，用标题和成色把这类剔掉，或者用详情里的 `labels` 按型号筛。
- **新挂的商品想要数是 0。** 按最新发布排时，`wants` 和浏览量还没积累起来，判断热度要隔几天再查一次详情。
- **卖家是个人。** 卖家所在城市、已卖出件数这些字段只在确实需要时存，昵称和头像能不存就不存。
- **商品下架很快。** 存下来的 ID 过几天再查，可能已经卖掉或下架，详情里的状态会变。

## 相关

- 全新商品的买家评价：[淘宝、天猫商品评价怎么批量导出做分析？](/zh/answers/taobao-tmall-reviews-export/)
- 抖音电商的商品数据：[抖音电商（抖店）的商品和评价数据怎么拿？](/zh/answers/douyin-shop-products-reviews/)
- 选品和比价：[选品研究](/zh/solutions/product-research/)

## 用到的接口

- [闲鱼商品搜索](https://okdata.online/zh/apis/xianyu/products/search/) `xianyu.products.search`：$0.035/次 · 每页约 10 个商品
- [闲鱼商品详情](https://okdata.online/zh/apis/xianyu/products/get/) `xianyu.products.get`：$0.035/次

## 更多闲鱼内容

- [闲鱼 API](https://okdata.online/zh/apis/xianyu/)
- [闲鱼二手价和淘宝新品价怎么对比？](https://okdata.online/zh/answers/xianyu-used-vs-taobao-new-price/)
- [人在海外，如何每周监测某款商品在淘宝和闲鱼上的价格？](https://okdata.online/zh/answers/xianyu-taobao-resale-price-monitor/)
- [人在海外，怎么把同一个商品在 1688、淘宝、闲鱼上的价格放在一起比？](https://okdata.online/zh/answers/china-price-levels-1688-taobao-xianyu/)
- [海外品牌怎么查自己的商品在淘宝、1688、抖音电商和闲鱼上卖多少钱？](https://okdata.online/zh/answers/brand-price-check-china-marketplaces/)
- [商品详情接口](https://okdata.online/zh/roles/products-get/)
- [商品搜索接口](https://okdata.online/zh/roles/products-search/)
- [闲鱼热搜词：今日榜单](https://okdata.online/zh/tools/hot-search/xianyu/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-20）：

- https://www.v2ex.com/t/617361

更新于 2026-11-20
