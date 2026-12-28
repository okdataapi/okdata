Canonical page: https://okdata.online/answers/1688-tiered-price-moq-shipping-fee/

# How do I get a 1688 offer's tiered wholesale prices, minimum order and shipping fee through an API?

> Read a 1688 offer's price ladder, minimum order, variants and stock by ID, then quote domestic shipping to your forwarder's province, from any country.

**Short answer: **Read the offer by ID with okdata's 1688 product details: it returns the tiered wholesale prices, minimum order, variants with stock and ship-from location for $0.035. A second call quotes the supplier's freight to a Chinese province, such as your forwarder's warehouse, for $0.035. Both for 25 offers come to $1.75.

A 1688 search result shows one price per offer, usually the cheapest tier, and that number is what makes 1688 look so cheap next to AliExpress. Your real unit cost depends on how many you buy, which variant you pick, and what the supplier charges to ship to the warehouse that consolidates your order. Importers in the US, Mexico or Europe who build a landed-cost sheet need all three for every candidate offer.

## Step 1: the price ladder

[1688 product details](/apis/alibaba_1688/products/get/) takes the offer ID (the number in a `detail.1688.com/offer/<id>.html` link, or `id` in a [search](/apis/alibaba_1688/products/search/) result) and returns:

- the price range and each quantity break, for example 2–49 pieces at one price, 50–499 at a lower one, 500+ lower again;
- the minimum order;
- variants (color, size, model) with their own prices and stock;
- units sold this year, images and video, and the supplier;
- the shipping fee shown on the page and where it ships from.

Ask for `view=full` to get every field; the tier list and minimum order sit under `ext`.

## Step 2: the freight to your forwarder

1688 suppliers ship inside China. [1688 shipping fee](/apis/alibaba_1688/products/shipping/get/) applies the supplier's freight template to a destination province, quantity and, for weight-priced templates, weight in kg. Pass the province of your forwarder or agent warehouse (often Guangdong, Zhejiang or Fujian) and you get the first-piece or first-kg fee, the fee for each further step, and the total when 1688 works it out. International freight, duty and the agent's fee come on top.

## A landed-cost row per offer

For each offer, multiply the tier price at your quantity by the quantity, add the domestic freight, convert yuan at the day's rate, then add your international and duty estimate. An AI assistant connected at `https://api.okdata.online/mcp` ([setup](/mcp/)) can do the two calls and the arithmetic in one request: "For these 10 1688 offer IDs, give me the unit price at 300 pieces, the minimum order and the shipping fee to Guangdong."

To find candidate offers first, see [searching 1688 from outside China](/answers/1688-supplier-search-outside-china/) or [finding the same product by image](/answers/1688-search-by-image-same-product/).

## What it costs

| Job | Calls | Cost |
|---|---|---|
| One offer: ladder plus freight | 2 | $0.07 |
| One search, then ladder and freight on 25 offers | 51 | $1.785 |

Prices are per call with no subscription, and new accounts usually get $0.20 of trial credit.

## Endpoints used

- [1688 product details](https://okdata.online/apis/alibaba_1688/products/get/) `alibaba_1688.products.get`: $0.035 per call
- [1688 shipping fee](https://okdata.online/apis/alibaba_1688/products/shipping/get/) `alibaba_1688.products.shipping.get`: $0.035 per call
- [1688 product search](https://okdata.online/apis/alibaba_1688/products/search/) `alibaba_1688.products.search`: $0.035 per call · about 20 products per page

## More about 1688

- [1688 API](https://okdata.online/apis/alibaba_1688/)
- [How can a seller outside China search 1688 for suppliers and factory prices from an AI agent or a script?](https://okdata.online/answers/1688-supplier-search-outside-china/)
- [How do I find the real best sellers on 1688 when every top result shows 100,000+ sold?](https://okdata.online/answers/1688-best-sellers-yearly-sales/)
- [How can I compare 1688 wholesale, Taobao retail and Xianyu resale prices for one product from outside China?](https://okdata.online/answers/china-price-levels-1688-taobao-xianyu/)
- [How do I export every product from a 1688 supplier's shop, sorted by sales?](https://okdata.online/answers/1688-shop-all-products-export/)
- [How do I find the same product on 1688 from a photo, from outside China?](https://okdata.online/answers/1688-search-by-image-same-product/)
- [Product detail API](https://okdata.online/roles/products-get/)
- [Product search API](https://okdata.online/roles/products-search/)
- [1688 trending searches: today’s list](https://okdata.online/tools/hot-search/1688/)

## Sources

Where people asked this (read 2026-12-04): 

- https://pdf-intl.alicdn.com/1688%20Cloud%20Hub%20Developer%27s%20Guide.pdf
- https://community.shopify.com/t/can-you-achieve-dropshipping-with-1688/19950

Updated 2026-12-04
