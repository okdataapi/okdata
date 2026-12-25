Canonical page: https://okdata.online/answers/product-review-mining/

# How do I mine competitors' product reviews to find what buyers complain about?

> Collect competitors' buyer reviews from TikTok Shop and the Xiaohongshu shop, then let an LLM sort complaints and praise into product fixes and copy. Cost and code.

**Short answer: **Pick 10 to 20 competing products, pull a few hundred of their buyer reviews with okdata, separate the low stars from the five stars and let an LLM group the complaints by theme and count them. On TikTok Shop, 2,400 reviews across 15 products cost $0.605; adding 20 Xiaohongshu shop products costs $0.88 more.

A founder is designing a better pet water fountain. The bestsellers average well over four stars, so the ratings say little. The useful question is what the one- to three-star reviews have in common: leaks, pump noise, a filter that is hard to clean? Those complaints become the spec for the next version, and the words buyers use in five-star reviews become the listing copy. A few thousand reviews, sorted by an LLM, answer it in an evening.

## Collect the reviews

1. **Pick the products.** [TikTok Shop product search](/apis/tiktok/shop/products/search/) returns 30 products per call with their review counts. Keep the 15 with the most reviews.
2. **Pull reviews.** [TikTok Shop product reviews](/apis/tiktok/shop/products/reviews/list/) gives 20 reviews a page: stars, text, the variant bought, photos and whether the purchase is verified. Eight pages give about 160 per product.
3. **Add China if it matters.** [Xiaohongshu shop product reviews](/apis/xiaohongshu/shop/products/reviews/list/) serves only the first page, about 12 reviews. Ask once by relevance and once by latest, and cover more products instead of going deeper.

| Job | Calls | Cost |
|---|---|---|
| Find 15 TikTok Shop products | 1 | $0.005 |
| 8 review pages for each, about 2,400 reviews | 120 | $0.60 |
| 20 Xiaohongshu shop products, two sort orders | 40 | $0.88 |
| Any 1,000 TikTok Shop reviews | 50 | $0.25 |

The LLM is billed separately by your model provider. Ask only for `rating,text,variant` with `fields` and the prompt shrinks by half.

## Code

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
# Prompt: "Group these low-star reviews into themes. For each: a name, how many reviews,
# which products and variants, two short quotes. Then list phrases buyers repeat in `high`."
```

## Where review mining goes wrong

- **Five stars drown everything.** Analyse low stars as their own set, and count each theme per product so one bad listing does not set the agenda.
- **Variants tell you where it breaks.** A leak that only shows up in the large size points at the supplier before the design.
- **Not every review is equal.** Weight verified purchases; free-product reviews tend to be kinder.
- **You see the shop's order.** TikTok reviews have no sort parameter and Xiaohongshu gives one page, so treat the set as a sample.
- **Keep markets apart.** US buyers in English and Xiaohongshu buyers in Chinese often complain about different things. Group them separately, then compare.
- **Public reviews only,** with names masked by the shop. Quote themes and short phrases; keep whole reviews out of anything you publish.

## Other ways

For physical products sold on Amazon, Amazon reviews are usually the deepest pool, and the catalog now reads them too: [Amazon product reviews into an AI agent](/answers/amazon-product-reviews-api-ai-agent/) walks through a priced run. For a single product, reading 50 reviews yourself finds most of the themes. Complaints also live under videos and notes: [TikTok video comments](/apis/tiktok/videos/comments/list/) and [using an LLM on Douyin and Xiaohongshu comments](/answers/llm-comment-pain-points-douyin-xiaohongshu/) cover that side. The complete workflow is in [product research](/solutions/product-research/) and [word of mouth](/solutions/word-of-mouth/).

## Use the open-source script

Our open-source [review-pain-points](https://github.com/okdataapi/review-pain-points) takes Taobao, Tmall, Douyin Shop, 1688 or Amazon product links, pulls the reviews and reports star spread, frequent complaint phrases, complaints hidden in good reviews and buyer wishes as Markdown and CSV, with an optional AI summary through any OpenAI-compatible endpoint.

## Endpoints used

- [TikTok Shop product search](https://okdata.online/apis/tiktok/shop/products/search/) `tiktok.shop.products.search`: $0.005 per call · about 30 products per page
- [TikTok Shop product reviews](https://okdata.online/apis/tiktok/shop/products/reviews/list/) `tiktok.shop.products.reviews.list`: $0.005 per call · about 20 reviews per page
- [Xiaohongshu shop product reviews](https://okdata.online/apis/xiaohongshu/shop/products/reviews/list/) `xiaohongshu.shop.products.reviews.list`: $0.022 per call · about 12 reviews per page

## More about TikTok

- [TikTok API](https://okdata.online/apis/tiktok/)
- [TikTok comments in Python for sentiment analysis (2026)](https://okdata.online/guides/tiktok-comments-python/)
- [How to get TikTok Creative Center top ads by API](https://okdata.online/guides/tiktok-creative-center-top-ads/)
- [How to collect TikTok Shop product reviews by keyword](https://okdata.online/guides/tiktok-shop-product-reviews/)
- [Can I get TikTok Shop product prices, units sold and reviews by API without a seller account?](https://okdata.online/answers/tiktok-shop-product-review-api/)
- [How do I collect Xiaohongshu shop product prices and buyer reviews?](https://okdata.online/answers/xiaohongshu-shop-products-reviews/)
- [How much does it cost to collect 1,000 comments from TikTok, YouTube or Douyin?](https://okdata.online/answers/social-media-comments-cost-per-1000/)
- [What does it cost to pull 1,000 posts from X, TikTok, Weibo or Xiaohongshu through an API?](https://okdata.online/answers/social-media-posts-cost-per-1000/)
- [How much does it cost to get 1,000 TikTok videos or comments through an API?](https://okdata.online/answers/tiktok-api-cost-per-1000/)
- [TikTok data APIs: the Research API, scraping or a pay-per-call API (2026)](https://okdata.online/compare/tiktok-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Product reviews API](https://okdata.online/roles/products-reviews-list/)
- [Product search API](https://okdata.online/roles/products-search/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/hopehamster/3rd-eye-medusa/issues/101
- https://github.com/harsh-2711/wideaisle/issues/24

Updated 2026-11-29
