网页版：https://okdata.online/zh/answers/xianyu-taobao-resale-price-monitor/

# 人在海外，如何每周监测某款商品在淘宝和闲鱼上的价格？

> 每周检索淘宝和闲鱼，记录最低价、中位价、最高价，在二手价逼近零售价或跌破批发价时及时提示。

**简短回答：**通过okdata每周对每个商品各检索一次淘宝和闲鱼并保存价格：淘宝每次 $0.075，闲鱼每次 $0.035，海外可直接调用，无需国内账号。每周监测 25 个商品，费用为每周 $2.75。

在海外转售中国商品，或收购国内二手货源出口（相机、手机、潮玩、品牌商品等）的经营者，需要同时关注两个价格。淘宝天猫决定国内消费者支付的零售价；闲鱼作为国内最大的二手交易平台，反映同款商品二手或「全新未拆」转卖的成交区间，并且在商品热度下降或集中抛售时最先出现变化。闲鱼在海外基本无法正常使用。每周定时调用接口，即可获得两个平台的价格时间序列。

## 使用的接口

- [淘宝商品搜索](/zh/apis/taobao/products/search/)：返回标题、到手价与原价、近期付款人数、店铺及发货地。可按销量排序、只看天猫，或设定价格区间以排除配件。价格为搜索列表所示价格，常为券后价。
- [闲鱼商品搜索](/zh/apis/xianyu/products/search/)：返回标题、标价与原价、卖家及所在地区。按最新发布排序可查看本周新上架商品，也可按价格排序。
- [闲鱼商品详情](/zh/apis/xianyu/products/get/)：针对需要重点跟踪的商品，返回成色、浏览数、想要数、收藏数及卖家已售件数。「想要」人数不在搜索结果中，却是闲鱼上最直接的需求信号。

## 每周执行流程

对每个商品关键词（型号效果最佳，例如相机型号）：分别检索两个平台，剔除标题不符的结果，再按平台记录日期、条数、最低价、中位价和最高价，保存为表格。连续四周后即可形成趋势。建议设置以下提示：

- **闲鱼中位价低于淘宝的六成**：二手供给增加，适合收货，不利于出售新品。
- **淘宝中位价明显下降**：可能是降价或新款上市，补货前应先核实。
- **闲鱼「全新」新上架数量骤增**：通常意味着渠道库存外流。

在 AI 助手中接入 `https://api.okdata.online/mcp`（参见 [MCP 页面](/zh/mcp/)）后，可按清单执行每周检查，例如：「这 25 个型号，分别给出淘宝和闲鱼的中位价，并与上周的表格对比。」

如需加入批发价作为第三个价位，参见[1688、淘宝、闲鱼比价](/zh/answers/china-price-levels-1688-taobao-xianyu/)；一次性批量导出，参见[闲鱼搜索导出](/zh/answers/xianyu-search-export/)。

## 费用

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 25 个商品，两个平台各一次 | 50 | $2.75 |
| 每周执行，持续一年 | 2,600 | $143.00 |
| 每周每个商品另查 5 条闲鱼详情 | 每周 125 | 每周 $4.375 |

按次计费；新注册的账户一般自带 $0.20 试用额度。

## 用到的接口

- [淘宝商品搜索](https://okdata.online/zh/apis/taobao/products/search/) `taobao.products.search`：$0.075/次 · 每页约 10 个商品
- [闲鱼商品搜索](https://okdata.online/zh/apis/xianyu/products/search/) `xianyu.products.search`：$0.035/次 · 每页约 10 个商品
- [闲鱼商品详情](https://okdata.online/zh/apis/xianyu/products/get/) `xianyu.products.get`：$0.035/次

## 更多淘宝天猫内容

- [淘宝天猫 API](https://okdata.online/zh/apis/taobao/)
- [闲鱼二手价和淘宝新品价怎么对比？](https://okdata.online/zh/answers/xianyu-used-vs-taobao-new-price/)
- [人在海外，怎么把同一个商品在 1688、淘宝、闲鱼上的价格放在一起比？](https://okdata.online/zh/answers/china-price-levels-1688-taobao-xianyu/)
- [海外品牌怎么查自己的商品在淘宝、1688、抖音电商和闲鱼上卖多少钱？](https://okdata.online/zh/answers/brand-price-check-china-marketplaces/)
- [闲鱼商品怎么按关键词搜索并导出？](https://okdata.online/zh/answers/xianyu-search-export/)
- [淘宝天猫的商品近 30 天到底卖了多少件，怎么查？](https://okdata.online/zh/answers/taobao-product-sales-last-30-days/)
- [商品详情接口](https://okdata.online/zh/roles/products-get/)
- [商品搜索接口](https://okdata.online/zh/roles/products-search/)
- [淘宝热搜词：今日榜单](https://okdata.online/zh/tools/hot-search/taobao/)

## 资料来源

这个问题出现过的地方（读取于 2026-12-04）：

- https://github.com/Usagi-org/ai-goofish-monitor

更新于 2026-12-04
