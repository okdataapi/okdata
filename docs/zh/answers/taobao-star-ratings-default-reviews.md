网页版：https://okdata.online/zh/answers/taobao-star-ratings-default-reviews/

# 淘宝商品 4.9 分还能信吗？怎么去掉默认好评看真实评价

> 热销商品的评价里，大半可能是系统自动填的默认五星。怎么批量拉评价、去掉默认好评、只看写了字的那些，附一次实跑数据。

**简短回答：**光看星级不太能信。买家确认收货不写评价，平台会自动填一条「该用户觉得商品非常好，给出5星好评」，所以 4.9 分里可能大半是没人写的好评。2026 年 12 月拉了 3 款热销电热毯的 119 条最新评价，75 条是这种默认文字。用okdata批量拉评价，去掉默认好评再看剩下的，一个商品拉 2 页约 40 条，$0.15。

选品、找竞品、决定要不要拿样，第一眼看的往往是销量和星级。但淘宝的星级有个先天问题：买家不写评价，平台会替他写。

## 星级为什么普遍偏高

确认收货后没写评价，系统会自动生成一条「该用户觉得商品非常好，给出5星好评」，有时是四星的「该用户觉得商品还不错」。这些照样算进平均分。再加上有些商家搞「好评返现」，写了字的评价也会往好里偏。

所以平均分说明不了太多，要看的是写了字的评价有多少、在说什么。

## 一次实跑

2026 年 12 月 3 日，在淘宝搜「电热毯」，取搜索前排的 3 款，用开源脚本 [review-pain-points](https://github.com/okdataapi/review-pain-points) 各拉最新 2 页评价。一次搜索加 6 页评价，共 $0.301。

| 商品 | 评价数 | 写了字的 | 平均星级 |
|---|---|---|---|
| 彩虹官方旗舰店电热毯 | 39 | 7 | 4.92 |
| 奥克斯石墨烯电热毯 | 40 | 24 | 4.88 |
| 51.9 元的白牌电热毯 | 40 | 12 | 4.88 |

119 条里 75 条是默认文字：68 条五星「非常好」，7 条四星「还不错」。牌子最响的彩虹，39 条里只有 7 条有内容。

有用的信息都在写了字的那几十条里。石墨烯那款唯一一条 1 星说：标签上没有任何石墨烯标识，其实就是普通电热毯，厚度还不如普通的，「就这样的质量还要好评返20」。白牌那款一条五星顺带提了句「线稍微有点短」。这两条在 4.88 分里都看不出来。

## 怎么批量看一个商品

1. **拿商品 ID**：`item.taobao.com` 或 `detail.tmall.com` 链接里 `id=` 后面那串数字。还没定商品的话，先用[淘宝商品搜索](/zh/apis/taobao/products/search/)按关键词找，每页 $0.075，结果里有价格、销量区间和店铺。
2. **拉最新评价**：[淘宝商品评价](/zh/apis/taobao/products/reviews/list/)每页约 20 条，带星级、正文、时间和购买规格，每页 $0.075。不用淘宝账号，也不用 Cookie。
3. **去掉默认好评**，以及只写了「好评」「可以」的。
4. **先看低星，再看五星里带「就是、有点、不过」的句子。** 脚本把第 2 到 4 步都做了，出一份 Markdown 报告和一个 CSV；配上任意 OpenAI 兼容的模型，报告开头还会多一段总结。

一次比 5 个候选商品、每个 2 页，$0.75。接上 [okdata MCP](/zh/mcp/) 之后，也可以直接问 Claude 或 Cursor：「拉淘宝商品 842654152684 最近 40 条评价，去掉默认好评，把吐槽归一下类。」

## 局限

- 2 页是最新的 40 条左右，不代表全部评价，销量稳定的商品可以多拉几页。
- 默认好评的占比随品类、季节变化，上面 119 条里 75 条只是一个样本。
- 写了字的评价少不等于商品有问题，只说明平均分背后的真实反馈很少。

新账号新 key 自带 $0.20 试用额度。

## 用到的接口

- [淘宝商品搜索](https://okdata.online/zh/apis/taobao/products/search/) `taobao.products.search`：$0.075/次 · 每页约 10 个商品
- [淘宝商品评价](https://okdata.online/zh/apis/taobao/products/reviews/list/) `taobao.products.reviews.list`：$0.075/次 · 每页约 20 条评价
- [淘宝商品详情](https://okdata.online/zh/apis/taobao/products/get/) `taobao.products.get`：$0.06/次

## 更多淘宝天猫内容

- [淘宝天猫 API](https://okdata.online/zh/apis/taobao/)
- [淘宝商品搜索有没有便宜、按次付费的 API？](https://okdata.online/zh/answers/taobao-product-search-api-cheap/)
- [海外品牌怎么查自己的商品在淘宝、1688、抖音电商和闲鱼上卖多少钱？](https://okdata.online/zh/answers/brand-price-check-china-marketplaces/)
- [淘宝、天猫商品评价怎么批量导出做分析？](https://okdata.online/zh/answers/taobao-tmall-reviews-export/)
- [淘宝天猫的商品近 30 天到底卖了多少件，怎么查？](https://okdata.online/zh/answers/taobao-product-sales-last-30-days/)
- [闲鱼二手价和淘宝新品价怎么对比？](https://okdata.online/zh/answers/xianyu-used-vs-taobao-new-price/)
- [商品详情接口](https://okdata.online/zh/roles/products-get/)
- [商品评价接口](https://okdata.online/zh/roles/products-reviews-list/)
- [商品搜索接口](https://okdata.online/zh/roles/products-search/)
- [淘宝热搜词：今日榜单](https://okdata.online/zh/tools/hot-search/taobao/)

## 资料来源

这个问题出现过的地方（读取于 2026-12-03）：

- https://github.com/okdataapi/review-pain-points

更新于 2026-12-03
