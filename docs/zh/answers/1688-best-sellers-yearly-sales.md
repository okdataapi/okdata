网页版：https://okdata.online/zh/answers/1688-best-sellers-yearly-sales/

# 1688 按销量排，前面一排都是「10 万+」，怎么看出哪款真卖得最多？

> 1688 搜索结果里的销量是取整的约数，到 10 万就封顶，排在前面的看着都一样。按商品 ID 读详情里的年销量再重排就分得出高低。附 2026 年 12 月两次实跑的数字、代码和花费。

**简短回答：**用 okdata 的 1688 商品搜索按销量排一遍，再用商品详情接口把排在前面的逐个读一遍：搜索结果里的销量是取整的约数，到 10 万就封顶；详情里有这款商品的年销量，按它重排，谁真卖得多就清楚了。搜一页加读 10 个详情共 $0.385，不用登录 1688。

在 1688 上找爆款，一般是搜关键词、按销量排、看前几名。词一热门，前几名就分不出来了：搜索结果里的销量是个约数，到 10 万就不再往上涨，排在前面的全是「10 万+」。

商品详情里有更准的数：年销量。一个个点开太慢；用接口读，一个商品一次调用，交给脚本或 AI 重排，几秒钟就好。

## 搜索结果和商品详情各给什么

| | [1688 商品搜索](/zh/apis/alibaba_1688/products/search/) | [1688 商品详情](/zh/apis/alibaba_1688/products/get/) |
|---|---|---|
| 销量 | 取整的约数，到 10 万封顶 | 年销量，具体到个位 |
| 价格 | 列表价，一般是最便宜的那一档 | 价格区间和阶梯批发价 |
| 其他 | 标题、店铺、链接 | 起批量、规格和库存、运费和发货地、图片 |
| 每次调用 | $0.035，一页约 20 个 | $0.035，一个商品 |

## 两次实跑

2026 年 12 月 14 日上午，我们按销量搜了两个词，再按 ID 把排在前面的商品读了一遍。

**平安果包装盒。** 离平安夜还有 10 天，搜一页加读 10 个详情，$0.385。

| 搜索排名 | 搜索页销量 | 年销量 | 单价（元） |
|---|---|---|---|
| 1 | 10 万+ | 1,472,633 | 0.23 |
| 2 | 10 万+ | 221,487 | 0.23 |
| 3 | 10 万+ | 216,006 | 0.14 |
| 4 | 10 万+ | 140,175 | 0.18 |
| 5 | 10 万+ | 120,659 | 0.14 |

前 5 个都是「10 万+」，年销量从 12 万到 147 万，第 1 是第 5 的 12 倍。第 1 名一款比第 2 到第 10 名加起来（110 万）还多。第 1 和第 2 标题一字不差，单价都是 2 毛 3，一家在义乌，一家在河北白沟，年销量一个 147 万、一个 22 万。只看搜索页，这两款分不出来。

**手机支架。** 第一页 20 个全是「10 万+」。读前 7 个的详情（$0.28），年销量从 148 万到 460 万，第 1 名是一款磁吸车载支架。可这 20 个里真是支架的只有 7 个：9 个是贴在手机壳上的引磁片，4 个是硅胶吸盘贴。宽泛的词按销量排，便宜配件会挤到前面，排名前先按标题筛一遍。

## 按年销量重排一页搜索结果

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def call(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]

offers = call("/v1/alibaba_1688/products/search", query="手机支架", sort="sales",
              fields="id,title,price,sold,shop.name")["items"]

# 先去掉配件，再逐个读年销量
keep = [o for o in offers if "引磁" not in o["title"] and "吸盘" not in o["title"]][:10]
rows = []
for o in keep:
    item = call("/v1/alibaba_1688/products/get", id=o["id"])["item"]
    rows.append((item["sold"], item["price"], item["title"], item["shop"]["name"], item["url"]))

for sold, price, title, shop, url in sorted(rows, reverse=True):
    print(f"{sold:>10,}  ¥{price}  {title[:30]}  {shop}  {url}")
```

## 重排之后还要看三件事

- **同标题不等于同销量。** 1688 上标题一字不差的很常见，销量算在每个商品上，不算在「这款货」上。想看还有谁在卖同款，拿主图走[以图搜货](/zh/apis/alibaba_1688/products/search_by_image/)；想看一家店还卖什么，用[店铺商品](/zh/apis/alibaba_1688/shops/products/list/)。
- **价格以详情为准。** 列表价一般是最便宜的一档，有时是另一个规格。上面那款壁挂手机支架，搜索页写 0.02 元，详情里是 0.20 元。阶梯价和起批量见[这篇](/zh/answers/1688-tiered-price-moq-shipping-fee/)。
- **「按销量」是 1688 自己的排序。** 它不完全按页面上的约数排：平安果盒那次，显示 9.2 万的排在第 13，排在显示 7 万、6.4 万的后面。

## 在 Claude、Cursor 里直接问

接上 okdata 的 MCP 服务（https://api.okdata.online/mcp），各客户端的设置见 [MCP 页面](/zh/mcp/)。然后可以这样问：

- 「在 1688 按销量搜平安果包装盒，把前 10 个的年销量都读出来，按年销量重排，标出标题相同的。」

三个词每周查一次、每个词读 10 个详情，一个月 $4.62。新注册的账户一般自带 $0.20 试用额度。

## 用到的接口

- [1688 商品搜索](https://okdata.online/zh/apis/alibaba_1688/products/search/) `alibaba_1688.products.search`：$0.035/次 · 每页约 20 个商品
- [1688 商品详情](https://okdata.online/zh/apis/alibaba_1688/products/get/) `alibaba_1688.products.get`：$0.035/次
- [1688 店铺商品](https://okdata.online/zh/apis/alibaba_1688/shops/products/list/) `alibaba_1688.shops.products.list`：$0.035/次 · 每页约 20 个商品
- [1688 以图搜货](https://okdata.online/zh/apis/alibaba_1688/products/search_by_image/) `alibaba_1688.products.search_by_image`：$0.035/次 · 每页约 20 个商品

## 更多1688内容

- [1688 API](https://okdata.online/zh/apis/alibaba_1688/)
- [人在海外做亚马逊或独立站，怎么让 AI 或脚本去 1688 找货源、查工厂价？](https://okdata.online/zh/answers/1688-supplier-search-outside-china/)
- [1688 一个店铺的全部商品怎么导出？能按销量排吗？](https://okdata.online/zh/answers/1688-shop-all-products-export/)
- [人在海外，如何凭一张图片在 1688 找到同款货源？](https://okdata.online/zh/answers/1688-search-by-image-same-product/)
- [如何通过接口获取 1688 商品的阶梯批发价、起批量和运费？](https://okdata.online/zh/answers/1688-tiered-price-moq-shipping-fee/)
- [人在海外，怎么把同一个商品在 1688、淘宝、闲鱼上的价格放在一起比？](https://okdata.online/zh/answers/china-price-levels-1688-taobao-xianyu/)
- [商品详情接口](https://okdata.online/zh/roles/products-get/)
- [商品搜索接口](https://okdata.online/zh/roles/products-search/)
- [1688 热搜词：今日榜单](https://okdata.online/zh/tools/hot-search/1688/)

## 资料来源

这个问题出现过的地方（读取于 2026-12-14）：

- https://www.amz123.com/ask/7qJ3dB4j
- https://www.helium10.com/blog/save-money-sourcing-with-1688-com/

更新于 2026-12-14
