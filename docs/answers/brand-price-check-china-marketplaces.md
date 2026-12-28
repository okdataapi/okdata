Canonical page: https://okdata.online/answers/brand-price-check-china-marketplaces/

# How can a brand outside China see what its products sell for on Taobao, 1688, Douyin Shop and Xianyu?

> Search Taobao, 1688, Douyin Shop and Xianyu for your product from any country, with no Chinese account: every listing's price, sales and shop as JSON, ready for a price sheet or an AI agent.

**Short answer: **Search each marketplace through okdata instead of the apps: it returns public listings from Taobao and Tmall, 1688, Douyin Shop and Xianyu to callers in any country, with no Chinese account or phone number. One keyword on all four costs $0.24 and returns the price, sales figure and shop of every listing on the first page, so you can see the retail spread, wholesale offers and second-hand listings side by side.

A European kitchenware brand sells through a Tmall flagship store and a few distributors. Head office wants to know three things each week: what its thermos sells for across China, who is undercutting the authorised price, and whether copies or grey imports are turning up. The team has no Chinese accounts and reads no Chinese.

The prices are public on every marketplace, but each one sits behind its own app. Taobao and Douyin Shop ask for a Chinese phone number to do much. 1688 is a wholesale site where prices depend on order size. Xianyu, the second-hand app, barely works outside China. Reading the four through one API gets around all of that: send a keyword, get every listing on the first page back as JSON with price, sales and shop, and let a script or an AI assistant build the table.

## What each marketplace tells you

| Marketplace | What it shows | Endpoint | Price |
|---|---|---|---|
| Taobao and Tmall | Retail price and sales, flagship stores next to resellers | [product search](/apis/taobao/products/search/) | $0.075 |
| 1688 | Factory and wholesale price, minimum order, supplier region | [product search](/apis/alibaba_1688/products/search/) | $0.035 |
| Douyin Shop | What livestream and short-video sellers charge | [product search](/apis/douyin_shop/products/search/) | $0.095 |
| Xianyu | Second-hand and "brand new, unopened" resale | [product search](/apis/xianyu/products/search/) | $0.035 |

To follow one listing over time, read it by ID with [product detail](/apis/taobao/products/get/) ($0.06); to see why buyers chose it, pull its [reviews](/apis/taobao/products/reviews/list/).

## What a real run looks like

We ran the open-source [taobao-1688-price-monitor](https://github.com/okdataapi/taobao-1688-price-monitor) script on 26 November 2026 for two winter products, one search page per marketplace. Eight calls cost $0.282.

| Electric blanket (yuan) | Listings | Lowest | Median | Highest |
|---|---|---|---|---|
| Taobao | 10 | 51.90 | 97.58 | 323.00 |
| 1688 | 20 | 4.90 | 24.00 | 45.00 |
| Xianyu | 10 | 54.00 | 450.00 | 508.00 |
| Douyin Shop | 30 | 14.90 | 20.40 | 299.00 |

Three things stood out, and each is the kind of signal a brand team watches for:

- **The wholesale gap.** Taobao's median was 4.1 times 1688's. For hand warmer patches the gap was far larger: 1688 suppliers offered them at 0.11 to 0.13 yuan each, while single ones sold on Taobao for 8.68 yuan and up.
- **The channel gap.** Douyin Shop's median for electric blankets was lower than Taobao's: livestream sellers lead with cheap entry products.
- **The resale surprise.** Xianyu had the highest median. Four of its ten listings were "brand new" far-infrared heated blankets at 450 to 508 yuan, not second-hand goods. That is the place to look for grey stock and copies of your own product.

Comparisons need care. A keyword such as "hand warmer" returns disposable patches on 1688 and rechargeable devices on Taobao, so compare like with like by filtering titles, or search your model number instead.

## A weekly price sheet for one brand

1. Search your brand name and two or three model numbers on all four marketplaces.
2. Keep listing ID, title, price, sales and shop, and store each run.
3. Flag listings below your authorised price, new shops using your brand name, and "brand new" resale on Xianyu.
4. Hand the flagged rows to your AI assistant to translate titles and draft the weekly note.

Three keywords on four marketplaces once a week comes to $2.88 a month. The same calls work from Claude, Cursor or any MCP client through the [okdata MCP server](/mcp/), so you can also just ask: "What does our 500 ml thermos sell for on Taobao and Douyin Shop this week?"

New accounts usually get $0.20 of trial credit to try it.

## Endpoints used

- [Taobao product search](https://okdata.online/apis/taobao/products/search/) `taobao.products.search`: $0.075 per call · about 10 products per page
- [1688 product search](https://okdata.online/apis/alibaba_1688/products/search/) `alibaba_1688.products.search`: $0.035 per call · about 20 products per page
- [Douyin Shop product search](https://okdata.online/apis/douyin_shop/products/search/) `douyin_shop.products.search`: $0.095 per call · about 30 products per page
- [Xianyu listing search](https://okdata.online/apis/xianyu/products/search/) `xianyu.products.search`: $0.035 per call · about 10 products per page
- [Taobao product details](https://okdata.online/apis/taobao/products/get/) `taobao.products.get`: $0.06 per call
- [Taobao product reviews](https://okdata.online/apis/taobao/products/reviews/list/) `taobao.products.reviews.list`: $0.075 per call · about 20 reviews per page

## More about Taobao & Tmall

- [Taobao & Tmall API](https://okdata.online/apis/taobao/)
- [How can I compare 1688 wholesale, Taobao retail and Xianyu resale prices for one product from outside China?](https://okdata.online/answers/china-price-levels-1688-taobao-xianyu/)
- [Can I trust Taobao star ratings when I source a product from China?](https://okdata.online/answers/taobao-star-ratings-default-reviews/)
- [Is there a cheap, pay-per-call Taobao product search API?](https://okdata.online/answers/taobao-product-search-api-cheap/)
- [How do I export Taobao and Tmall product reviews for analysis?](https://okdata.online/answers/taobao-tmall-reviews-export/)
- [How can I see how many units a Taobao or Tmall product sold in the last 30 days?](https://okdata.online/answers/taobao-product-sales-last-30-days/)
- [Product detail API](https://okdata.online/roles/products-get/)
- [Product reviews API](https://okdata.online/roles/products-reviews-list/)
- [Product search API](https://okdata.online/roles/products-search/)
- [Taobao trending searches: today’s list](https://okdata.online/tools/hot-search/taobao/)

## Sources

Where people asked this (read 2026-11-27): 

- https://github.com/okdataapi/taobao-1688-price-monitor

Updated 2026-11-27
