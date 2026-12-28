Canonical page: https://okdata.online/answers/xianyu-taobao-resale-price-monitor/

# How can I monitor Taobao and Xianyu prices for a product every week from outside China?

> A weekly job that searches Taobao and Xianyu for your products, stores low, median and high prices, and flags when resale prices drop toward retail or below wholesale.

**Short answer: **Run one Taobao search and one Xianyu search per product each week through okdata and store the prices: Taobao costs $0.075 a call and Xianyu $0.035, from any country with no Chinese account. Watching 25 products weekly comes to $2.75 a week.

If you resell Chinese products abroad, or buy second-hand Chinese stock to export (cameras, phones, collectible toys, designer goods), two prices move under you. Taobao and Tmall set the retail price Chinese shoppers pay. Xianyu, China's largest second-hand marketplace, shows what the same items fetch used or as "brand new, unopened" resale, and it reacts first when a product is fading or being dumped. Xianyu is also hard to use outside China. A weekly API job gives you both prices as a time series.

## What to call

- [Taobao product search](/apis/taobao/products/search/): title, price and list price, recent buyers, shop and ship-from city. Sort by sales, limit to Tmall, or set a price range to skip accessories. The price is the one the result list shows, often after a coupon.
- [Xianyu listing search](/apis/xianyu/products/search/): title, asking price and original price, seller and area. Sort by newest to see this week's listings, or by price.
- [Xianyu listing details](/apis/xianyu/products/get/): for listings you want to follow closely, the condition, views, wants and favorites, and the seller's items sold. "Wants" is not in search results; it is the best demand signal on Xianyu.

## A weekly loop

For each product keyword (a model number works best, such as a camera model): run both searches, drop listings whose titles don't match, then save the date, count, lowest, median and highest price per platform to a CSV or a sheet. After four weeks you have a trend. Useful alerts:

- **Xianyu median falls below 60% of Taobao**: resale supply is growing; good for buying stock, bad for selling new.
- **Taobao median drops sharply**: a price cut or a new model. Check before you reorder.
- **Many new Xianyu listings marked brand new**: often channel overstock.

An assistant connected at `https://api.okdata.online/mcp` ([setup](/mcp/)) can run the weekly check from a list: "For these 25 model numbers, give Taobao and Xianyu median prices and compare with last week's table."

For wholesale prices as a third level, see [comparing 1688, Taobao and Xianyu prices](/answers/china-price-levels-1688-taobao-xianyu/). For one-off exports, see [Xianyu search and export](/answers/xianyu-search-export/).

## What it costs

| Job | Calls | Cost |
|---|---|---|
| 25 products, both platforms, once | 50 | $2.75 |
| The same every week for a year | 2,600 | $143.00 |
| Plus details on 5 Xianyu listings per product each week | 125 a week | $4.375 a week |

Pay per call; new accounts usually get $0.20 of trial credit.

## Endpoints used

- [Taobao product search](https://okdata.online/apis/taobao/products/search/) `taobao.products.search`: $0.075 per call · about 10 products per page
- [Xianyu listing search](https://okdata.online/apis/xianyu/products/search/) `xianyu.products.search`: $0.035 per call · about 10 products per page
- [Xianyu listing details](https://okdata.online/apis/xianyu/products/get/) `xianyu.products.get`: $0.035 per call

## More about Taobao & Tmall

- [Taobao & Tmall API](https://okdata.online/apis/taobao/)
- [How do I compare second-hand prices on Xianyu with new prices on Taobao?](https://okdata.online/answers/xianyu-used-vs-taobao-new-price/)
- [How can I compare 1688 wholesale, Taobao retail and Xianyu resale prices for one product from outside China?](https://okdata.online/answers/china-price-levels-1688-taobao-xianyu/)
- [How can a brand outside China see what its products sell for on Taobao, 1688, Douyin Shop and Xianyu?](https://okdata.online/answers/brand-price-check-china-marketplaces/)
- [How do I search Xianyu listings by keyword and export them?](https://okdata.online/answers/xianyu-search-export/)
- [How can I see how many units a Taobao or Tmall product sold in the last 30 days?](https://okdata.online/answers/taobao-product-sales-last-30-days/)
- [Product detail API](https://okdata.online/roles/products-get/)
- [Product search API](https://okdata.online/roles/products-search/)
- [Taobao trending searches: today’s list](https://okdata.online/tools/hot-search/taobao/)

## Sources

Where people asked this (read 2026-12-04): 

- https://github.com/Usagi-org/ai-goofish-monitor

Updated 2026-12-04
