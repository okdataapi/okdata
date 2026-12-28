网页版：https://okdata.online/zh/answers/brand-price-check-china-marketplaces/

# 海外品牌怎么查自己的商品在淘宝、1688、抖音电商和闲鱼上卖多少钱？

> 人在海外、没有国内账号：按商品关键词同时搜淘宝、1688、抖音电商、闲鱼，拿到每个商品的价格、销量和店铺，做价格表或交给 AI 写周报。

**简短回答：**用okdata按关键词分别搜四个平台，不用国内账号和手机号，海外服务器也能调。一个关键词搜一遍四个平台花 $0.24，第一页每个商品的价格、销量和店铺都在结果里，零售价、批发价和二手价可以放在一张表里比。

海外品牌进了中国市场，总部每周最想知道三件事：自家商品在国内各平台卖多少钱，谁在压价破价，有没有仿品和水货冒出来。可是团队在海外，没有国内账号，也不看中文。

这些价格在各平台上都是公开的，难的是一个平台一个 App：淘宝、抖音电商不登录、没有国内手机号做不了多少事；1688 是批发站，价格跟起批量挂钩；闲鱼在海外基本用不了。用一个接口去读这四个平台就省事了：发一个关键词，第一页每个商品的价格、销量和店铺以 JSON 返回，脚本或 AI 直接拿去做表。

## 四个平台各看什么

| 平台 | 能看到什么 | 接口 | 价格 |
|---|---|---|---|
| 淘宝天猫 | 零售价和销量，旗舰店和分销商放在一起 | [商品搜索](/zh/apis/taobao/products/search/) | $0.075 |
| 1688 | 工厂和批发价、起批量、供应商所在地 | [商品搜索](/zh/apis/alibaba_1688/products/search/) | $0.035 |
| 抖音电商 | 直播间和短视频卖家的标价 | [商品搜索](/zh/apis/douyin_shop/products/search/) | $0.095 |
| 闲鱼 | 二手，以及「全新未拆」的转卖 | [商品搜索](/zh/apis/xianyu/products/search/) | $0.035 |

想长期盯某一个商品，用[商品详情](/zh/apis/taobao/products/get/)按 ID 读（$0.06）；想知道买家为什么选它，读它的[评价](/zh/apis/taobao/products/reviews/list/)。

## 真实跑一次是什么样

2026 年 11 月 26 日，我们用开源脚本 [taobao-1688-price-monitor](https://github.com/okdataapi/taobao-1688-price-monitor) 查了两个冬季商品，每个平台搜一页，8 次调用花了 $0.282。

| 电热毯（元） | 件数 | 最低 | 中位 | 最高 |
|---|---|---|---|---|
| 淘宝 | 10 | 51.90 | 97.58 | 323.00 |
| 1688 | 20 | 4.90 | 24.00 | 45.00 |
| 闲鱼 | 10 | 54.00 | 450.00 | 508.00 |
| 抖音电商 | 30 | 14.90 | 20.40 | 299.00 |

有三点值得品牌方留意：

- **批发和零售的差距**：电热毯淘宝中位价是 1688 的 4.1 倍。暖手贴差得更多，1688 厂家批发 0.11 到 0.13 元一片，淘宝单件 8.68 元起。
- **渠道之间的差距**：抖音电商电热毯的中位价比淘宝低，直播间爱用低价引流款。
- **闲鱼的意外**：闲鱼的中位价反而最高。10 件里有 4 件是「全新」的远红外热能毯，标价 450 到 508 元，并不是二手货。查仿品和水货，闲鱼是该看的地方。

比价要小心口径：同样搜「暖手宝」，1688 出来的多是一次性暖贴，淘宝多是充电款，要按标题筛一下，或者直接搜型号。

## 一个品牌的每周价格表

1. 用品牌名加两三个型号，在四个平台各搜一次。
2. 保留商品 ID、标题、价格、销量和店铺，每次的结果都存下来。
3. 标出低于授权价的商品、用你品牌名的新店铺，以及闲鱼上的「全新」转卖。
4. 把标出来的几行交给 AI，翻译标题，写成每周简报。

三个关键词、四个平台、每周一次，一个月 $2.88。同样的调用在 Claude、Cursor 等支持 MCP 的工具里也能用，接上 [okdata 的 MCP 服务](/zh/mcp/)后，可以直接问：「我们这款 500 毫升保温杯这周在淘宝和抖音电商卖多少钱？」

新注册的账户一般自带 $0.20 试用额度。

## 用到的接口

- [淘宝商品搜索](https://okdata.online/zh/apis/taobao/products/search/) `taobao.products.search`：$0.075/次 · 每页约 10 个商品
- [1688 商品搜索](https://okdata.online/zh/apis/alibaba_1688/products/search/) `alibaba_1688.products.search`：$0.035/次 · 每页约 20 个商品
- [抖音电商商品搜索](https://okdata.online/zh/apis/douyin_shop/products/search/) `douyin_shop.products.search`：$0.095/次 · 每页约 30 个商品
- [闲鱼商品搜索](https://okdata.online/zh/apis/xianyu/products/search/) `xianyu.products.search`：$0.035/次 · 每页约 10 个商品
- [淘宝商品详情](https://okdata.online/zh/apis/taobao/products/get/) `taobao.products.get`：$0.06/次
- [淘宝商品评价](https://okdata.online/zh/apis/taobao/products/reviews/list/) `taobao.products.reviews.list`：$0.075/次 · 每页约 20 条评价

## 更多淘宝天猫内容

- [淘宝天猫 API](https://okdata.online/zh/apis/taobao/)
- [人在海外，怎么把同一个商品在 1688、淘宝、闲鱼上的价格放在一起比？](https://okdata.online/zh/answers/china-price-levels-1688-taobao-xianyu/)
- [淘宝商品 4.9 分还能信吗？怎么去掉默认好评看真实评价](https://okdata.online/zh/answers/taobao-star-ratings-default-reviews/)
- [淘宝商品搜索有没有便宜、按次付费的 API？](https://okdata.online/zh/answers/taobao-product-search-api-cheap/)
- [淘宝、天猫商品评价怎么批量导出做分析？](https://okdata.online/zh/answers/taobao-tmall-reviews-export/)
- [淘宝天猫的商品近 30 天到底卖了多少件，怎么查？](https://okdata.online/zh/answers/taobao-product-sales-last-30-days/)
- [商品详情接口](https://okdata.online/zh/roles/products-get/)
- [商品评价接口](https://okdata.online/zh/roles/products-reviews-list/)
- [商品搜索接口](https://okdata.online/zh/roles/products-search/)
- [淘宝热搜词：今日榜单](https://okdata.online/zh/tools/hot-search/taobao/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-27）：

- https://github.com/okdataapi/taobao-1688-price-monitor

更新于 2026-11-27
