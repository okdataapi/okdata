网页版：https://okdata.online/zh/answers/xianyu-used-vs-taobao-new-price/

# 闲鱼二手价和淘宝新品价怎么对比？

> 用同一个关键词同时搜闲鱼和淘宝，先按标题过滤再比价。附拍立得 mini12 和 Labubu 的实跑：闲鱼 9 条只有 2 条是相机，以及要过滤掉哪些、花了多少钱。

**简短回答：**两边用同一个词搜，比之前先按标题过滤：闲鱼会把所有带这个词的东西都搜出来。okdata 搜闲鱼、淘宝各一页一共 $0.11。我们搜「拍立得 mini12」，闲鱼 9 条里 7 条不是这台相机，直接算的中位价 56 元毫无意义；真正的两台二手 mini12 标价 500 和 560，淘宝新款 mini13 最便宜 578。

想知道一样东西二手能卖多少、跟新的差多少，最直接的是闲鱼和淘宝一起搜。做二手回收、潮玩倒卖、或者品牌想看自家产品的保值情况，都绕不开这一步。手动搜两个 App 来回对照很费劲，也存不下来。

## 两个搜索

| 平台 | 接口 | 能拿到 | 价格 |
|---|---|---|---|
| 闲鱼（二手） | [闲鱼商品搜索](/zh/apis/xianyu/products/search/) | 标题、标价、地区、想要人数 | $0.035 |
| 淘宝天猫（新品） | [淘宝商品搜索](/zh/apis/taobao/products/search/) | 标题、价格、销量、店铺 | $0.075 |

拿到闲鱼商品 ID 后，还可以用[闲鱼商品详情](/zh/apis/xianyu/products/get/)看成色、浏览和收藏，$0.035 一次。

## 实跑：2026 年 12 月 6 日

用开源的 [taobao-1688-price-monitor](https://github.com/okdataapi/taobao-1688-price-monitor) 搜了两个商品，各一页，4 次搜索 $0.22：

```bash
python3 monitor.py --keyword "拍立得 mini12" --keyword "Labubu" --platforms taobao,xianyu --lang zh
```

**拍立得 mini12**：闲鱼 9 条，真正在卖相机的只有 2 条（500、560 元）。其余是 2 部 iPhone 12 mini、3 条男团专辑「mini12」的小卡、2 条拍立得出租。9 条直接算中位数是 56 元。淘宝 10 条里 7 条是新款 mini13，多数标 659，最便宜一条海外版 578。所以二手 mini12 只比新款 mini13 便宜不到 80 块。

**Labubu**：两边都混着单个盲盒、整端（闲鱼一条整端 6 个标 630）、零件（一个拉布布头 14.9），中位数（淘宝 90.71、闲鱼 112）比的不是同一种东西，得先按系列名和「整端」过滤。

## 要过滤掉什么

- **同词不同物**：「mini12」这种型号会匹配到手机、专辑；
- **出租和服务**：标题带「租」「出租」；
- **整套和零件**：「整端」「头」「配件」；
- **求购帖**：标题以「收」开头。

一般按标题关键词过滤就够了；剩下拿不准的，交给 AI 按标题分成「本品」「配件」「无关」三类。

新注册的账户一般自带 $0.20 试用额度，够这样比好几轮。

## 用到的接口

- [闲鱼商品搜索](https://okdata.online/zh/apis/xianyu/products/search/) `xianyu.products.search`：$0.035/次 · 每页约 10 个商品
- [淘宝商品搜索](https://okdata.online/zh/apis/taobao/products/search/) `taobao.products.search`：$0.075/次 · 每页约 10 个商品
- [闲鱼商品详情](https://okdata.online/zh/apis/xianyu/products/get/) `xianyu.products.get`：$0.035/次

## 更多闲鱼内容

- [闲鱼 API](https://okdata.online/zh/apis/xianyu/)
- [人在海外，如何每周监测某款商品在淘宝和闲鱼上的价格？](https://okdata.online/zh/answers/xianyu-taobao-resale-price-monitor/)
- [人在海外，怎么把同一个商品在 1688、淘宝、闲鱼上的价格放在一起比？](https://okdata.online/zh/answers/china-price-levels-1688-taobao-xianyu/)
- [海外品牌怎么查自己的商品在淘宝、1688、抖音电商和闲鱼上卖多少钱？](https://okdata.online/zh/answers/brand-price-check-china-marketplaces/)
- [闲鱼商品怎么按关键词搜索并导出？](https://okdata.online/zh/answers/xianyu-search-export/)
- [淘宝天猫的商品近 30 天到底卖了多少件，怎么查？](https://okdata.online/zh/answers/taobao-product-sales-last-30-days/)
- [商品详情接口](https://okdata.online/zh/roles/products-get/)
- [商品搜索接口](https://okdata.online/zh/roles/products-search/)
- [闲鱼热搜词：今日榜单](https://okdata.online/zh/tools/hot-search/xianyu/)

## 资料来源

这个问题出现过的地方（读取于 2026-12-06）：

- https://okdata.online/answers/xianyu-search-export/

更新于 2026-12-06
