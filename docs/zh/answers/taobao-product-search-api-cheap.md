网页版：https://okdata.online/zh/answers/taobao-product-search-api-cheap/

# 淘宝商品搜索有没有便宜、按次付费的 API？

> 按关键词搜淘宝、天猫商品，拿标题、价格、原价、月付款人数和店铺，可按销量或价格排序、限价格区间、只看天猫。一次多少钱、怎么接进脚本和 AI，附实跑结果。

**简短回答：**有。okdata 的淘宝商品搜索按关键词返回淘宝和天猫商品，每页约 10 个，$0.075 一次，按次付费，不用订阅，也不用淘宝账号或开放平台审核。可以按销量、价格排序，限定价格区间，或者只看天猫店。每个商品带标题、价格、原价、付款人数和店铺，拿到商品 ID 后还能接着查详情和评价。

做选品、比价或者盯竞品，第一步都是「搜一个词，看淘宝上卖得最好的是哪些」。淘宝开放平台的商品接口要企业资质和应用审核，拿到的也主要是自己店铺的数据；自己写爬虫，很快会被滑块和登录挡住。按次付费的搜索接口适合量不大、想今天就跑起来的场景。

## 能拿到什么

| 数据 | 接口 | 价格 |
|---|---|---|
| 按关键词搜商品：标题、价格、原价、付款人数、店铺 | [淘宝商品搜索](/zh/apis/taobao/products/search/) | $0.075 |
| 单个商品详情：规格、价格、店铺信息 | [淘宝商品详情](/zh/apis/taobao/products/get/) | $0.06 |
| 商品评价：星级、正文、日期 | [淘宝商品评价](/zh/apis/taobao/products/reviews/list/) | $0.075 |

搜索可选参数：`sort`（sales 销量，默认；default 综合；price_asc / price_desc 价格），`price_min` / `price_max`（元），`tmall_only`（只看天猫）。翻页用上一页返回的 cursor，每页是单独一次调用。

注意：搜索结果里的价格是列表页显示的价格，常常是券后价或默认规格的价格，和详情页可能不一样。要精确价格，再对感兴趣的商品调一次详情。

## 实跑一次

2026 年 11 月 29 日搜「猫砂」，按销量排，一次调用拿到 10 个商品，花了 $0.043。前 10 名里 8 个是 7.9～21.8 元的膨润土或混合砂，付款人数都显示 1 万+；最贵的是一款 75.3 元的豆腐混合砂，还有一款 39.9 元的木薯混合砂。只看第一页就能知道：这个词下面走量的价位在 8～15 元。

## 接进脚本或 AI

接口返回 JSON，Python 里一个 POST 就能拿到，存成 CSV 每天跑一次就是一张价格和销量的变化表。也可以通过 MCP 接进 Claude、Cursor、扣子、Dify，直接问「淘宝上猫砂销量前 10 的价格区间是多少」。注册送试用额度，先免费跑几次看看结果是不是你要的。

## 用到的接口

- [淘宝商品搜索](https://okdata.online/zh/apis/taobao/products/search/) `taobao.products.search`：$0.075/次 · 每页约 10 个商品
- [淘宝商品详情](https://okdata.online/zh/apis/taobao/products/get/) `taobao.products.get`：$0.06/次
- [淘宝商品评价](https://okdata.online/zh/apis/taobao/products/reviews/list/) `taobao.products.reviews.list`：$0.075/次 · 每页约 20 条评价

## 更多淘宝天猫内容

- [淘宝天猫 API](https://okdata.online/zh/apis/taobao/)
- [淘宝商品 4.9 分还能信吗？怎么去掉默认好评看真实评价](https://okdata.online/zh/answers/taobao-star-ratings-default-reviews/)
- [海外品牌怎么查自己的商品在淘宝、1688、抖音电商和闲鱼上卖多少钱？](https://okdata.online/zh/answers/brand-price-check-china-marketplaces/)
- [淘宝、天猫商品评价怎么批量导出做分析？](https://okdata.online/zh/answers/taobao-tmall-reviews-export/)
- [淘宝天猫的商品近 30 天到底卖了多少件，怎么查？](https://okdata.online/zh/answers/taobao-product-sales-last-30-days/)
- [闲鱼二手价和淘宝新品价怎么对比？](https://okdata.online/zh/answers/xianyu-used-vs-taobao-new-price/)
- [商品详情接口](https://okdata.online/zh/roles/products-get/)
- [商品评价接口](https://okdata.online/zh/roles/products-reviews-list/)
- [商品搜索接口](https://okdata.online/zh/roles/products-search/)
- [淘宝热搜词：今日榜单](https://okdata.online/zh/tools/hot-search/taobao/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-29）：

- https://okdata.online/zh/apis/taobao/products/search/

更新于 2026-11-29
