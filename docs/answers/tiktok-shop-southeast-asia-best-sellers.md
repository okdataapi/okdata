Canonical page: https://okdata.online/answers/tiktok-shop-southeast-asia-best-sellers/

# How can I see what sells best on TikTok Shop in Southeast Asia?

> Pull TikTok Shop's hot-selling board for Indonesia, Thailand, Vietnam, the Philippines or Malaysia as JSON: price, units sold, rating and shop. A real five-country run and what it shows.

**Short answer: **Call okdata's TikTok Shop hot sellers endpoint with a country code. Each call ($0.0025) returns 20 products with title, price and original price, units sold, rating, reviews and shop, with no seller account in that market. One snapshot of five Southeast Asian countries costs $0.0125; drill into a category with the category products endpoint.

TikTok Shop is one of Southeast Asia's largest storefronts, and its best sellers change week to week. Sellers, sourcing agents and brands planning a launch want the same thing: what is actually moving in Jakarta, Bangkok or Manila right now, at what price. Seller Center only shows your own shop, and browsing the app from abroad shows you the wrong country.

The hot sellers board is one API call per country. You get the products in order with the numbers that matter for product research, in the local currency.

## What you can pull

| Data | Endpoint | Price |
|---|---|---|
| Hot sellers in one country (Indonesia, Thailand, Vietnam, the Philippines, Malaysia, Singapore, Japan, Mexico) | [hot sellers](/apis/tiktok/shop/products/trending/) | $0.0025 |
| The category tree for a country | [categories](/apis/tiktok/shop/categories/list/) | $0.0025 |
| Products inside one category | [category products](/apis/tiktok/shop/categories/products/list/) | $0.0025 |

The US, UK and Brazil hot-seller boards are not offered.

## What a real run looks like

We pulled the board for five countries on 27 November 2026, 20 products each. Prices are converted to US dollars at approximate rates.

| Country | Median price | Under $5 | Median units sold | Top seller |
|---|---|---|---|---|
| Indonesia | $1.98 | 18 of 20 | 54,766 | Buy-one-get-one deodorant spray, 1.94 million sold |
| Thailand | $3.17 | 13 of 20 | 104,704 | Wire-free bra, 562,049 sold |
| Vietnam | $3.38 | 15 of 20 | 68,560 | 500 g dessert soup set, 359,189 sold |
| Philippines | $2.57 | 17 of 20 | 74,502 | Oil-control blush, 428,244 sold |
| Malaysia | $4.05 | 13 of 20 | 19,251 | Non-iron round-neck blouse, 121,247 sold |

What stood out:

- **It is a sub-$5 market.** 76 of the 100 best sellers cost under $5 and 93 under $10. The median across all five boards was $2.94.
- **The crossed-out price is part of the pitch.** In four of five countries the median listing showed a "was" price nearly double the current one (46 to 48 percent off; Vietnam 35 percent).
- **Beauty, food and small fashion lead.** Deodorant, blush, perfume packs, dried anchovies, Tay Ninh salt, tempered-glass phone film: cheap, repeat-purchase goods that sell from a short video.
- **Malaysia is different.** Its median units sold was a quarter of Thailand's, and its prices were the highest of the five.

## From best seller to sourcing check

1. Pull the board for your target countries once a day and keep each snapshot.
2. Flag products that are new to the board or whose units sold jumped.
3. Search the same product on [1688](/apis/alibaba_1688/products/search/) ($0.035) to see the factory price before you commit.
4. Ask an AI model to translate titles and write a short brief per country.

Five countries once a day for a month comes to $0.375. The same calls work from Claude, Cursor or any MCP client through the [okdata MCP server](/mcp/): "What are the top TikTok Shop sellers in Indonesia this week, under $3?"

New accounts usually get $0.20 of trial credit to try it.

## Endpoints used

- [TikTok Shop hot sellers](https://okdata.online/apis/tiktok/shop/products/trending/) `tiktok.shop.products.trending`: $0.0025 per call · about 20 products per page
- [TikTok Shop categories](https://okdata.online/apis/tiktok/shop/categories/list/) `tiktok.shop.categories.list`: $0.0025 per call · about 300 results per page
- [TikTok Shop category products](https://okdata.online/apis/tiktok/shop/categories/products/list/) `tiktok.shop.categories.products.list`: $0.0025 per call · about 15 products per page
- [1688 product search](https://okdata.online/apis/alibaba_1688/products/search/) `alibaba_1688.products.search`: $0.035 per call · about 20 products per page

## More about TikTok

- [TikTok API](https://okdata.online/apis/tiktok/)
- [TikTok comments in Python for sentiment analysis (2026)](https://okdata.online/guides/tiktok-comments-python/)
- [How to get TikTok Creative Center top ads by API](https://okdata.online/guides/tiktok-creative-center-top-ads/)
- [How to collect TikTok Shop product reviews by keyword](https://okdata.online/guides/tiktok-shop-product-reviews/)
- [How can a seller outside China search 1688 for suppliers and factory prices from an AI agent or a script?](https://okdata.online/answers/1688-supplier-search-outside-china/)
- [How do I find the real best sellers on 1688 when every top result shows 100,000+ sold?](https://okdata.online/answers/1688-best-sellers-yearly-sales/)
- [How do I get a 1688 offer's tiered wholesale prices, minimum order and shipping fee through an API?](https://okdata.online/answers/1688-tiered-price-moq-shipping-fee/)
- [How can I compare 1688 wholesale, Taobao retail and Xianyu resale prices for one product from outside China?](https://okdata.online/answers/china-price-levels-1688-taobao-xianyu/)
- [How do I export every product from a 1688 supplier's shop, sorted by sales?](https://okdata.online/answers/1688-shop-all-products-export/)
- [TikTok data APIs: the Research API, scraping or a pay-per-call API (2026)](https://okdata.online/compare/tiktok-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [Product search API](https://okdata.online/roles/products-search/)
- [TikTok trending hashtags: today’s list](https://okdata.online/tools/hot-search/tiktok/hashtags/)

## Sources

Where people asked this (read 2026-11-27): 

- https://okdata.online/apis/tiktok/shop/products/trending/

Updated 2026-11-27
