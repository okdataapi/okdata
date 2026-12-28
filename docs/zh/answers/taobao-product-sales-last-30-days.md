网页版：https://okdata.online/zh/answers/taobao-product-sales-last-30-days/

# 淘宝天猫的商品近 30 天到底卖了多少件，怎么查？

> 淘宝搜索结果只显示「1万+人付款」这样的区间，前排看着都一样。按商品 ID 查淘宝、天猫任意商品近 30 天的付款件数，不用登录，做竞品月销表和选品用。附 12 月实跑数字。

**简短回答：**用 okdata 的淘宝商品销量接口按商品 ID 查：淘宝、天猫的商品都行，返回近 30 天的付款件数，不用登录淘宝账号，一个商品 $0.06。搜索结果只给「1万+」这样的区间，所以按销量搜一次关键词、再查前 5 个商品的准确件数，一共 $0.375。

做保温杯的商家，每个月都在盯同一件事：搜索排在前面的那几款，一个月到底卖了多少？要不要跟款，跟哪一款，定什么价？

淘宝搜索按销量排，每个商品旁边写着「1万+人付款」「1000+人付款」，这是近一个月的付款人数取整后的区间。热门词前排一溜 1万+，谁多谁少看不出来，也没法放进表里逐周比。[商品销量接口](/zh/apis/taobao/products/sales/get/)给的是具体数字：这个商品近 30 天付款了多少件，一次查一个商品 ID。

## 四个接口各管什么

| 想知道 | 接口 | 返回什么 | 价格 |
|---|---|---|---|
| 一个关键词下卖得最好的商品 | [商品搜索](/zh/apis/taobao/products/search/) | 按销量排，每页约 10 个：标题、价格、店铺、发货地、付款人数区间 | $0.075 |
| 近 30 天卖了多少件 | [商品销量](/zh/apis/taobao/products/sales/get/) | 一个商品一个数 | $0.06 |
| 各规格的价格和库存 | [商品详情](/zh/apis/taobao/products/get/) | 每个 SKU 的价格和库存、商品属性、店铺 | $0.06 |
| 竞品店铺都在卖什么 | [店铺商品](/zh/apis/taobao/shops/products/list/) | 每页约 60 个商品，带价格和近 30 天付款人数 | $0.075 |

搜索负责找出商品 ID，销量接口把每个 ID 换成一个能排序、能画图、能逐周对比的数。

## 真实跑一次

2026 年 12 月 16 日，我们在淘宝按销量搜「保温杯」。第一页 10 个商品全是天猫店，6 个标着「1万+」，4 个标着「1000+」，光看搜索页，前 6 名分不出高低。我们挑了其中两个 1万+ 的，查近 30 天销量：

| 商品 | 搜索排名 | 搜索页价格 | 搜索页标签 | 近 30 天付款件数 |
|---|---|---|---|---|
| Pingu 正版授权随行保温杯 | 1 | 154 元 | 1万+ | 43,658 |
| 316 不锈钢大容量泡茶杯 | 6 | 39.9 元 | 1万+ | 15,641 |

一次搜索加两次销量查询，共 $0.195。

- 同样标着 1万+，第一款卖了 4.4 万件，是第二款（1.6 万件）的 2.8 倍。按标签做表，这两款是并列的。
- 贵的反而卖得多。授权款的价格接近便宜款的 4 倍，销量也接近 3 倍。至少在这两款身上，联名比低价更走量，只看价格跟款就跟错了。
- 标签数的是付款人数，接口数的是付款件数。一个人买两只，前者算 1，后者算 2，比的时候别混着用。

## 用脚本按近 30 天销量重排

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def call(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]

# 按销量搜一页，取前 5 个
listings = call("/v1/taobao/products/search", query="保温杯", sort="sales",
                fields="id,title,price,sold,shop.name")["items"][:5]

# 逐个查近 30 天付款件数
rows = []
for item in listings:
    sales = call("/v1/taobao/products/sales/get", id=item["id"])["item"]
    rows.append((sales["sold_30d"] or 0, item["sold"], item["price"], item["title"], item["shop"]["name"]))

for sold_30d, label, price, title, shop in sorted(rows, reverse=True):
    print(f"{sold_30d:>8,}  搜索页 {label}+  ¥{price}  {title[:30]}  {shop}")
```

## 每周盯一个品类

1. 按销量搜品类词和自家品牌词，留下前 10 到 20 个商品 ID。
2. 每周查一次这些 ID 的近 30 天销量，连同日期存下来。
3. 这个数是滚动的 30 天合计。看月环比，拿相隔四周的两次读数比；看走势，把每周的读数连成线。相隔一周的两个数相减，并不是这一周卖的件数。
4. 有新商品冲进前 10，就查它的[商品详情](/zh/apis/taobao/products/get/)，看有哪些规格、各卖多少钱。

20 个商品每周查一次，再加每周搜一次，一个月 $5.10。1688 上也有同样的问题，列表销量到 10 万就封顶，做法见[1688 前排都是「10 万+」怎么分高低](/zh/answers/1688-best-sellers-yearly-sales/)；想知道买家为什么选它，可以[批量导出淘宝天猫评价](/zh/answers/taobao-tmall-reviews-export/)。

这些调用在 Claude、Cursor 这类 MCP 客户端里也能直接用（[okdata MCP](/zh/mcp/)），问一句「淘宝上保温杯销量前五的商品，近 30 天各卖了多少件」就行。新注册的账户一般自带 $0.20 试用额度。

## 用到的接口

- [淘宝商品销量](https://okdata.online/zh/apis/taobao/products/sales/get/) `taobao.products.sales.get`：$0.06/次
- [淘宝商品搜索](https://okdata.online/zh/apis/taobao/products/search/) `taobao.products.search`：$0.075/次 · 每页约 10 个商品
- [淘宝商品详情](https://okdata.online/zh/apis/taobao/products/get/) `taobao.products.get`：$0.06/次
- [淘宝店铺商品](https://okdata.online/zh/apis/taobao/shops/products/list/) `taobao.shops.products.list`：$0.075/次 · 每页约 60 个商品

## 更多淘宝天猫内容

- [淘宝天猫 API](https://okdata.online/zh/apis/taobao/)
- [淘宝商品 4.9 分还能信吗？怎么去掉默认好评看真实评价](https://okdata.online/zh/answers/taobao-star-ratings-default-reviews/)
- [淘宝商品搜索有没有便宜、按次付费的 API？](https://okdata.online/zh/answers/taobao-product-search-api-cheap/)
- [海外品牌怎么查自己的商品在淘宝、1688、抖音电商和闲鱼上卖多少钱？](https://okdata.online/zh/answers/brand-price-check-china-marketplaces/)
- [淘宝、天猫商品评价怎么批量导出做分析？](https://okdata.online/zh/answers/taobao-tmall-reviews-export/)
- [闲鱼二手价和淘宝新品价怎么对比？](https://okdata.online/zh/answers/xianyu-used-vs-taobao-new-price/)
- [商品详情接口](https://okdata.online/zh/roles/products-get/)
- [商品搜索接口](https://okdata.online/zh/roles/products-search/)
- [淘宝热搜词：今日榜单](https://okdata.online/zh/tools/hot-search/taobao/)

## 资料来源

这个问题出现过的地方（读取于 2026-12-16）：

- https://github.com/tmliang/Taobao_Spider/issues/2

更新于 2026-12-16
