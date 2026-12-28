网页版：https://okdata.online/zh/answers/1688-supplier-search-outside-china/

# 人在海外做亚马逊或独立站，怎么让 AI 或脚本去 1688 找货源、查工厂价？

> 不用 1688 账号，海外的脚本或 AI 智能体也能按关键词搜 1688 货源，拿到人民币批发价、起批量和供应商信息，再和速卖通的美元价格放在一起比。

**简短回答：**别让智能体去开 1688 网页，改成调接口：okdata 在任何国家都能返回 1688 公开商品，不需要 1688 账号。按关键词搜一次 $0.035，返回 20 个商品，带人民币批发价、起批量和供应商；同样的词在速卖通搜一次 $0.022，价格是美元。在 1688 搜 3 个词、打开 20 个商品、读其中 5 个的评价，合计 $1.155。

一位在美国做 Shopify 的卖家想上一款手摇磨豆机。下样品单之前，她要先弄清三件事：国内供应商的批发价多少，哪些是工厂、哪些是贸易商，同款在速卖通卖多少钱。最省事的想法是让 AI 智能体自己去逛 1688，可这条路常常在门口就断了：至少有一款常用编程智能体的浏览器工具，按网站安全策略拒绝打开 1688.com 和 aliexpress.com，只读调研也不放行。2026 年 6 月有用户在 GitHub 上报过，10 月又有人报了 1688 的同样问题。改成调接口，就用不着浏览器了：脚本或智能体发请求，okdata 去读 1688 和速卖通的公开页面，返回 JSON，程序跑在哪个国家都一样。

## 找货要用的六个接口

- [1688 商品搜索](/zh/apis/alibaba_1688/products/search/)：按关键词搜货源，可用综合、销量或价格排序，也能按人民币限价格区间。每个商品带标题、价格、币种、销量，以及供应商名称和会员 ID；`ext` 里还有起批量、回头率、是否标为工厂、开店年限和所在地。
- [1688 商品详情](/zh/apis/alibaba_1688/products/get/)：按 ID 取一个商品，有价格区间和阶梯批发价、起批量、年销量、各规格和库存、运费和发货地、图片和视频。这些字段大多在 `ext` 里，商品类接口默认就返回完整视图（`view=full`）。
- [1688 商品评价](/zh/apis/alibaba_1688/products/reviews/list/)：采购商的星级、内容、日期和买的规格，每页 10 条，综合排序或最新在前。
- [1688 店铺商品](/zh/apis/alibaba_1688/shops/products/list/)：一个供应商在卖的全部商品。会员 ID 从搜索结果里拿，以 `b2b-` 开头。返回批发价和代发价、销量、类目和上架时间。
- [速卖通商品搜索](/zh/apis/aliexpress/products/search/)：标题、美元价格、销量和星级。价格随你传的收货国家 `country` 变化，默认美国。可按默认顺序、销量或价格排。
- [速卖通商品评价](/zh/apis/aliexpress/products/reviews/list/)：星级、内容、日期、买的款式、晒图和"有用"票数，每页 20 条。写了字的评价还带一份英文翻译，在 `translation` 字段里；只打星没写字的没有。

## 中文进，人民币出

- 1688 不做翻译。标题、供应商名称和评价都按原文返回，是中文（只有速卖通评价附带英文 `translation`）。用中文关键词搜，搜「手摇咖啡磨豆机」，别搜 manual coffee grinder。英文需求交给模型先翻成中文关键词，结果再让它写成英文总结。
- 1688 的价格是人民币（`currency: "CNY"`），`price_min` 和 `price_max` 也按元填。速卖通是美元。按当天汇率换算，再加上自己估的头程运费，两边才好比。
- 搜索结果里每个商品只有一个价，是最便宜那个规格的价格。不同采购量对应的阶梯价，要到商品详情里看。

## 跑一遍，花多少

| 步骤 | 调用次数 | 费用 |
|---|---|---|
| 1688 搜 3 个中文关键词，各一页 | 3 | $0.105 |
| 打开最有希望的 20 个商品看详情 | 20 | $0.70 |
| 其中 5 个读评价，各翻 2 页 | 10 | $0.35 |
| 1688 部分小计 | 33 | $1.155 |
| 同样 3 个词用英文在速卖通搜 | 3 | $0.066 |
| 速卖通 5 个竞品读评价 | 5 | $0.0125 |
| 看中的 2 家供应商，各看店铺商品第一页 | 2 | $0.07 |
| 整套下来 | 43 | $1.3035 |

价格以美元计。余额预充值，海外卖家用银行卡就行，支付宝、微信支付也可以；新注册的账户一般自带 $0.20 试用额度。

## 代码

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def call(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]

# 1688：中文关键词，价格是人民币。view=full（商品类接口的默认值）会在 ext 里带起批量和供应商信息
offers = call("/v1/alibaba_1688/products/search", query="手摇咖啡磨豆机", sort="sales", view="full",
              fields="id,url,title,price,currency,sold,shop.id,shop.name,ext.min_order,ext.factory,ext.location")["items"]

# 速卖通：同款用英文搜，价格是发往收货国家的美元价
retail = call("/v1/aliexpress/products/search", query="manual coffee grinder", sort="sales", country="US",
              fields="id,url,title,price,currency,sold,rating")["items"]

for o in offers[:5]:
    x = o["ext"]
    print(o["price"], o["currency"], "起批", x["min_order"], "工厂:", x["factory"], x["location"], o["url"])
for r in retail[:5]:
    print(r["price"], r["currency"], "销量", r["sold"], "星级", r["rating"], r["url"])
```

两份结果一起交给模型，比如这样交代："把 1688 标题翻成英文，按我给的汇率把人民币换成美元，标出价格比速卖通低得多的货源"。想看阶梯价，把 `offers[0]["id"]` 传给商品详情；想看这家还卖什么，把 `shop.id` 传给店铺商品。

## 在 Claude、Cursor 等智能体里用

把 okdata 的 MCP 服务（https://api.okdata.online/mcp）连同 API key 加进客户端，各客户端的配置见 [MCP 页面](/zh/mcp/)。之后直接用自然语言问：

- 在 1688 搜「手摇咖啡磨豆机」，按销量排，只留标为工厂的供应商，列出人民币价格、起批量和所在城市。
- 在速卖通搜 manual coffee grinder，发往美国，把卖得最好的 5 个和上面的 1688 货源放在一张表里。

`find`、`describe` 查接口和价格，`read_more` 读完被截断的长结果，`account` 查余额，这四个都免费。`call` 真正执行调用，和 HTTP 接口一样计费。

## 容易卡住的地方

- 每翻一页算一次调用。请求到了 1688 就计费，搜不到结果、商品已下架也一样。参数写错、余额不足，在请求 1688 之前就被拦下的，不扣钱。
- 商品类接口默认返回完整视图。改传 `view=standard` 或 `compact` 时，起批量、是否工厂、阶梯价和运费这些字段不会返回。
- 1688 评价每页 10 条，想多看就多翻几页，每页单独计费。
- 速卖通搜索结果里没有店铺信息，速卖通商品详情接口目前暂停。比价先用搜索结果和评价。
- 这里只做调研。不会替你联系供应商、下单或付款，这些还得在 1688 上自己办，或者交给采购代理。

## 其他路子

1688 有自己的开放平台 open.1688.com，面向开发者，文档是中文的。有位海外开发者在 GitHub 上说，开发者账号"不太好开"。登录态浏览器工具和开源爬虫，要在你电脑上一直保持 1688 登录，登录过期或页面改版就会断。采购代理负责找货、砍价和发货，按服务收费，适合真正下单的阶段；接口适合下单前的调研，几百个货源拉进表格慢慢筛。拿评价反推选品，可以看[竞品差评分析](/zh/answers/product-review-mining/)和[选品调研方案](/zh/solutions/product-research/)。

## 用到的接口

- [1688 商品搜索](https://okdata.online/zh/apis/alibaba_1688/products/search/) `alibaba_1688.products.search`：$0.035/次 · 每页约 20 个商品
- [1688 商品详情](https://okdata.online/zh/apis/alibaba_1688/products/get/) `alibaba_1688.products.get`：$0.035/次
- [1688 商品评价](https://okdata.online/zh/apis/alibaba_1688/products/reviews/list/) `alibaba_1688.products.reviews.list`：$0.035/次 · 每页约 10 条评价
- [1688 店铺商品](https://okdata.online/zh/apis/alibaba_1688/shops/products/list/) `alibaba_1688.shops.products.list`：$0.035/次 · 每页约 20 个商品
- [速卖通商品搜索](https://okdata.online/zh/apis/aliexpress/products/search/) `aliexpress.products.search`：$0.022/次 · 每页约 20 个商品
- [速卖通商品评价](https://okdata.online/zh/apis/aliexpress/products/reviews/list/) `aliexpress.products.reviews.list`：$0.0025/次 · 每页约 20 条评价

## 更多1688内容

- [1688 API](https://okdata.online/zh/apis/alibaba_1688/)
- [1688 按销量排，前面一排都是「10 万+」，怎么看出哪款真卖得最多？](https://okdata.online/zh/answers/1688-best-sellers-yearly-sales/)
- [1688 一个店铺的全部商品怎么导出？能按销量排吗？](https://okdata.online/zh/answers/1688-shop-all-products-export/)
- [如何通过接口获取 1688 商品的阶梯批发价、起批量和运费？](https://okdata.online/zh/answers/1688-tiered-price-moq-shipping-fee/)
- [同一商品，1688 比速卖通便宜多少？如何用接口核实？](https://okdata.online/zh/answers/aliexpress-vs-1688-price-gap/)
- [人在海外，怎么把同一个商品在 1688、淘宝、闲鱼上的价格放在一起比？](https://okdata.online/zh/answers/china-price-levels-1688-taobao-xianyu/)
- [商品详情接口](https://okdata.online/zh/roles/products-get/)
- [商品评价接口](https://okdata.online/zh/roles/products-reviews-list/)
- [商品搜索接口](https://okdata.online/zh/roles/products-search/)
- [1688 热搜词：今日榜单](https://okdata.online/zh/tools/hot-search/1688/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-17）：

- https://github.com/openai/codex/issues/30354
- https://github.com/openai/codex/issues/51945
- https://github.com/dako2/100_website_vibe_coding/issues/1
- https://github.com/mastertang/AlibabaApi/issues/1

更新于 2026-12-22
