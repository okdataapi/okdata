网页版：https://okdata.online/zh/answers/find-tiktok-creators-by-niche/

# 怎么用 API 找到某个细分领域的 TikTok 达人？

> 为一个细分领域整理 TikTok 达人名单：先搜领域关键词，按作者归类视频，再查粉丝和获赞。步骤、费用和 Python 脚本。

**简短回答：**先用 okdata 的 TikTok 视频搜索搜这个领域的关键词（每页约 30 条视频，$0.0025），按作者把视频归类，再用 TikTok 账号信息查有潜力的博主的粉丝、获赞和作品数（每个 $0.0025）。10 个关键词各翻 3 页、再查 150 个账号，整份名单共 $0.45。

一个做家用意式咖啡机的品牌，想在 TikTok 上找 20 个腰部达人：粉丝 1 万到 10 万，平时就拍咖啡内容，而且视频有人点赞。没人整理过这样一份名录。不过这些人会出现在搜索结果里，挂在那些你的目标客户会去搜的视频上。

## 做法

1. **把领域翻译成搜索词。** 列十个买家会搜的短语，比如 home espresso、latte art at home、espresso machine review。用目标市场的语言写，因为搜索没有国家筛选，语言就是最好的地域过滤。
2. **逐个搜索。** 用 [TikTok 视频搜索](/zh/apis/tiktok/videos/search/)，`sort=most_liked`，每个词翻三页。每页约 30 条视频，带作者用户名。
3. **按作者归类。** 统计每个博主有几条视频上榜，再把点赞加总。同一个人在四个不同的词下都出现，基本可以判断是这个领域的常驻博主；偶然爆了一条的，只会出现一次。
4. **查账号信息。** 对排名前 150 的用户名调用 [TikTok 账号信息](/zh/apis/tiktok/users/get/)，拿到粉丝、累计获赞、作品数和简介。
5. **筛选。** 留下粉丝区间合适的，去掉作品太少的，再从简介里找联系邮箱。

## 费用

| 步骤 | 调用次数 | 费用 |
|---|---|---|
| 10 个词 × 3 页 | 30 | $0.075 |
| 150 个账号 | 150 | $0.375 |
| 整份名单 | 180 | $0.45 |

## 脚本

```python
import os, requests
from collections import defaultdict

API = "https://api.okdata.online/v1"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def get(path, **params):
    body = requests.get(f"{API}/{path}", headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body

phrases = ["home espresso", "latte art at home", "espresso machine review"]
hits = defaultdict(lambda: {"videos": 0, "likes": 0})
for q in phrases:
    cursor = None
    for _ in range(3):
        body = get("tiktok/videos/search", query=q, sort="most_liked", **({"cursor": cursor} if cursor else {}))
        for v in body["data"]["items"]:
            if not v["author"]["username"]:
                continue
            h = hits[v["author"]["username"]]
            h["videos"] += 1
            h["likes"] += v["metrics"]["likes"] or 0
        if not body["page"]["has_more"]:
            break
        cursor = body["page"]["next_cursor"]

top = sorted(hits, key=lambda u: (hits[u]["videos"], hits[u]["likes"]), reverse=True)[:150]
for handle in top:
    p = get("tiktok/users/get", username=handle)["data"]["item"]
    if 10_000 <= (p["followers"] or 0) <= 100_000:
        print(handle, p["followers"], p["likes"], p["posts"], (p["bio"] or "")[:60])
```

## 这套方法看不到的东西

- 粉丝的年龄、性别、国家分布不公开，这里也没有。
- 搜索结果里作者的粉丝数是空的，所以才需要第 4 步单独查。
- 没有账号搜索，也没有某个账号的作品列表。从来不在你这些词下出现的博主就找不到，与其往深处翻页，不如把搜索词列得更宽一些。

## 其他选择

TikTok 自己的达人营销平台能看到粉丝画像，还能直接发合作邀约。已经有 TikTok 广告账户、开始投付费合作时，用它更合适。网红数据库按月收费，替你省掉搜索这一步。如果只是先凑二十个名字，拿着本子刷 App 也行。同样的方法用在多个平台上，可以看[达人发现方案](/zh/solutions/creator-discovery/)。

## 用到的接口

- [TikTok 视频搜索](https://okdata.online/zh/apis/tiktok/videos/search/) `tiktok.videos.search`：$0.0025/次 · 每页约 30 条视频
- [TikTok 账号信息](https://okdata.online/zh/apis/tiktok/users/get/) `tiktok.users.get`：$0.0025/次

## 更多TikTok内容

- [TikTok API](https://okdata.online/zh/apis/tiktok/)
- [TikTok API Python 教程：导出视频评论做情感分析（2026）](https://okdata.online/zh/guides/tiktok-comments-python/)
- [怎么拉取 TikTok 创意中心热门广告，再到广告库里查某个品牌](https://okdata.online/zh/guides/tiktok-creative-center-top-ads/)
- [怎么按关键词批量采集 TikTok Shop 商品评价](https://okdata.online/zh/guides/tiktok-shop-product-reviews/)
- [TikTok Research API 谁能申请？每天能调多少次？企业能用吗？](https://okdata.online/zh/answers/tiktok-research-api-access/)
- [TikTok Research API 只给高校研究者，企业要拿 TikTok 公开数据用什么？](https://okdata.online/zh/answers/tiktok-research-api-alternative/)
- [TikTokApi 一直报 EmptyResponseException，有没有更稳的 TikTok 数据获取方式？](https://okdata.online/zh/answers/tiktokapi-emptyresponseexception/)
- [有没有按次付费、能拿 TikTok 和 X（推特）公开数据的 API？](https://okdata.online/zh/answers/tiktok-x-pay-per-call-api/)
- [通过 API 拿 1000 条 X、TikTok、微博或小红书的帖子要多少钱？](https://okdata.online/zh/answers/social-media-posts-cost-per-1000/)
- [TikTok 数据接口怎么选：官方 Research API、自己爬、第三方按次付费接口（2026）](https://okdata.online/zh/compare/tiktok-data-apis/)
- [平台官方 API 和第三方数据接口怎么选（2026）](https://okdata.online/zh/compare/official-apis-vs-data-apis/)
- [怎么选社交媒体数据 API（2026）](https://okdata.online/zh/compare/social-media-data-apis/)
- [账号信息接口](https://okdata.online/zh/roles/accounts-get/)
- [内容搜索接口](https://okdata.online/zh/roles/posts-search/)

## 资料来源

这个问题出现过的地方（读取于 2026-11-12）：

- https://github.com/davidteather/TikTok-Api/issues/1088
- https://stackoverflow.com/questions/77464264

更新于 2026-11-12
