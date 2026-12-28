网页版：https://okdata.online/zh/answers/1688-tiered-price-moq-shipping-fee/

# 如何通过接口获取 1688 商品的阶梯批发价、起批量和运费？

> 按商品 ID 读取 1688 阶梯价、起批量、规格与库存，并按集运仓所在省份计算国内运费，海外可直接调用。

**简短回答：**使用okdata的 1688 商品详情接口按 ID 读取商品，即可获得阶梯批发价、起批量、各规格库存及发货地，每次 $0.035。另调用一次运费接口，可按供应商运费模板计算寄往国内某省（如集运仓所在地）的运费，每次 $0.035。25 个商品两项合计 $1.75。

1688 搜索结果中每个商品只显示一个价格，通常是最低一档，这也是 1688 看起来远比速卖通便宜的原因。实际单件成本取决于采购数量、所选规格，以及供应商发往集运仓的运费。海外进口商在核算到岸成本时，需要逐一掌握这三项数据。

## 第一步：阶梯价

[1688 商品详情](/zh/apis/alibaba_1688/products/get/) 以商品 ID 为参数（即 `detail.1688.com/offer/<id>.html` 链接中的数字，或[商品搜索](/zh/apis/alibaba_1688/products/search/)结果中的 `id`），返回以下内容：

- 价格区间及各数量档位的单价，例如 2–49 件一个价、50–499 件更低、500 件以上再降一档；
- 起批量；
- 各规格（颜色、尺寸、型号）的价格与库存；
- 年销量、图片与视频、供应商信息；
- 页面所示运费及发货地。

请求时加上 `view=full` 可获得全部字段，阶梯价和起批量位于 `ext` 中。

## 第二步：发往集运仓的运费

1688 供应商只在国内发货。[1688 运费](/zh/apis/alibaba_1688/products/shipping/get/) 按供应商的运费模板，根据收货省份、件数以及（按重量计费时的）重量计算费用。传入集运仓或代理仓库所在省份（常见为广东、浙江、福建），即可获得首件或首重费用、续件或续重每档费用，以及 1688 计算出的总运费。国际运费、关税和代理服务费需另行估算。

## 逐个商品核算到岸成本

对每个商品：按目标数量对应的档位单价乘以数量，加上国内运费，按当日汇率折算，再加上国际运费与关税估算。在 AI 助手中接入 `https://api.okdata.online/mcp`（参见 [MCP 页面](/zh/mcp/)）后，可一次性提出需求，例如：「这 10 个 1688 商品 ID，分别给出 300 件时的单价、起批量以及发往广东的运费。」

如需先筛选候选货源，可参阅[海外搜 1688 货源](/zh/answers/1688-supplier-search-outside-china/)或[凭图片找同款](/zh/answers/1688-search-by-image-same-product/)。

## 费用

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 1 个商品：阶梯价加运费 | 2 | $0.07 |
| 搜索一次，再查 25 个商品的阶梯价与运费 | 51 | $1.785 |

按次计费，无需订阅；新注册的账户一般自带 $0.20 试用额度。

## 用到的接口

- [1688 商品详情](https://okdata.online/zh/apis/alibaba_1688/products/get/) `alibaba_1688.products.get`：$0.035/次
- [1688 运费](https://okdata.online/zh/apis/alibaba_1688/products/shipping/get/) `alibaba_1688.products.shipping.get`：$0.035/次
- [1688 商品搜索](https://okdata.online/zh/apis/alibaba_1688/products/search/) `alibaba_1688.products.search`：$0.035/次 · 每页约 20 个商品

## 更多1688内容

- [1688 API](https://okdata.online/zh/apis/alibaba_1688/)
- [人在海外做亚马逊或独立站，怎么让 AI 或脚本去 1688 找货源、查工厂价？](https://okdata.online/zh/answers/1688-supplier-search-outside-china/)
- [1688 按销量排，前面一排都是「10 万+」，怎么看出哪款真卖得最多？](https://okdata.online/zh/answers/1688-best-sellers-yearly-sales/)
- [人在海外，怎么把同一个商品在 1688、淘宝、闲鱼上的价格放在一起比？](https://okdata.online/zh/answers/china-price-levels-1688-taobao-xianyu/)
- [1688 一个店铺的全部商品怎么导出？能按销量排吗？](https://okdata.online/zh/answers/1688-shop-all-products-export/)
- [人在海外，如何凭一张图片在 1688 找到同款货源？](https://okdata.online/zh/answers/1688-search-by-image-same-product/)
- [商品详情接口](https://okdata.online/zh/roles/products-get/)
- [商品搜索接口](https://okdata.online/zh/roles/products-search/)
- [1688 热搜词：今日榜单](https://okdata.online/zh/tools/hot-search/1688/)

## 资料来源

这个问题出现过的地方（读取于 2026-12-04）：

- https://pdf-intl.alicdn.com/1688%20Cloud%20Hub%20Developer%27s%20Guide.pdf
- https://community.shopify.com/t/can-you-achieve-dropshipping-with-1688/19950

更新于 2026-12-04
