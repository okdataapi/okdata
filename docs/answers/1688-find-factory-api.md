Canonical page: https://okdata.online/answers/1688-find-factory-api/

# How can I find real factories on 1688, not traders, from outside China?

> Search 1688 for factories by what they make: factory level, certifications, product lines, response rate and invoicing, then check each supplier's profile and catalog.

**Short answer: **Search 1688's factory directory through okdata by product keyword: each call returns about 20 factories with company name, member ID, factory level, certifications, main products, response rate and whether they issue invoices, for $0.035. Shortlisting 10 factories with profile and catalog checks costs $0.735.

On 1688 most listings for a popular product come from trading companies, which resell what a factory makes and add a margin. For small orders that is fine. For private label, custom packaging or volume, an importer in the US, Mexico or Europe wants the manufacturer itself: better prices, changes to the product, and fewer surprises about who actually controls quality.

## Search factories, not offers

[1688 factory search](/apis/alibaba_1688/factories/search/) searches suppliers by what they make (keyword in Chinese works best, such as 硅胶厨具 for silicone kitchenware). Each result is a company, not a product:

- company name and member ID (starts with `b2b-`);
- factory level and certifications or services listed;
- main product lines;
- response rate, and whether it issues invoices.

Sort by 1688's order or by repurchase rate. A high repurchase rate means buyers came back, which is a useful signal you can't buy with ads.

## Check each one

Take the member IDs and run two more calls per factory:

1. [Supplier profile](/apis/alibaba_1688/shops/get/): location, years on 1688, how many buyers saved it, service ratings for consultation, logistics and disputes, and whether it is marked a factory, super factory or flagship. Contact details are not included.
2. [Supplier products](/apis/alibaba_1688/shops/products/list/): what it actually sells, with wholesale and dropshipping prices and units sold. A factory with 400 unrelated products is often a trader in disguise; one with 60 variations of one product line usually is not.

An AI assistant connected at `https://api.okdata.online/mcp` ([setup](/mcp/)) can run the whole loop: "Find factories on 1688 for 硅胶厨具, sort by repurchase rate, and for the top 10 show city, years on 1688, ratings and their three best-selling products."

For pricing on the offers you pick, see [1688 tiered prices, MOQ and shipping](/answers/1688-tiered-price-moq-shipping-fee/). To export a whole catalog, see [exporting all of a 1688 shop's products](/answers/1688-shop-all-products-export/).

## What it costs

| Job | Calls | Cost |
|---|---|---|
| One factory search | 1 | $0.035 |
| Search, then profile and first catalog page for 10 factories | 21 | $0.735 |

Pay per call with no subscription; new accounts usually get $0.20 of trial credit.

## Endpoints used

- [1688 factory search](https://okdata.online/apis/alibaba_1688/factories/search/) `alibaba_1688.factories.search`: $0.035 per call · about 20 results per page
- [1688 supplier profile](https://okdata.online/apis/alibaba_1688/shops/get/) `alibaba_1688.shops.get`: $0.035 per call
- [1688 supplier products](https://okdata.online/apis/alibaba_1688/shops/products/list/) `alibaba_1688.shops.products.list`: $0.035 per call · about 20 products per page

## More about 1688

- [1688 API](https://okdata.online/apis/alibaba_1688/)
- [How can a seller outside China search 1688 for suppliers and factory prices from an AI agent or a script?](https://okdata.online/answers/1688-supplier-search-outside-china/)
- [How do I find the real best sellers on 1688 when every top result shows 100,000+ sold?](https://okdata.online/answers/1688-best-sellers-yearly-sales/)
- [How do I find the same product on 1688 from a photo, from outside China?](https://okdata.online/answers/1688-search-by-image-same-product/)
- [How do I export every product from a 1688 supplier's shop, sorted by sales?](https://okdata.online/answers/1688-shop-all-products-export/)
- [How do I get a 1688 offer's tiered wholesale prices, minimum order and shipping fee through an API?](https://okdata.online/answers/1688-tiered-price-moq-shipping-fee/)
- [1688 trending searches: today’s list](https://okdata.online/tools/hot-search/1688/)

## Sources

Where people asked this (read 2026-12-04): 

- https://github.com/mastertang/AlibabaApi/issues/1
- https://community.shopify.com/t/are-there-services-to-purchase-from-1688-instead-of-aliexpress/50396

Updated 2026-12-04
