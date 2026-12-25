网页版：https://okdata.online/zh/guides/tiktok-shop-product-reviews/

# 怎么按关键词批量采集 TikTok Shop 商品评价

> 按关键词搜 TikTok Shop 商品，读每个商品的价格、销量和评分，再把买家评价一页页拉进表格：country 参数怎么填、Python 代码和花费。

按顺序用三个接口：TikTok Shop 商品搜索、商品详情，再逐页拉商品评价。下面的示例一共 10 次调用，花费 $0.0455；请求到了平台的调用，返回为空、查不到或出错也照常计费。

更新于 2026-11-12

要做的事：你准备在 TikTok Shop 上卖、采购或者对比某类商品，想知道买家对已经在卖的那些商品怎么说。平均星级把最有用的东西藏起来了，评价正文才会告诉你哪个尺码偏小、哪根带子一周就断、买家有什么意外的惊喜。这里的做法是：按关键词搜商城，挑评价最多的几个商品查详情，再一页页读它们的评价。最后得到两个 CSV：商品表（价格、销量、评分、店铺）和评价表（星级、内容、购买的款式、晒图、是否已验证购买）。

TikTok 自己的 Shop API 是给卖家读自己店铺用的，帮不上看别人商品的忙，区别见[没有卖家账号能不能用 API 拿 TikTok Shop 商品和评价](https://okdata.online/zh/answers/tiktok-shop-product-review-api/)。下面这几个接口读的是买家能看到的公开商品页，用 API key 调用，不需要 TikTok 账号。

## 分步操作

三个接口都有 `country` 参数，填商城所在市场的 ISO 国家代码。默认是 `US`，也是数据最全的市场。其他市场填对应代码也能用，只是覆盖薄一些，先试一次再批量跑。三次调用用同一个 `country`；跨市场比价前先看 `currency`。

### 第一步：搜商品

[TikTok Shop 商品搜索](https://okdata.online/zh/apis/tiktok/shop/products/search/)的参数是 `query` 和 `country`。一次调用返回约 30 个商品，每次 $0.005。每个商品有 `id`、`url`、`title`、`price`、`original_price`、`currency`、`sold`、`rating`、`reviews`（评价数）、一张图片和 `shop`（店铺 ID 和名称）。挑哪些商品值得读评价，看 `reviews`。

```bash
curl -G "https://api.okdata.online/v1/tiktok/search/shop_products" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=posture corrector' \
  --data-urlencode 'country=US'
```

### 第二步：查每个商品的详情

[TikTok Shop 商品详情](https://okdata.online/zh/apis/tiktok/shop/products/get/)用商品 `id`，或者用 `url` 传商品页链接（比如 `https://www.tiktok.com/shop/pdp/1731859027465331722`），再加上 `country`。每次 $0.0035，返回当前价格和折扣、销量、评分、评价数和全部图片。加上 `view=full`，`ext` 里还有 `shop_rating`、`shop_followers` 和商品的 `specifications`，材质、尺寸这类信息就列在那里。

```bash
curl -G "https://api.okdata.online/v1/tiktok/get/shop_product" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=1731859027465331722' \
  --data-urlencode 'country=US' \
  --data-urlencode 'view=full'
```

### 第三步：逐页读评价

[TikTok Shop 商品评价](https://okdata.online/zh/apis/tiktok/shop/products/reviews/list/)的商品 `id` 必填，另加 `country`。一次调用返回约 20 条评价，每次 $0.005。每条有 `rating`（1 到 5 星）、`text`、`variant`（买的尺码或颜色）、`images`（买家晒图）、`verified_purchase`、`published_at` 和 `author_name`（商城一般会打码）。下一页就把 `page.next_cursor` 作为 `cursor` 传回去；`page.has_more` 为 `false` 时停下。

```bash
curl -G "https://api.okdata.online/v1/tiktok/list/shop_product_reviews" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=1731859027465331722' \
  --data-urlencode 'country=US'
```

### 第四步：用 Python 串起来

脚本对一个关键词跑完三步，写出 `shop_products.csv` 和 `shop_reviews.csv`。`REVIEW_PAGES` 控制每个商品读几页评价，也就控制了花费上限。

```python
import csv
import os
import requests

API = "https://api.okdata.online"
HEADERS = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
QUERY, COUNTRY = "posture corrector", "US"
PRODUCTS = 3       # 读几个商品
REVIEW_PAGES = 2   # 每个商品读几页评价；每页一次调用


def get(path, **params):
    body = requests.get(API + path, headers=HEADERS, params={**params, "country": COUNTRY}, timeout=60).json()
    if body["code"] == "not_found":
        return None  # 已下架：照常计费，跳过即可
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']} (charged: {body['charged']})")
    return body


found = get("/v1/tiktok/search/shop_products", query=QUERY)["data"]["items"]
found = sorted(found, key=lambda p: p["reviews"] or 0, reverse=True)[:PRODUCTS]

products, reviews = [], []
for p in found:
    body = get("/v1/tiktok/get/shop_product", id=p["id"], view="full")
    if not body:
        continue
    products.append(body["data"]["item"])
    cursor = None
    for _ in range(REVIEW_PAGES):
        page = get("/v1/tiktok/list/shop_product_reviews", id=p["id"], **({"cursor": cursor} if cursor else {}))
        if not page:
            break
        reviews.extend(page["data"]["items"])
        if not page["page"]["has_more"]:
            break
        cursor = page["page"]["next_cursor"]

with open("shop_products.csv", "w", newline="", encoding="utf-8-sig") as f:
    out = csv.writer(f)
    out.writerow(["product_id", "title", "price", "original_price", "currency", "sold", "rating", "reviews", "shop", "shop_rating"])
    for p in products:
        out.writerow([p["id"], p["title"], p["price"], p["original_price"], p["currency"], p["sold"],
                      p["rating"], p["reviews"], p["shop"]["name"], p["ext"].get("shop_rating")])

with open("shop_reviews.csv", "w", newline="", encoding="utf-8-sig") as f:
    out = csv.writer(f)
    out.writerow(["product_id", "review_id", "rating", "text", "variant", "photos", "verified", "published_at"])
    for r in reviews:
        out.writerow([r["product_id"], r["id"], r["rating"], r["text"], r["variant"],
                      len(r["images"] or []), r["verified_purchase"], r["published_at"]])
```

按默认值跑就是上面的示例：10 次调用，约 120 条评价。10 个商品、每个读 5 页评价的话，一共是 $0.29。

## 注意事项

- **只打星不写字。** 有些买家只给星级，这时 `text` 是空字符串。总结文字前先把这些过滤掉，但统计星级分布时要留着。
- **评价没有点赞数。** TikTok Shop 的评价不显示点赞，所以 `likes` 一直是 null，`meta.unavailable` 里写的是 `platform`。
- **顺序。** 评价按商城自己的顺序返回，没有排序参数。读几页只是一个样本；商品的 `rating` 和 `reviews` 才覆盖全部评价。
- **销量。** `sold` 是商品页上显示的数字。每天对比一次可以看出大致的销售趋势，但它不是订单数。
- **日期。** 商城只显示日期的，`published_at` 就是那一天。
- **只有公开数据。** GMV、流量来源、广告花费这些都在卖家后台里，这里一样也拿不到。想估算销售额，只能用每天的 `sold` 差值乘以价格粗算。
- **已下架的商品。** 商品没了会返回 `not_found`，和平台出错一样照常计费。重发请求时带上 `Idempotency-Key` 请求头，同一个请求不会付两次钱：24 小时内同样的请求配同样的 key，会拿回存下的结果，`meta.replayed` 为 `true`，不再扣费。平台出错后的重试算一次新调用，照常计费。

想把评价正文变成产品决策，可以看[怎么挖竞品评价](https://okdata.online/zh/answers/product-review-mining/)。要每天跟踪一个品类的价格和销量，可以看[选品定价](https://okdata.online/zh/solutions/product-research/)。

## 示例花费

在美国站搜一次 posture corrector（驼背矫正带），取评价最多的 3 个商品查详情，每个再读 2 页评价（约 40 条）

| 接口 | 调用次数 | 单价 | 小计 |
|---|---|---|---|
| [TikTok Shop 商品搜索](https://okdata.online/zh/apis/tiktok/shop/products/search/) | 1 | $0.005 | $0.005 |
| [TikTok Shop 商品详情](https://okdata.online/zh/apis/tiktok/shop/products/get/) | 3 | $0.0035 | $0.0105 |
| [TikTok Shop 商品评价](https://okdata.online/zh/apis/tiktok/shop/products/reviews/list/) | 6 | $0.005 | $0.03 |
| 合计 | 10 |  | $0.0455 |

按本页生成时的价格计算。请求到了平台的调用，返回为空或出错也照常计费。

## 在你的 AI 里用（MCP）

先接好 MCP 服务，然后直接说你要什么。智能体会自己找到这些接口、看清价格，再用你的余额调用。

可以这样说：在美国站 TikTok Shop 搜 posture corrector，取评价最多的 3 个商品，给我每个的价格、销量、评分和店铺，再每个读 40 条左右评价，总结买家夸什么、骂什么。

```json
{
  "endpoint": "tiktok.shop.products.search",
  "params": {
    "query": "portable coffee maker"
  },
  "idempotency_key": "<新的 UUID>"
}
```

MCP：`https://api.okdata.online/mcp`

## 本指南用到的接口

- [TikTok Shop 商品搜索](https://okdata.online/zh/apis/tiktok/shop/products/search/) `tiktok.search.shop_products`：$0.005/次 · 每页约 30 个商品
- [TikTok Shop 商品详情](https://okdata.online/zh/apis/tiktok/shop/products/get/) `tiktok.get.shop_product`：$0.0035/次
- [TikTok Shop 商品评价](https://okdata.online/zh/apis/tiktok/shop/products/reviews/list/) `tiktok.list.shop_product_reviews`：$0.005/次 · 每页约 20 条评价

## 更多TikTok内容

- [TikTok API](https://okdata.online/zh/apis/tiktok/)
- [TikTok API Python 教程：导出视频评论做情感分析（2026）](https://okdata.online/zh/guides/tiktok-comments-python/)
- [怎么拉取 TikTok 创意中心热门广告，再到广告库里查某个品牌](https://okdata.online/zh/guides/tiktok-creative-center-top-ads/)
- [没有 TikTok Shop 卖家账号，能用 API 拿商品价格、销量和评价吗？](https://okdata.online/zh/answers/tiktok-shop-product-review-api/)
- [怎么批量分析竞品的买家评价，找出差评痛点来选品？](https://okdata.online/zh/answers/product-review-mining/)
- [采集 1000 条抖音、TikTok 或 YouTube 评论要花多少钱？](https://okdata.online/zh/answers/social-media-comments-cost-per-1000/)
- [通过 API 拿 1000 条 X、TikTok、微博或小红书的帖子要多少钱？](https://okdata.online/zh/answers/social-media-posts-cost-per-1000/)
- [通过 API 拿 1000 条 TikTok 视频或评论要多少钱？](https://okdata.online/zh/answers/tiktok-api-cost-per-1000/)
- [TikTok Research API 谁能申请？每天能调多少次？企业能用吗？](https://okdata.online/zh/answers/tiktok-research-api-access/)
- [TikTok 数据接口怎么选：官方 Research API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/tiktok-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [商品详情接口](https://okdata.online/zh/roles/products-get/)
- [商品评价接口](https://okdata.online/zh/roles/products-reviews-list/)
