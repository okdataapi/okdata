网页版：https://okdata.online/zh/answers/tiktok-shop-southeast-asia-best-sellers/

# 做东南亚 TikTok Shop 选品，怎么看印尼、泰国、越南、菲律宾、马来西亚的热卖榜？

> 按国家拉 TikTok Shop 热卖榜，拿到价格、原价、销量、评分和店铺，再去 1688 查货源价。一次五国实跑和结论。

**简短回答：**用okdata的 TikTok Shop 热卖榜接口，传国家代码就行。每次 $0.0025，返回 20 个商品，带标题、现价和原价、销量、评分、评价数和店铺，不需要当地卖家账号。东南亚五国各拉一次共 $0.0125；想细看某个类目，再用类目商品接口。

做东南亚 TikTok Shop 的卖家，每天最想知道的是：印尼、泰国、菲律宾现在什么在爆，卖多少钱，自己能不能从国内拿到货。卖家后台只看得到自己的店，人在国内刷 App 又刷不到当地的榜。

热卖榜一个国家调一次接口，按顺序返回商品，选品要看的数字都在，价格是当地货币。

## 能拿到什么

| 数据 | 接口 | 价格 |
|---|---|---|
| 某国热卖榜（印尼、泰国、越南、菲律宾、马来西亚、新加坡、日本、墨西哥） | [热卖榜](/zh/apis/tiktok/shop/products/trending/) | $0.0025 |
| 某国类目树 | [类目](/zh/apis/tiktok/shop/categories/list/) | $0.0025 |
| 某个类目下的商品 | [类目商品](/zh/apis/tiktok/shop/categories/products/list/) | $0.0025 |

美国、英国和巴西的热卖榜暂不提供。

## 真实跑一次是什么样

2026 年 11 月 27 日拉了五个国家，各 20 个商品。价格按大致汇率折成美元。

| 国家 | 价格中位数 | 低于 5 美元 | 销量中位数 | 榜上卖得最多的 |
|---|---|---|---|---|
| 印尼 | $1.98 | 18/20 | 54,766 | 买一送一止汗喷雾，194 万件 |
| 泰国 | $3.17 | 13/20 | 104,704 | 无钢圈内衣，56.2 万件 |
| 越南 | $3.38 | 15/20 | 68,560 | 500 克糖水料套装，35.9 万件 |
| 菲律宾 | $2.57 | 17/20 | 74,502 | 控油腮红，42.8 万件 |
| 马来西亚 | $4.05 | 13/20 | 19,251 | 免烫圆领衬衫，12.1 万件 |

几个发现：

- **基本是 5 美元以下的生意。** 100 个热卖品里 76 个低于 5 美元，93 个低于 10 美元，五国合起来中位数 2.94 美元。
- **划线价是标配。** 五国里有四国，中位商品的原价接近现价的两倍（打 5 折出头）；越南折扣小一些，约 6.5 折。
- **美妆、零食、小件服饰最多。** 止汗喷雾、腮红、香水套装、小鱼干、西宁盐、手机钢化膜，都是便宜、会回购、一条短视频就能讲清楚的东西。很多在 1688 上都能找到同款。
- **马来西亚不一样。** 销量中位数只有泰国的四分之一，价格却是五国里最高的。

## 从热卖榜到查货源

1. 每天拉一次目标国家的热卖榜，每次存下来。
2. 标出新上榜、或者销量涨得快的商品。
3. 拿同款去 [1688 搜索](/zh/apis/alibaba_1688/products/search/)（$0.035），看出厂价有没有利润空间。
4. 让大模型翻译标题，按国家写一份选品简报。

五个国家每天一次，一个月 $0.375。接上 [okdata 的 MCP 服务](/zh/mcp/)后，在 Claude、Cursor 里可以直接问：「这周印尼 TikTok Shop 热卖榜里 3 美元以下的有哪些？1688 上同款多少钱？」

新注册的账户一般自带 $0.20 试用额度。

## 用到的接口

- [TikTok Shop 热卖榜](https://okdata.online/zh/apis/tiktok/shop/products/trending/) `tiktok.shop.products.trending`：$0.0025/次 · 每页约 20 个商品
- [TikTok Shop 类目](https://okdata.online/zh/apis/tiktok/shop/categories/list/) `tiktok.shop.categories.list`：$0.0025/次 · 每页约 300 条结果
- [TikTok Shop 类目商品](https://okdata.online/zh/apis/tiktok/shop/categories/products/list/) `tiktok.shop.categories.products.list`：$0.0025/次 · 每页约 15 个商品
- [1688 商品搜索](https://okdata.online/zh/apis/alibaba_1688/products/search/) `alibaba_1688.products.search`：$0.035/次 · 每页约 20 个商品

## 更多TikTok内容

- [TikTok API](https://okdata.online/zh/apis/tiktok/)
- [TikTok API Python 教程：导出视频评论做情感分析（2026）](https://okdata.online/zh/guides/tiktok-comments-python/)
- [怎么拉取 TikTok 创意中心热门广告，再到广告库里查某个品牌](https://okdata.online/zh/guides/tiktok-creative-center-top-ads/)
- [怎么按关键词批量采集 TikTok Shop 商品评价](https://okdata.online/zh/guides/tiktok-shop-product-reviews/)
- [人在海外做亚马逊或独立站，怎么让 AI 或脚本去 1688 找货源、查工厂价？](https://okdata.online/zh/answers/1688-supplier-search-outside-china/)
- [1688 按销量排，前面一排都是「10 万+」，怎么看出哪款真卖得最多？](https://okdata.online/zh/answers/1688-best-sellers-yearly-sales/)
- [如何通过接口获取 1688 商品的阶梯批发价、起批量和运费？](https://okdata.online/zh/answers/1688-tiered-price-moq-shipping-fee/)
- [人在海外，怎么把同一个商品在 1688、淘宝、闲鱼上的价格放在一起比？](https://okdata.online/zh/answers/china-price-levels-1688-taobao-xianyu/)
- [1688 一个店铺的全部商品怎么导出？能按销量排吗？](https://okdata.online/zh/answers/1688-shop-all-products-export/)
- [TikTok 数据接口怎么选：官方 Research API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/tiktok-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [商品搜索接口](https://okdata.online/zh/roles/products-search/)
- [TikTok 趋势话题榜：今日榜单](https://okdata.online/zh/tools/hot-search/tiktok/hashtags/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-27）：

- https://okdata.online/apis/tiktok/shop/products/trending/

更新于 2026-11-27
