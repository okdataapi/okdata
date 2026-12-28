Canonical page: https://okdata.online/answers/1688-search-by-image-same-product/

# How do I find the same product on 1688 from a photo, from outside China?

> Send a product photo link and get matching 1688 offers with wholesale price, minimum order and supplier, from any country and with no 1688 account.

**Short answer: **Use 1688's image search through okdata: pass a link to the photo and you get about 20 look-alike offers with wholesale price in yuan, minimum order, units sold and the supplier, for $0.035 a call. The cross-border version returns English titles for the same price. Checking 30 product photos costs $1.05.

You have a photo: a bestseller on Amazon or TikTok Shop, a sample a customer sent, a product shot from a trade show. You want to know which Chinese suppliers make it and what it costs wholesale. Keyword search on 1688 is hard when you don't know what the product is called in Chinese. Image search skips the name. 1688 has it built in (拍立淘 in the app), but the app wants a Chinese account and the website is slow and blocked for many automated tools abroad.

## Two endpoints, one photo

- [1688 image search](/apis/alibaba_1688/products/search_by_image/): offers that look like the picture, with Chinese titles, wholesale price, minimum order, units sold, repurchase rate and the supplier. Sort by sales or price, or keep 1688's order, and narrow with a price range in yuan.
- [1688 cross-border image search](/apis/alibaba_1688/cross_border/products/search_by_image/): the same idea in 1688's cross-border catalog, with titles in English (or Russian, Vietnamese, Japanese, Korean) and a dropshipping price. Use it when you want to read the results without translating.

Each costs $0.035 a call. The photo goes in as an `https` link. Pictures hosted on alicdn.com (the images on 1688, Alibaba and AliExpress listings) match best; a photo on another site may not be readable, so when a match fails, try the product image from an AliExpress listing of the same item.

## With an AI assistant

Add `https://api.okdata.online/mcp` as a connector in Claude, ChatGPT or Cursor ([setup](/mcp/)) and paste the image link:

> "Find this product on 1688 by image: <link>. Sort by sales. Show the ten closest offers with price, minimum order, supplier city and whether the supplier is a factory."

## After the match

Results that look the same are not always the same product. Open the two or three best offers with [1688 product details](/apis/alibaba_1688/products/get/) to compare tiered prices, variants and materials, and read the supplier with [supplier profile](/apis/alibaba_1688/shops/get/) to see years on 1688, service ratings and whether it is a factory. To understand the price ladder, see [1688 tiered prices, MOQ and shipping](/answers/1688-tiered-price-moq-shipping-fee/).

## What it costs

| Job | Calls | Cost |
|---|---|---|
| One photo, first page | 1 | $0.035 |
| 30 photos, then details on the best 3 of each | 120 | $4.20 |

You pay per call, with no subscription. New accounts usually get $0.20 of trial credit.

## Endpoints used

- [1688 image search](https://okdata.online/apis/alibaba_1688/products/search_by_image/) `alibaba_1688.products.search_by_image`: $0.035 per call · about 20 products per page
- [1688 cross-border image search](https://okdata.online/apis/alibaba_1688/cross_border/products/search_by_image/) `alibaba_1688.cross_border.products.search_by_image`: $0.035 per call · about 20 products per page
- [1688 product details](https://okdata.online/apis/alibaba_1688/products/get/) `alibaba_1688.products.get`: $0.035 per call
- [1688 supplier profile](https://okdata.online/apis/alibaba_1688/shops/get/) `alibaba_1688.shops.get`: $0.035 per call

## More about 1688

- [1688 API](https://okdata.online/apis/alibaba_1688/)
- [How do I find the real best sellers on 1688 when every top result shows 100,000+ sold?](https://okdata.online/answers/1688-best-sellers-yearly-sales/)
- [How can a seller outside China search 1688 for suppliers and factory prices from an AI agent or a script?](https://okdata.online/answers/1688-supplier-search-outside-china/)
- [How can I find real factories on 1688, not traders, from outside China?](https://okdata.online/answers/1688-find-factory-api/)
- [How do I get a 1688 offer's tiered wholesale prices, minimum order and shipping fee through an API?](https://okdata.online/answers/1688-tiered-price-moq-shipping-fee/)
- [How much cheaper is 1688 than AliExpress for the same product, and how do I check it by API?](https://okdata.online/answers/aliexpress-vs-1688-price-gap/)
- [Product detail API](https://okdata.online/roles/products-get/)
- [1688 trending searches: today’s list](https://okdata.online/tools/hot-search/1688/)

## Sources

Where people asked this (read 2026-12-04): 

- https://developer.aliyun.com/article/1677637
- https://community.shopify.com/t/are-there-services-to-purchase-from-1688-instead-of-aliexpress/50396

Updated 2026-12-04
