网页版：https://okdata.online/zh/answers/xiaohongshu-shop-products-reviews/

# 怎么采集小红书商城的商品价格和买家评价？

> 按关键词拉取小红书商城里竞品的价格（元）和买家评价，商城不展示哪些数据，以及要花多少钱。

**简短回答：**用 okdata 按关键词搜小红书商城，每页 20 个商品，带现价和原价（元），每页 $0.022；再取每个商品第一页买家评价，每次 $0.022。30 个竞品的价格，加上两种排序的评价，共 $1.364。

一个卖便携咖啡机的品牌，在考虑要不要上小红书商城。拍板之前，它想先弄清已经在卖的 30 个链接的两件事：价格分布在哪个区间，买家评价里都说了什么。在 App 里刷一下午，只能得到一个印象；整理成表，才有能拿到会上讨论的数字。

## 两个接口

- [小红书商城商品搜索](/zh/apis/xiaohongshu/shop/products/search/)：按买家会输入的关键词搜，每页 20 个商品，带标题、现价和原价（元）、图片和店铺。商城不以数字显示销量，所以 `sold` 为 null。
- [小红书商城商品评价](/zh/apis/xiaohongshu/shop/products/reviews/list/)：传搜索结果里 24 位的商品 ID，返回买家的星级、评价内容、购买的款式、晒图和点赞数。App 只给第一页，大约 12 条，没有后续页可翻。

有个办法能多拿一些：同一个商品分别用 `sort=relevance` 和 `sort=latest` 各取一次。两份第一页只有部分重叠，最新的评价还能看出最近一批货有没有出问题。

## 费用

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 搜 2 页，留下最接近的 30 个商品 | 2 | $0.044 |
| 30 个商品按相关度取评价 | 30 | $0.66 |
| 同样 30 个商品取最新评价 | 30 | $0.66 |
| 合计 | 62 | $1.364 |

## 代码

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def get(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]

products = get("/v1/xiaohongshu/search/shop_products", query="便携咖啡机")["items"]
for p in products[:30]:
    seen = {}
    for order in ("relevance", "latest"):
        for r in get("/v1/xiaohongshu/list/shop_product_reviews", id=p["id"], sort=order)["items"]:
            seen[r["id"]] = r
    low = [r["text"] for r in seen.values() if (r["rating"] or 5) <= 3]
    print(p["title"][:30], p["price"], p["original_price"], len(seen), "条评价，三星及以下", len(low), "条")
```

## 商城不给的东西

- **单个商品的评价深度。** 每个商品两页，足够看出 30 个商品里反复出现的问题，但读不全某一个商品的全部评价。
- **销量。** 没有销量数字。想看需求热度，可以用[小红书笔记搜索](/zh/apis/xiaohongshu/notes/search/)，数一数有多少笔记提到这个商品、互动怎么样。
- **到手价。** 返回的是商品页上标的价格，结算时的优惠券和店铺折扣可能让实际价格更低。
- **评价人身份。** 昵称是商城打了码的，只有这些。

## 其他做法

自己店铺的数据，在商家后台千帆里要全得多：订单、流量、每一条评价都有。小红书上关于商品的讨论大多发生在笔记里，可以配合[笔记评论](/zh/apis/xiaohongshu/notes/comments/list/)看没被筛选过的说法。如果你主要在天猫、京东卖，那里单个商品的评价量大得多，不过这套接口不覆盖。只看五个商品的话，手动翻一翻也够了。完整流程见[选品定价](/zh/solutions/product-research/)，品牌口碑见[口碑研究](/zh/solutions/word-of-mouth/)。

## 用到的接口

- [小红书商城商品搜索](https://okdata.online/zh/apis/xiaohongshu/shop/products/search/) `xiaohongshu.shop.products.search`：$0.022/次 · 每页约 20 个商品
- [小红书商城商品评价](https://okdata.online/zh/apis/xiaohongshu/shop/products/reviews/list/) `xiaohongshu.shop.products.reviews.list`：$0.022/次 · 每页约 12 条评价

## 更多小红书内容

- [小红书 API](https://okdata.online/zh/apis/xiaohongshu/)
- [小红书 API Python 教程：笔记、博主和评论（2026）](https://okdata.online/zh/guides/xiaohongshu-api-python/)
- [怎么按关键词批量导出小红书评论](https://okdata.online/zh/guides/xiaohongshu-note-comments/)
- [怎么在小红书蒲公英按报价和阅读量筛达人](https://okdata.online/zh/guides/xiaohongshu-pgy-creator-rates/)
- [怎么搜索小红书笔记并导出成 CSV 表格](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/)
- [怎么批量分析竞品的买家评价，找出差评痛点来选品？](https://okdata.online/zh/answers/product-review-mining/)
- [view=compact 和 fields= 是做什么的，会影响价格吗？](https://okdata.online/zh/answers/api-view-fields-params/)
- [扣子（Coze）或 Dify 工作流里，怎么不用 Cookie 拿到抖音、小红书数据？](https://okdata.online/zh/answers/coze-dify-douyin-xiaohongshu-data/)
- [留学选校：怎么批量看小红书和知乎上学生怎么聊一所海外大学？](https://okdata.online/zh/answers/chinese-students-university-xiaohongshu-zhihu/)
- [怎么做一个每天早上把微博、抖音、B站、小红书热榜用 AI 总结后推到群里的机器人？](https://okdata.online/zh/answers/ai-hot-search-digest-bot/)
- [自己爬还是按次调用数据接口：成本、维护和风险](https://okdata.online/zh/compare/scraping-vs-data-api/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [社媒数据 MCP 服务器：自己部署还是用托管的](https://okdata.online/zh/compare/social-media-data-mcp-servers/)
- [让 AI 读小红书、抖音、公众号的 MCP 有哪些？开源自部署、浏览器自动化、托管 3 类怎么选（Claude、Cursor、豆包）](https://okdata.online/zh/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/zenvor/xhs-review-image-saver/issues/3

更新于 2026-11-12
