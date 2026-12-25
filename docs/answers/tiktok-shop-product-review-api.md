Canonical page: https://okdata.online/answers/tiktok-shop-product-review-api/

# Can I get TikTok Shop product prices, units sold and reviews by API without a seller account?

> TikTok Shop's official API only reads your own shop. How to get competitors' TikTok Shop prices, units sold, ratings and buyer reviews by API, with cost and code.

**Short answer: **Not through TikTok: the TikTok Shop Partner API serves sellers, and apps they authorize, for their own shops only. okdata reads public listings instead: a product search returns 30 products for $0.005, one product's detail costs $0.0035, and reviews come 20 a page for $0.005.

A small brand is about to launch a portable blender on TikTok Shop in the US. Before setting a price it wants to know three things about the 30 listings it will compete with: what they charge, how fast they sell, and what buyers complain about. Checking each listing in the app every morning is not a plan; a daily snapshot in a spreadsheet is.

## Why the official API does not help here

The TikTok Shop Partner API is built for sellers and for developers whose apps a seller authorizes. It reads the authorizing shop's own products, orders and settings. There is no endpoint for another shop's listings, so competitor data has to come from the public product pages buyers see.

## Three endpoints

- [TikTok Shop product search](/apis/tiktok/shop/products/search/) takes a keyword and a `country` (US by default, and the most complete). Each product has its title, current and original price, units sold, rating, number of reviews, image and shop.
- [TikTok Shop product detail](/apis/tiktok/shop/products/get/) fetches one product by ID or link: price and discount, units sold, rating, review count, every image, and the shop with its rating and followers.
- [TikTok Shop product reviews](/apis/tiktok/shop/products/reviews/list/) returns buyers' stars, text, the variant they bought, their photos and whether the purchase is verified.

## A month of tracking 30 competitors

| Job | Calls | Cost |
|---|---|---|
| Map the field: 3 keyword searches | 3 | $0.015 |
| Daily detail for 30 products, 30 days | 900 | $3.15 |
| 100 reviews for each of the 30 products | 150 | $0.75 |
| Total | 1,053 | $3.915 |

## Daily snapshot in Python

```python
import csv, datetime, os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def get(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]

product_ids = ["1732296652516463425"]          # saved from the search
today = datetime.date.today().isoformat()
with open("tiktok_shop_daily.csv", "a", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    for pid in product_ids:
        p = get("/v1/tiktok/get/shop_product", id=pid, country="US")["item"]
        w.writerow([today, pid, p["title"][:60], p["price"], p["currency"],
                    p["sold"], p["rating"], p["reviews"]])
```

Run it once a day. The change in `sold` from one day to the next is your sales estimate per listing.

## What to keep in mind

- **Units sold is what the listing displays.** Large sellers' counts can be rounded, so daily differences estimate sales; they are not order counts.
- **Outside the US, coverage is thinner.** Other `country` values work, but US listings are the most complete.
- **Prices are in local currency.** Read `currency` before you compare markets.
- **Review order is the shop's.** There is no sort parameter, so treat a few pages as a sample.
- **Delisted products** come back as an error that is charged like any call, so drop them from the list once you see one.
- **Public data only.** No GMV, traffic sources or ad spend.

## Other ways

For your own shop, Seller Center and the Partner API are the right tools. Subscription dashboards for TikTok Shop estimate GMV and creator-driven sales across whole categories, which suits a market scan without code. okdata fits when you want raw listings and reviews in your own sheet, database or agent, paid per page. To turn the reviews into product decisions, see [mining competitors' reviews](/answers/product-review-mining/) and [product research](/solutions/product-research/).

## Endpoints used

- [TikTok Shop product search](https://okdata.online/apis/tiktok/shop/products/search/) `tiktok.shop.products.search`: $0.005 per call · about 30 products per page
- [TikTok Shop product detail](https://okdata.online/apis/tiktok/shop/products/get/) `tiktok.shop.products.get`: $0.0035 per call
- [TikTok Shop product reviews](https://okdata.online/apis/tiktok/shop/products/reviews/list/) `tiktok.shop.products.reviews.list`: $0.005 per call · about 20 reviews per page

## More about TikTok

- [TikTok API](https://okdata.online/apis/tiktok/)
- [TikTok comments in Python for sentiment analysis (2026)](https://okdata.online/guides/tiktok-comments-python/)
- [How to get TikTok Creative Center top ads by API](https://okdata.online/guides/tiktok-creative-center-top-ads/)
- [How to collect TikTok Shop product reviews by keyword](https://okdata.online/guides/tiktok-shop-product-reviews/)
- [How do I mine competitors' product reviews to find what buyers complain about?](https://okdata.online/answers/product-review-mining/)
- [How much does it cost to collect 1,000 comments from TikTok, YouTube or Douyin?](https://okdata.online/answers/social-media-comments-cost-per-1000/)
- [What does it cost to pull 1,000 posts from X, TikTok, Weibo or Xiaohongshu through an API?](https://okdata.online/answers/social-media-posts-cost-per-1000/)
- [How much does it cost to get 1,000 TikTok videos or comments through an API?](https://okdata.online/answers/tiktok-api-cost-per-1000/)
- [Who can get TikTok Research API access, and what are its daily limits?](https://okdata.online/answers/tiktok-research-api-access/)
- [TikTok data APIs: the Research API, scraping or a pay-per-call API (2026)](https://okdata.online/compare/tiktok-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Product detail API](https://okdata.online/roles/products-get/)
- [Product reviews API](https://okdata.online/roles/products-reviews-list/)

## Sources

- [okdata API reference: TikTok Shop product reviews](https://okdata.online/apis/tiktok/shop/products/reviews/list/) (read 2026-11-12)
- [okdata docs: Billing](https://okdata.online/docs/billing/) (read 2026-11-12)

Updated 2026-11-12
