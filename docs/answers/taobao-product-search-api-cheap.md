Canonical page: https://okdata.online/answers/taobao-product-search-api-cheap/

# Is there a cheap, pay-per-call Taobao product search API?

> Search Taobao and Tmall by keyword for title, price, list price, recent buyers and shop, sorted by sales or price, with a price range and a Tmall-only switch. Cost per call and a real run.

**Short answer: **Yes. okdata's Taobao product search returns Taobao and Tmall products for a keyword, about 10 a page for $0.075 a call, pay per call, no subscription, no Taobao account and no open-platform approval. Sort by sales or price, set a price range, or keep only Tmall stores. Each product has title, price, list price, buyers and shop, and its ID leads on to details and reviews.

Taobao (淘宝) and Tmall (天猫) are Alibaba's two big Chinese marketplaces and share one search. For product research, price checks or competitor tracking, the first step is the same: search a word and see what sells best. Taobao's open platform needs a registered company and app review and mostly covers your own store; a home-made scraper soon hits sliders and login walls. A pay-per-call search API fits small volumes you want running today.

## What you get

| Data | Endpoint | Price |
|---|---|---|
| Keyword search: title, price, list price, buyers, shop | [Taobao product search](/apis/taobao/products/search/) | $0.075 |
| One product: variants, price, shop | [Taobao product details](/apis/taobao/products/get/) | $0.06 |
| Product reviews: stars, text, date | [Taobao product reviews](/apis/taobao/products/reviews/list/) | $0.075 |

Search options: `sort` (sales by default, default, price_asc, price_desc), `price_min` / `price_max` in yuan, and `tmall_only`. Each further page is a separate call with the returned cursor.

The search price is the one the result list shows, often after a coupon or for the default variant, so it can differ from the product page. Call details on the products you care about for the exact price.

## A real run

On 29 November 2026 we searched 猫砂 (cat litter) by sales: one call, 10 products, $0.043. Eight of the top ten were bentonite or mixed litters at ¥7.9 to ¥21.8, each showing 10,000+ buyers; the dearest was a ¥75.3 tofu blend, with a ¥39.9 cassava blend among them. One page is enough to see that the volume sits at ¥8 to ¥15.

## In a script or an AI

The answer is JSON: one POST from Python, saved to CSV daily, gives a price and sales history. Through MCP it also works in Claude, Cursor or Dify: ask "what price range do the top 10 cat litters on Taobao sell at?". New accounts get free credit to try it first.

## Endpoints used

- [Taobao product search](https://okdata.online/apis/taobao/products/search/) `taobao.products.search`: $0.075 per call · about 10 products per page
- [Taobao product details](https://okdata.online/apis/taobao/products/get/) `taobao.products.get`: $0.06 per call
- [Taobao product reviews](https://okdata.online/apis/taobao/products/reviews/list/) `taobao.products.reviews.list`: $0.075 per call · about 20 reviews per page

## More about Taobao & Tmall

- [Taobao & Tmall API](https://okdata.online/apis/taobao/)
- [Can I trust Taobao star ratings when I source a product from China?](https://okdata.online/answers/taobao-star-ratings-default-reviews/)
- [How can a brand outside China see what its products sell for on Taobao, 1688, Douyin Shop and Xianyu?](https://okdata.online/answers/brand-price-check-china-marketplaces/)
- [How do I export Taobao and Tmall product reviews for analysis?](https://okdata.online/answers/taobao-tmall-reviews-export/)
- [How can I see how many units a Taobao or Tmall product sold in the last 30 days?](https://okdata.online/answers/taobao-product-sales-last-30-days/)
- [How do I compare second-hand prices on Xianyu with new prices on Taobao?](https://okdata.online/answers/xianyu-used-vs-taobao-new-price/)
- [Product detail API](https://okdata.online/roles/products-get/)
- [Product reviews API](https://okdata.online/roles/products-reviews-list/)
- [Product search API](https://okdata.online/roles/products-search/)
- [Taobao trending searches: today’s list](https://okdata.online/tools/hot-search/taobao/)

## Sources

Where people asked this (read 2026-11-29): 

- https://okdata.online/zh/apis/taobao/products/search/

Updated 2026-11-29
