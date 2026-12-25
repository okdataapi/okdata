Canonical page: https://okdata.online/guides/tiktok-shop-product-reviews/

# How to collect TikTok Shop product reviews by keyword

> Search TikTok Shop for a product type, read each listing's price, units sold and rating, then page through buyer reviews into a table: the country parameter, Python and cost.

Three endpoints, in this order: TikTok Shop product search, product detail, then product reviews page by page. The worked example below is 10 calls and costs $0.0455; a call that reaches the platform is charged even when it comes back empty, not found or failed.

Updated 2026-11-12

The job: you are about to sell, source or compare a product on TikTok Shop and want to know what buyers say about the listings already there. Star averages hide the useful part. The review text tells you which size runs small, which strap breaks in a week and what people were pleasantly surprised by. Here you search the shop by keyword, read the details of the listings that have the most reviews, and page through their reviews. You end with two CSVs: the products (price, units sold, rating, shop) and the reviews (stars, text, variant bought, photos, verified purchase).

TikTok's own Shop API is for sellers reading their own shop, so it does not help with other listings; [TikTok Shop product data without a seller account](https://okdata.online/answers/tiktok-shop-product-review-api/) explains the difference. These endpoints read the public listings buyers see, with an API key and no TikTok account.

## Step by step

All three endpoints take a `country` parameter: the shop's market as an ISO country code. It defaults to `US`, which is also the market with the most complete data. Other markets work with their own code, with thinner coverage, so try one call first. Use the same `country` for all three calls, and read `currency` before comparing prices across markets.

### Step 1: search products

[TikTok Shop product search](https://okdata.online/apis/tiktok/shop/products/search/) takes `query` and `country`. One call returns about 30 products for $0.005. Each has `id`, `url`, `title`, `price`, `original_price`, `currency`, `sold`, `rating`, `reviews` (how many reviews it has), one image and `shop` (ID and name). `reviews` is how you pick listings worth reading.

```bash
curl -G "https://api.okdata.online/v1/tiktok/search/shop_products" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'query=posture corrector' \
  --data-urlencode 'country=US'
```

### Step 2: read each listing

[TikTok Shop product detail](https://okdata.online/apis/tiktok/shop/products/get/) takes the product `id`, or the product page link as `url` (for example `https://www.tiktok.com/shop/pdp/1731859027465331722`), plus `country`. For $0.0035 it returns the current price and discount, units sold, rating, review count and every image. With `view=full`, `ext` adds `shop_rating`, `shop_followers` and the listing's `specifications`, where details such as material and size are listed.

```bash
curl -G "https://api.okdata.online/v1/tiktok/get/shop_product" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=1731859027465331722' \
  --data-urlencode 'country=US' \
  --data-urlencode 'view=full'
```

### Step 3: page through the reviews

[TikTok Shop product reviews](https://okdata.online/apis/tiktok/shop/products/reviews/list/) takes the product `id` (required) and `country`. One call returns about 20 reviews for $0.005. Each has `rating` (1 to 5 stars), `text`, `variant` (the size or colour bought), `images` (buyer photos), `verified_purchase`, `published_at` and `author_name`, which the shop usually shows masked. For the next page, send `page.next_cursor` back as `cursor`; stop when `page.has_more` is `false`.

```bash
curl -G "https://api.okdata.online/v1/tiktok/list/shop_product_reviews" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=1731859027465331722' \
  --data-urlencode 'country=US'
```

### Step 4: put it together in Python

The script runs the three steps for one keyword and writes `shop_products.csv` and `shop_reviews.csv`. `REVIEW_PAGES` caps the review pages per product, and with it the bill.

```python
import csv
import os
import requests

API = "https://api.okdata.online"
HEADERS = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}
QUERY, COUNTRY = "posture corrector", "US"
PRODUCTS = 3       # listings to read
REVIEW_PAGES = 2   # review pages per listing; each page is one call


def get(path, **params):
    body = requests.get(API + path, headers=HEADERS, params={**params, "country": COUNTRY}, timeout=60).json()
    if body["code"] == "not_found":
        return None  # delisted: still charged, skip it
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

With the defaults that is the worked example: 10 calls and about 120 reviews. Ten listings at 5 review pages each would be $0.29 in total.

## Good to know

- **Stars without words.** Some buyers leave only a rating; then `text` is an empty string. Filter those out before you summarise text, but keep them for the star distribution.
- **No review likes.** TikTok Shop shows no likes on reviews, so `likes` is always null and `meta.unavailable` says `platform`.
- **Order.** Reviews come in the shop's own order and there is no sort parameter. A few pages are a sample, not the whole picture; the product's `rating` and `reviews` count cover all of them.
- **Units sold.** `sold` is the number the listing displays. Compare it day to day for a rough sales trend; it is not an order count.
- **Dates.** Where the shop shows only a date, `published_at` is that day.
- **Public data only.** GMV, traffic sources and ad spend live in the seller's back office; none of it is here.
- **Delisted products.** A product that is gone answers `not_found`, which is charged like any call that reached the platform, and so are platform errors. Send an `Idempotency-Key` header so a repeated request is not paid twice: the same request with the same key within 24 hours returns the stored result with `meta.replayed: true` and no new charge. A retry after the platform failed is a new call and is charged again.

To turn the review text into product decisions, see [mining competitors' reviews](https://okdata.online/answers/product-review-mining/). For tracking prices and units sold across a category every day, see [product research](https://okdata.online/solutions/product-research/).

## What the example costs

One search for posture corrector in the US shop, the detail of the 3 listings with the most reviews, then 2 pages of reviews (about 40) for each

| Endpoint | Calls | Price | Subtotal |
|---|---|---|---|
| [TikTok Shop product search](https://okdata.online/apis/tiktok/shop/products/search/) | 1 | $0.005 | $0.005 |
| [TikTok Shop product detail](https://okdata.online/apis/tiktok/shop/products/get/) | 3 | $0.0035 | $0.0105 |
| [TikTok Shop product reviews](https://okdata.online/apis/tiktok/shop/products/reviews/list/) | 6 | $0.005 | $0.03 |
| Total | 10 |  | $0.0455 |

Prices in force when this page was built. A call that reached the platform is charged even when it comes back empty or fails.

## In your AI (MCP)

Connect the MCP server once, then say what you want. The agent finds these endpoints, reads their prices and calls them on your balance.

Say: Search the US TikTok Shop for posture corrector. Take the 3 listings with the most reviews, show me price, units sold, rating and shop for each, then read about 40 reviews per listing and sum up what buyers praise and complain about.

```json
{
  "endpoint": "tiktok.shop.products.search",
  "params": {
    "query": "portable coffee maker"
  },
  "idempotency_key": "<a new UUID>"
}
```

MCP: `https://api.okdata.online/mcp`

## Endpoints in this guide

- [TikTok Shop product search](https://okdata.online/apis/tiktok/shop/products/search/) `tiktok.search.shop_products`: $0.005 per call · about 30 products per page
- [TikTok Shop product detail](https://okdata.online/apis/tiktok/shop/products/get/) `tiktok.get.shop_product`: $0.0035 per call
- [TikTok Shop product reviews](https://okdata.online/apis/tiktok/shop/products/reviews/list/) `tiktok.list.shop_product_reviews`: $0.005 per call · about 20 reviews per page

## More about TikTok

- [TikTok API](https://okdata.online/apis/tiktok/)
- [TikTok comments in Python for sentiment analysis (2026)](https://okdata.online/guides/tiktok-comments-python/)
- [How to get TikTok Creative Center top ads by API](https://okdata.online/guides/tiktok-creative-center-top-ads/)
- [Can I get TikTok Shop product prices, units sold and reviews by API without a seller account?](https://okdata.online/answers/tiktok-shop-product-review-api/)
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
