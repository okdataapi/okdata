网页版：https://okdata.online/zh/answers/taobao-tmall-reviews-export/

# 淘宝、天猫商品评价怎么批量导出做分析？

> 按关键词找到淘宝、天猫商品，再把买家评价一页页导出来，带星级、正文和日期，用来做差评分析和竞品对比。默认好评怎么处理、每个商品要花多少钱。

**简短回答：**先用 okdata 的淘宝商品搜索按关键词找到商品 ID，每页约 10 个，$0.075 一次；再把 ID 交给淘宝商品评价，每页约 20 条，$0.075 一次，默认从新到旧，带星级、正文和日期。5 个竞品各拉 10 页（约 1000 条评价）共 $3.825。

做新品或者盯竞品，最有用的信息常常在别人家商品的评价里：买家抱怨什么、夸什么、拿它跟谁比。淘宝和天猫的评价只能在商品页里一条条往下翻，没有导出入口。做法是先按关键词找到要看的商品，再按商品 ID 把评价一页页拉下来，存成表格交给人或大模型去读。

## 调用步骤

1. **找商品。** 调[淘宝商品搜索](/zh/apis/taobao/products/search/)，`query` 填关键词，默认按销量排；`tmall_only=true` 只看天猫店，`price_min`、`price_max` 限定价格区间（元）。每条结果有商品 `id`、标题、价格、近一个月购买人数的档位 `sold` 和店铺名。手上已经有商品链接的，`item.taobao.com` 或 `detail.tmall.com` 链接里 `id=` 后面的数字就是商品 ID，这一步可以跳过。
2. **拉评价。** 把商品 ID 交给[淘宝商品评价](/zh/apis/taobao/products/reviews/list/)，每条评价有 `rating`（1 到 5 星）、`text` 和 `published_at`。`sort` 默认 `recent`（从新到旧），也可以用 `default` 按淘宝自己的顺序。翻页传 `page.next_cursor`。
3. **需要规格和价格明细时再查详情。** [淘宝商品详情](/zh/apis/taobao/products/get/)给出主图、商品属性和每个 SKU 的价格与库存，每次 $0.06。

## 实测示例

2026 年 11 月 20 日用“挂耳咖啡”、只看天猫，搜了一页，回来 10 个商品。`sold`（近一个月的购买人数）只有 10000 和 1000 两种值，是“1万+”“1000+”这样的档位；`rating` 和 `reviews` 都是空的。挑了其中一个：

```json
{
  "id": "706433184157",
  "title": "【同价双11】瑞幸即享挂耳咖啡深度烘焙美式黑咖啡72袋囤货装",
  "price": 259,
  "sold": 10000,
  "shop": { "name": "瑞幸即享咖啡旗舰店" }
}
```

拉它的评价，第一页 20 条，都是 11 月 18 日和 19 日的，18 条五星、2 条一星。其中 11 条的正文是“该用户觉得商品非常好，给出5星好评”，这是买家没写字时系统自动生成的默认好评。写了字的一条：

```json
{ "rating": 5, "text": "挂耳袋不堵塞。 烘焙度有点偏深。 分量挺足的。", "published_at": "2026-11-19T09:03:00.000Z" }
```

这次 `variant`（购买的规格）、`images` 和 `likes` 都没有返回。

## 费用

| 做法 | 调用次数 | 费用 |
|---|---|---|
| 搜 1 页找商品 | 1 | $0.075 |
| 1 个商品拉 10 页评价（约 200 条） | 10 | $0.75 |
| 5 个竞品各 10 页，加 1 次搜索 | 51 | $3.825 |

## 注意事项

- **先去掉默认好评。** 正文是“该用户觉得商品非常好，给出5星好评”的评价没有信息量，这次 20 条里有 11 条。做情感分析前先过滤掉，否则好评率会被高估。
- **销量是档位，不是精确数。** 搜索结果的 `sold` 是“1000+”“1万+”这一级的数，比较两个商品的销量只能粗看。
- **买家昵称是打码的。** 淘宝本身只显示部分字符，`author_name` 也是这样，做分析也用不到。
- **评价是给人看的那部分。** 商品页能看到的评价都能拉，店铺后台的退款原因、咨询记录这类数据只有商家自己能看，接口也拿不到。
- **新品评价少。** 评价不够几页的商品，翻到 `has_more` 为 false 就停。

## 相关

- 拿到评价以后怎么分析：[怎么批量分析竞品的买家评价，找出差评痛点来选品？](/zh/answers/product-review-mining/)
- 抖音电商的同类做法：[抖音电商（抖店）的商品和评价数据怎么拿？](/zh/answers/douyin-shop-products-reviews/)
- 小红书商城：[怎么采集小红书商城的商品价格和买家评价？](/zh/answers/xiaohongshu-shop-products-reviews/)
- 选品和竞品研究：[选品研究](/zh/solutions/product-research/)

## 用到的接口

- [淘宝商品搜索](https://okdata.online/zh/apis/taobao/products/search/) `taobao.products.search`：$0.075/次 · 每页约 10 个商品
- [淘宝商品评价](https://okdata.online/zh/apis/taobao/products/reviews/list/) `taobao.products.reviews.list`：$0.075/次 · 每页约 20 条评价
- [淘宝商品详情](https://okdata.online/zh/apis/taobao/products/get/) `taobao.products.get`：$0.06/次

## 更多淘宝天猫内容

- [淘宝天猫 API](https://okdata.online/zh/apis/taobao/)
- [淘宝商品 4.9 分还能信吗？怎么去掉默认好评看真实评价](https://okdata.online/zh/answers/taobao-star-ratings-default-reviews/)
- [淘宝商品搜索有没有便宜、按次付费的 API？](https://okdata.online/zh/answers/taobao-product-search-api-cheap/)
- [海外品牌怎么查自己的商品在淘宝、1688、抖音电商和闲鱼上卖多少钱？](https://okdata.online/zh/answers/brand-price-check-china-marketplaces/)
- [淘宝天猫的商品近 30 天到底卖了多少件，怎么查？](https://okdata.online/zh/answers/taobao-product-sales-last-30-days/)
- [闲鱼二手价和淘宝新品价怎么对比？](https://okdata.online/zh/answers/xianyu-used-vs-taobao-new-price/)
- [商品详情接口](https://okdata.online/zh/roles/products-get/)
- [商品评价接口](https://okdata.online/zh/roles/products-reviews-list/)
- [商品搜索接口](https://okdata.online/zh/roles/products-search/)
- [淘宝热搜词：今日榜单](https://okdata.online/zh/tools/hot-search/taobao/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-20）：

- https://www.zhihu.com/question/598223799
- https://ask.csdn.net/questions/8177307

更新于 2026-11-20
