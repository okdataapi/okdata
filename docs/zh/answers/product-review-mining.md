网页版：https://okdata.online/zh/answers/product-review-mining/

# 怎么批量分析竞品的买家评价，找出差评痛点来选品？

> 从 TikTok Shop 和小红书商城收集竞品的买家评价，再让大模型把差评和好评归类，变成产品改进点和详情页文案。费用和代码。

**简短回答：**挑 10 到 20 个竞品，用 okdata 拉几百条买家评价，把低星和五星分开，再让大模型按主题给差评归类、计数。TikTok Shop 上 15 个商品共约 2400 条评价，花费 $0.605；再加 20 个小红书商城商品，多花 $0.88。

一位创业者想做一款更好用的宠物饮水机。卖得好的几款平均评分都在四星以上，光看评分看不出什么。真正有用的问题是：一到三星的差评有什么共同点？漏水、水泵太吵，还是滤芯难清洗？这些抱怨就是下一版的需求清单；五星好评里买家反复用的说法，可以直接拿来写详情页。几千条评价交给大模型分拣，一个晚上就有答案。

## 先把评价拿下来

1. **挑商品。** [TikTok Shop 商品搜索](/zh/apis/tiktok/shop/products/search/)每次返回 30 个商品，带评价数。留下评价最多的 15 个。
2. **拉评价。** [TikTok Shop 商品评价](/zh/apis/tiktok/shop/products/reviews/list/)每页 20 条，带星级、内容、购买的款式、晒图，以及是否为已验证购买。每个商品翻 8 页，大约 160 条。
3. **要看国内就加上小红书。** [小红书商城商品评价](/zh/apis/xiaohongshu/shop/products/reviews/list/)只给第一页，约 12 条。按相关度和按最新各取一次，靠多覆盖几个商品来弥补深度。

| 任务 | 调用次数 | 费用 |
|---|---|---|
| 找 15 个 TikTok Shop 商品 | 1 | $0.005 |
| 每个商品 8 页评价，约 2400 条 | 120 | $0.60 |
| 20 个小红书商城商品，两种排序 | 40 | $0.88 |
| 任意 1000 条 TikTok Shop 评价 | 50 | $0.25 |

大模型的费用由你的模型服务商另算。用 `fields` 只要 `rating,text,variant`，提示词能短一半。

## 代码

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def call(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body

found = call("/v1/tiktok/search/shop_products", query="pet water fountain")["data"]["items"]
top = sorted(found, key=lambda p: p["reviews"] or 0, reverse=True)[:15]

low, high = [], []
for p in top:
    cursor = None
    for _ in range(8):
        params = {"id": p["id"], "fields": "rating,text,variant"}
        if cursor:
            params["cursor"] = cursor
        body = call("/v1/tiktok/list/shop_product_reviews", **params)
        for r in body["data"]["items"]:
            (low if (r["rating"] or 5) <= 3 else high).append(f"[{p['id']}] {r['variant']}: {r['text']}")
        cursor = body["page"]["next_cursor"]
        if not cursor:
            break
# 提示词：把这些低星评价按主题归类。每个主题给出名称、条数、涉及的商品和款式、两句简短原话。
# 再列出 high 里买家反复使用的说法。
```

## 容易做偏的地方

- **五星会把差评淹没。** 低星单独成一组分析，每个主题按商品分别计数，免得一个烂链接左右整个结论。
- **款式字段告诉你问题出在哪。** 只有大号漏水的话，多半先要找供应商，设计本身未必有问题。
- **评价的分量不一样。** 已验证购买的权重高一些；送测、赠品换来的评价通常偏好。
- **顺序由商城决定。** TikTok 评价没有排序参数，小红书只给一页，拿到的只是一个样本。
- **市场分开看。** 美国买家的英文评价和小红书买家的中文评价，抱怨的点常常不同。先各自归类，再做对比。
- **只有公开评价，** 昵称已被商城打码。引用时用主题和短句，不要整条照搬。

## 其他做法

实物商品如果在亚马逊上卖，亚马逊评价通常是最厚的一池，现在这套接口也能读：[把亚马逊商品评价接进 AI 智能体](/zh/answers/amazon-product-reviews-api-ai-agent/)里有一次带价格的完整演示。只研究一个商品，自己读 50 条评价，就能找到大部分问题。抱怨也不只在商城里，视频和笔记下面同样有：可以看 [TikTok 视频评论](/zh/apis/tiktok/videos/comments/list/)，以及[用大模型分析抖音和小红书评论里的痛点](/zh/answers/llm-comment-pain-points-douyin-xiaohongshu/)。完整流程见[选品定价](/zh/solutions/product-research/)和[口碑研究](/zh/solutions/word-of-mouth/)。

## 直接用开源脚本

我们开源了 [review-pain-points](https://github.com/okdataapi/review-pain-points)：贴淘宝、天猫、抖店、1688 或亚马逊的商品链接，拉评价并统计星级分布、差评高频词、好评里的吐槽和买家的期望，出一份 Markdown 报告和 CSV；配上自己的大模型接口还能出 AI 总结。

## 用到的接口

- [TikTok Shop 商品搜索](https://okdata.online/zh/apis/tiktok/shop/products/search/) `tiktok.shop.products.search`：$0.005/次 · 每页约 30 个商品
- [TikTok Shop 商品评价](https://okdata.online/zh/apis/tiktok/shop/products/reviews/list/) `tiktok.shop.products.reviews.list`：$0.005/次 · 每页约 20 条评价
- [小红书商城商品评价](https://okdata.online/zh/apis/xiaohongshu/shop/products/reviews/list/) `xiaohongshu.shop.products.reviews.list`：$0.022/次 · 每页约 12 条评价

## 更多TikTok内容

- [TikTok API](https://okdata.online/zh/apis/tiktok/)
- [TikTok API Python 教程：导出视频评论做情感分析（2026）](https://okdata.online/zh/guides/tiktok-comments-python/)
- [怎么拉取 TikTok 创意中心热门广告，再到广告库里查某个品牌](https://okdata.online/zh/guides/tiktok-creative-center-top-ads/)
- [怎么按关键词批量采集 TikTok Shop 商品评价](https://okdata.online/zh/guides/tiktok-shop-product-reviews/)
- [没有 TikTok Shop 卖家账号，能用 API 拿商品价格、销量和评价吗？](https://okdata.online/zh/answers/tiktok-shop-product-review-api/)
- [怎么采集小红书商城的商品价格和买家评价？](https://okdata.online/zh/answers/xiaohongshu-shop-products-reviews/)
- [采集 1000 条抖音、TikTok 或 YouTube 评论要花多少钱？](https://okdata.online/zh/answers/social-media-comments-cost-per-1000/)
- [通过 API 拿 1000 条 X、TikTok、微博或小红书的帖子要多少钱？](https://okdata.online/zh/answers/social-media-posts-cost-per-1000/)
- [通过 API 拿 1000 条 TikTok 视频或评论要多少钱？](https://okdata.online/zh/answers/tiktok-api-cost-per-1000/)
- [TikTok 数据接口怎么选：官方 Research API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/tiktok-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [商品评价接口](https://okdata.online/zh/roles/products-reviews-list/)
- [商品搜索接口](https://okdata.online/zh/roles/products-search/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/hopehamster/3rd-eye-medusa/issues/101
- https://github.com/harsh-2711/wideaisle/issues/24

更新于 2026-11-29
