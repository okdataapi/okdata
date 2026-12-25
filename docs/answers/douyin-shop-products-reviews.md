Canonical page: https://okdata.online/answers/douyin-shop-products-reviews/

# How do I get Douyin Shop product and review data?

> Without a seller account, get Douyin Shop (抖店) prices, monthly sales, commission rates and shop scores by keyword, then total sales, good-review rate and buyer reviews. A real run and cost.

**Short answer: **okdata's Douyin Shop product search covers the creator affiliate marketplace, about 30 products a page for $0.095, with price, monthly sales, shop and commission rate. Product details add total sales, the good-review rate and service promises for $0.06, and reviews come about 20 a page for $0.06. One search, five product details and five review pages each cost $1.895.

Douyin Shop (抖音电商, run by sellers through the 抖店 back office) is the store inside Douyin, China's TikTok, where most sales happen in live streams and creator videos. The seller back office only shows your own shop. To see what others in a category charge, how much they sell, what commission a creator earns per sale and what buyers write, you need the public product pages. Three endpoints cover the three layers: search for a batch of products with monthly sales, details for total sales and the good-review rate, and reviews for the buyers' own words. None of it needs a shop or a login.

## The calls

1. **Search.** [Douyin Shop product search](/apis/douyin_shop/products/search/) takes Chinese keywords in `query` and searches the creator affiliate marketplace (精选联盟), the catalogue creators pick products from. About 30 products a page, each with an `id`, title, `price` (the final price in yuan), `sold` and the shop. With `view=full`, `ext` adds the commission rate, commission per sale, how many creators are selling it, the shop score, category and tags.
2. **Details.** [Douyin Shop product details](/apis/douyin_shop/products/get/) returns total units sold, `ext.good_review_rate`, the main and detail images, and service promises such as freight insurance and seven-day returns. It has no price; take that from search.
3. **Reviews.** [Douyin Shop product reviews](/apis/douyin_shop/products/reviews/list/) pages through buyer reviews with `rating`, `text` and date; pass `page.next_cursor` for the next page. The product ID is also the number after `id=` in a `haohuo.jinritemai.com` link.

## A real run

On November 20, 2026 we searched for 挂耳咖啡 (drip-bag coffee). One page returned 30 products, including instant coffee, coffee concentrate, beans and even prepaid voucher cards. All 30 had `ext.sold_label: "month"`, so `sold` is monthly sales. One selling about 35,000 a month:

```json
{
  "id": "3754835153223024662",
  "title": "夫卡顿蓝山咖啡卡布奇诺二合一速溶咖啡300g/袋-YY",
  "price": 10.9,
  "sold": 35226,
  "shop": { "name": "鼎瑞饮品专营店" },
  "ext": { "sold_label": "month", "commission_rate": 0.2, "commission_per_sale": 2.18, "creators_selling": 652, "shop_score": 86 }
}
```

A 2-in-1 instant cappuccino at 10.9 yuan, paying creators 20% (2.18 yuan) a sale, with 652 creators selling it. Its details showed `sold: 885289` in total, `good_review_rate: 0.894` and five service promises. The first page of reviews held 20: twelve five-star, three four-star, two three-star, one one-star and two with no rating. Eighteen of the 20 had stars only and no text; the two with words said the taste was weak and "not very good".

## What it costs

| Approach | Calls | Cost |
|---|---|---|
| One search page (about 30 products) | 1 | $0.095 |
| One product: details and five review pages | 6 | $0.36 |
| One search, five products in depth, five review pages each | 31 | $1.895 |

For the price range and sales spread of a category, a few search pages are enough without any details.

## Gotchas

- **Affiliate marketplace only.** Products not open to creators do not appear in search. With a product link you can still look up details and reviews by ID.
- **Two kinds of sales.** `sold` is monthly in search and total in details; keep them in separate columns.
- **Price is in search only.** Details do not return it, and option-specific prices are on the product page.
- **Most reviews have no text.** Here 18 of 20 were stars only, so the text sample is far smaller than the review count.
- **Keywords pull in neighbours.** Filter by `ext.category` after searching.
- **No shop operating data.** Traffic, conversion and refunds stay in the seller's own back office.

## Related

- The same job on Taobao and Tmall: [How do I export Taobao and Tmall product reviews for analysis?](/answers/taobao-tmall-reviews-export/)
- What to do with reviews: [How do I mine competitors' product reviews to find what buyers complain about?](/answers/product-review-mining/)
- Live rooms and live sellers: [How do I get Douyin live room data: viewers, products and top streamers?](/answers/douyin-live-room-data/)
- Product and competitor research: [product research](/solutions/product-research/)

## Endpoints used

- [Douyin Shop product search](https://okdata.online/apis/douyin_shop/products/search/) `douyin_shop.products.search`: $0.095 per call · about 30 products per page
- [Douyin Shop product details](https://okdata.online/apis/douyin_shop/products/get/) `douyin_shop.products.get`: $0.06 per call
- [Douyin Shop product reviews](https://okdata.online/apis/douyin_shop/products/reviews/list/) `douyin_shop.products.reviews.list`: $0.06 per call · about 20 reviews per page

## More about Douyin Shop

- [Douyin Shop API](https://okdata.online/apis/douyin_shop/)
- [How do creators find Douyin affiliate products that pay well and actually sell?](https://okdata.online/answers/douyin-affiliate-high-commission-products/)
- [How can a brand outside China see what its products sell for on Taobao, 1688, Douyin Shop and Xianyu?](https://okdata.online/answers/brand-price-check-china-marketplaces/)
- [Product detail API](https://okdata.online/roles/products-get/)
- [Product reviews API](https://okdata.online/roles/products-reviews-list/)
- [Product search API](https://okdata.online/roles/products-search/)

## Sources

Where people asked this (read 2026-11-20): 

- https://www.v2ex.com/t/1199356
- https://www.52pojie.cn/thread-2130470-1-1.html

Updated 2026-11-20
