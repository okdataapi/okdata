Canonical page: https://okdata.online/answers/1688-shop-all-products-export/

# How do I export every product from a 1688 supplier's shop, sorted by sales?

> From a 1688 supplier's member ID (b2b-…), page through its whole catalogue with title, wholesale price in CNY, units sold and link, sorted by sales, price or listing date. A real run and cost.

**Short answer: **Pass a 1688 supplier's member ID (starting b2b-) to okdata's 1688 supplier products and you get about 20 products a page with title, wholesale price, units sold and link, sortable by sales, price or listing date, for $0.035 a page and no 1688 login. A 200-product shop is 10 pages, $0.35.

1688 is Alibaba's domestic wholesale marketplace, where Chinese factories sell to resellers, and the place many Amazon, Shopify and TikTok Shop sellers source from before an agent ever gets involved. Once you find a promising factory, you want its whole catalogue in a sheet: what it really specialises in, which items sell, and the price range. The site is Chinese-only, wants a login for much of it, and has no export.

## The member ID

The endpoint takes the supplier's member ID, like `b2b-2222843280068b7e78`. Get it from `shop.id` in [1688 product search](/apis/alibaba_1688/products/search/) results, or from [1688 product details](/apis/alibaba_1688/products/get/) if you already have a product link.

## What comes back

Call [1688 supplier products](/apis/alibaba_1688/shops/products/list/) with `id`. `sort` takes `default`, `sales`, `price_asc`, `price_desc`, `newest` or `oldest`. Each product has:

- `id` and `url` (the detail.1688.com page)
- `title`, in Chinese
- `price`: wholesale price in CNY
- `sold`: units sold

Pass `page.next_cursor` for the next page.

## A real run

On 29 November 2026 we pulled the first sales-sorted page for a glassware factory in Xuzhou (member ID b2b-2222843280068b7e78): 20 products for $0.022. The best seller was a ¥3.40 glass oil dispenser with an auto-opening lid, 1,286 sold; second a ¥22.50 USB-rechargeable pepper grinder, 492; third a ¥1.88 stainless grinder bottle, 390. Thirteen of the 20 were grinders or oil bottles, priced from ¥0.98 to ¥23, so the factory's niche is obvious at a glance. The sales order is 1688's own and occasionally swaps neighbours (195 listed above 197), so re-sort in your sheet if it matters.

## Comparing suppliers

Loop over the cursor and write title, price, units sold and link to a CSV; an LLM can translate the titles to English in the same pass. To compare factories, search a product keyword first, collect the `shop.id`s, then pull each shop's first sales page: five suppliers cost $0.175. For finding suppliers from outside China in the first place, see [searching 1688 suppliers from abroad](/answers/1688-supplier-search-outside-china/). New accounts get free credit.

## Endpoints used

- [1688 supplier products](https://okdata.online/apis/alibaba_1688/shops/products/list/) `alibaba_1688.shops.products.list`: $0.035 per call · about 20 products per page
- [1688 product search](https://okdata.online/apis/alibaba_1688/products/search/) `alibaba_1688.products.search`: $0.035 per call · about 20 products per page
- [1688 product details](https://okdata.online/apis/alibaba_1688/products/get/) `alibaba_1688.products.get`: $0.035 per call

## More about 1688

- [1688 API](https://okdata.online/apis/alibaba_1688/)
- [How can a seller outside China search 1688 for suppliers and factory prices from an AI agent or a script?](https://okdata.online/answers/1688-supplier-search-outside-china/)
- [How do I find the real best sellers on 1688 when every top result shows 100,000+ sold?](https://okdata.online/answers/1688-best-sellers-yearly-sales/)
- [How do I get a 1688 offer's tiered wholesale prices, minimum order and shipping fee through an API?](https://okdata.online/answers/1688-tiered-price-moq-shipping-fee/)
- [How can I compare 1688 wholesale, Taobao retail and Xianyu resale prices for one product from outside China?](https://okdata.online/answers/china-price-levels-1688-taobao-xianyu/)
- [How can I find real factories on 1688, not traders, from outside China?](https://okdata.online/answers/1688-find-factory-api/)
- [Product detail API](https://okdata.online/roles/products-get/)
- [Product search API](https://okdata.online/roles/products-search/)
- [1688 trending searches: today’s list](https://okdata.online/tools/hot-search/1688/)

## Sources

Where people asked this (read 2026-11-29): 

- https://okdata.online/zh/apis/alibaba_1688/shops/products/list/

Updated 2026-11-29
