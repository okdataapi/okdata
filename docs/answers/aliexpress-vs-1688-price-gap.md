Canonical page: https://okdata.online/answers/aliexpress-vs-1688-price-gap/

# How much cheaper is 1688 than AliExpress for the same product, and how do I check it by API?

> Search AliExpress in US dollars and 1688's cross-border catalog in English with one keyword, then compare unit prices, minimum orders and units sold side by side.

**Short answer: **Search the same English keyword on AliExpress and on 1688's cross-border catalog through okdata: AliExpress returns US-dollar prices for $0.022 a call, and 1688 returns yuan prices with minimum order and English titles for $0.035. Comparing 20 products on both costs $1.14.

Dropshippers and small importers usually start on AliExpress: English, dollars, ships abroad, one piece at a time. Sooner or later someone tells them the same product is far cheaper on 1688, China's domestic wholesale site. Sometimes it is. But 1688 sells in yuan, in bulk, inside China, and the gap that matters is the one left after minimum orders, domestic freight and an agent. You can measure it product by product instead of trusting a rule of thumb.

## Two searches, one keyword

- [AliExpress product search](/apis/aliexpress/products/search/): title, price in US dollars for the ship-to `country` you pass (US by default; try MX for Mexico), units sold and rating. Sort by sales to see what actually moves.
- [1688 cross-border product search](/apis/alibaba_1688/cross_border/products/search/): 1688's cross-border catalog searched with an English keyword, titles translated to English (the Chinese title is in `ext`), price in yuan, minimum order, 90-day sales, ship-from city, and filters for dropshipping and free shipping.

Both return about 20 results a page. Because both take English, you don't need a Chinese keyword for a first comparison.

## Make the comparison fair

- **Convert and add costs.** 1688 prices are in yuan and exclude shipping abroad. Convert at the day's rate, then add domestic freight, the agent's fee and international shipping before comparing with an AliExpress price that already includes delivery to the buyer's country.
- **Match the order size.** The 1688 price in search is usually the cheapest tier. Read the real price at your quantity with [1688 product details](/apis/alibaba_1688/products/get/), as explained in [1688 tiered prices, MOQ and shipping](/answers/1688-tiered-price-moq-shipping-fee/).
- **Match the product.** Compare medians of the top sellers, not the single cheapest listing, and check titles or images for the same variant.

An assistant connected at `https://api.okdata.online/mcp` ([setup](/mcp/)) can run both searches and build the table: "Search 'silicone ice cube tray' on AliExpress for Mexico and on 1688 cross-border. Median price of the top 10 by sales on each, in US dollars, and the typical 1688 minimum order."

For Chinese retail and resale prices too, see [comparing 1688, Taobao and Xianyu prices](/answers/china-price-levels-1688-taobao-xianyu/).

## What it costs

| Job | Calls | Cost |
|---|---|---|
| One product on both sites | 2 | $0.057 |
| 20 products on both, plus details on the best 1688 offer each | 60 | $1.84 |

Pay per call; new accounts usually get $0.20 of trial credit.

## Endpoints used

- [AliExpress product search](https://okdata.online/apis/aliexpress/products/search/) `aliexpress.products.search`: $0.022 per call · about 20 products per page
- [1688 cross-border product search](https://okdata.online/apis/alibaba_1688/cross_border/products/search/) `alibaba_1688.cross_border.products.search`: $0.035 per call · about 20 products per page
- [1688 product details](https://okdata.online/apis/alibaba_1688/products/get/) `alibaba_1688.products.get`: $0.035 per call

## More about AliExpress

- [AliExpress API](https://okdata.online/apis/aliexpress/)
- [How can a seller outside China search 1688 for suppliers and factory prices from an AI agent or a script?](https://okdata.online/answers/1688-supplier-search-outside-china/)
- [How do I find the real best sellers on 1688 when every top result shows 100,000+ sold?](https://okdata.online/answers/1688-best-sellers-yearly-sales/)
- [How do I find the same product on 1688 from a photo, from outside China?](https://okdata.online/answers/1688-search-by-image-same-product/)
- [How do I get a 1688 offer's tiered wholesale prices, minimum order and shipping fee through an API?](https://okdata.online/answers/1688-tiered-price-moq-shipping-fee/)
- [How can I compare 1688 wholesale, Taobao retail and Xianyu resale prices for one product from outside China?](https://okdata.online/answers/china-price-levels-1688-taobao-xianyu/)
- [Product detail API](https://okdata.online/roles/products-get/)
- [Product search API](https://okdata.online/roles/products-search/)

## Sources

Where people asked this (read 2026-12-04): 

- https://www.worldfirst.com/nz/blog/ecommerce-seller-resources/1688-vs-aliexpress/
- https://community.shopify.com/t/are-there-services-to-purchase-from-1688-instead-of-aliexpress/50396

Updated 2026-12-04
