Canonical page: https://okdata.online/answers/pinduoduo-product-search-api/

# Is there a Pinduoduo product search API? Prices, units sold and subsidies by keyword

> Search Pinduoduo by keyword and get 20 products a page as JSON: group-buy price in yuan, units sold, coupon price and badges, then check which are in the Ten Billion Subsidy. A real run for earbuds.

**Short answer: **Yes: okdata's Pinduoduo product search (/v1/pinduoduo/search/products) takes a Chinese keyword and returns 20 products on sale a page, each with its title, link, group-buy price in yuan, units sold, pictures and shop name, plus the coupon price and badges in ext, with no Pinduoduo account. Sort by relevance, best sellers or price; a page costs $0.012. Which products are in the Ten Billion Subsidy (百亿补贴) is a separate check of up to 50 product IDs for $0.012.

Pinduoduo is China's discount marketplace, run by PDD Holdings, the company behind Temu. For a cross-border seller or a sourcing agent it answers a plain question: what does this kind of product sell for inside China, and which listings actually move? For a brand, it shows who is selling its products and at what price. The app is in Chinese and the numbers sit behind labels such as 42.8万+, so reading it by hand does not scale. An API returns the same listings as JSON.

## The endpoints

| What you need | Endpoint | Price |
|---|---|---|
| Products on sale for a keyword, by relevance, best sellers or price, 20 a page | [Pinduoduo product search](/apis/pinduoduo/products/search/) | $0.012 |
| Whether up to 50 products are in the Ten Billion Subsidy | [Pinduoduo subsidy check](/apis/pinduoduo/subsidy/checks/list/) | $0.012 |
| Buyers' reviews of one product, 10 a page, photo reviews only if you like | [Pinduoduo product reviews](/apis/pinduoduo/products/reviews/list/) | $0.035 |
| The trending words under the search box | [Pinduoduo trending searches](/apis/pinduoduo/trends/list/) | $0.007 |

Each product has its ID (goods_id) and link, title, group-buy price in yuan, units sold (`sold`), pictures and the shop's name. `ext` adds the coupon price (`coupon_price`), the units-sold label as Pinduoduo shows it (`sales_count_label`), stock, service and chart badges (`tags`) and a shop code. Ratings, review counts and the shop ID are not in search results, and `meta.unavailable` names them.

The keyword has to be in Chinese, the way a shopper there would type it: 蓝牙耳机 for Bluetooth earbuds, 羽绒服 for a down jacket.

## A real run

On December 23, 2026, around 09:26 UTC, we searched 蓝牙耳机 in all three orders and read the second page of the default one: 52 different products. We checked the first 50 against the Ten Billion Subsidy and read the trending words. The six calls cost $0.067 in all.

| 蓝牙耳机, first page | Relevance | Best sellers | Price, low to high |
|---|---|---|---|
| Median group-buy price | ¥26.8 | ¥33.9 | ¥12.7 |
| 100,000+ units sold | 7 | 11 | 4 |
| Coupon price below the group-buy price | 10 | 11 | 8 |
| Under ¥10 | 4 | 1 | 9 |

What stood out:

- **The subsidy badge is mostly missing.** The check put 17 of the first 50 products in the Ten Billion Subsidy, but only one of them said so in its search badges. All 17 were brand products: Lenovo 10, Acer 3, Edifier 2, and one each from Philips and ASUS, at ¥22.50 to ¥118.79 with a median of ¥35.20. The other 33 had a median of ¥19.76.
- **"Best sellers" is not a strict sort.** The first listing on that page had sold 428,000 units; the 16th showed 1.3 million, three times as many. Pull a few pages and sort by `sold` yourself.
- **Coupons change the price you compare.** On the relevance page, 10 of the 20 listings had a coupon price below the group-buy price, by ¥1 to ¥10. One listed at ¥15.28 came to ¥5.28 with the coupon.
- **The price order is loose.** It roughly follows the coupon price: a ¥6.98 listing came sixth, after a ¥7.90 one, and the last on the page was a ¥450.90 noise-cancelling pair with no sales. Half of the first ten had sold fewer than 1,000 units.
- **One brand, many shops.** Lenovo had 11 of the 52 products, from 11 different Lenovo-branded stores, at ¥29.50 to ¥52.89. For price checks, match on the model in the title and on the shop name.
- **Labels and counts don't always agree.** For 8 of the 52, `sold` and the label differed: one labelled 3万+ (30,000+) had `sold` at 6,413. Keep both columns.
- **Pages don't repeat.** Page two shared no product with page one. The three first pages together held 60 listings, 37 of them distinct.

That day, 耳机 (earphones) was the second trending search on Pinduoduo, after 袜子 (socks). Gloves, hand warmers, down jackets and electric blankets were on the list too.

## Before you build a sheet

- Prices are in yuan (CNY). Search gives the group-buy price; `ext.coupon_price` is empty when there is no coupon.
- Results are what Pinduoduo showed at the moment of the call. Prices, coupons and subsidy status move, so for monitoring, search the same word on a schedule and compare by product ID.
- The subsidy check answers yes or no for each product and nothing else, so join it to search results by ID.

## A sourcing sheet in four steps

1. Start from the Chinese name of your product, or from the trending words.
2. For each word, pull 3 to 5 pages in best-seller and relevance order, drop repeats by product ID and sort by `sold`.
3. Send the top 50 IDs to the subsidy check and mark the subsidised ones.
4. For listings worth a closer look, read the reviews, photo reviews only if you like.

One word, five pages and one check cost $0.072. To set Pinduoduo prices against wholesale and resale, see [how to compare 1688 wholesale, Taobao retail and Xianyu resale prices for one product](/answers/china-price-levels-1688-taobao-xianyu/). With the [okdata MCP server](/mcp/) connected, you can ask Claude, Cursor or any MCP client: "Which of the 20 best-selling Bluetooth earbuds on Pinduoduo are in the Ten Billion Subsidy, and what do they cost after coupons?"

New accounts usually get $0.20 of trial credit to try it.

## Endpoints used

- [Pinduoduo product search](https://okdata.online/apis/pinduoduo/products/search/) `pinduoduo.products.search`: $0.012 per call · about 20 products per page
- [Pinduoduo subsidy check](https://okdata.online/apis/pinduoduo/subsidy/checks/list/) `pinduoduo.subsidy.checks.list`: $0.012 per call · about 2 products per page
- [Pinduoduo product reviews](https://okdata.online/apis/pinduoduo/products/reviews/list/) `pinduoduo.products.reviews.list`: $0.035 per call · about 10 reviews per page
- [Pinduoduo trending searches](https://okdata.online/apis/pinduoduo/trends/list/) `pinduoduo.trends.list`: $0.007 per call · about 20 board entries per page

## More about Pinduoduo (拼多多)

- [Pinduoduo (拼多多) API](https://okdata.online/apis/pinduoduo/)
- [Trending topics API](https://okdata.online/roles/trends-list/)
- [Product reviews API](https://okdata.online/roles/products-reviews-list/)
- [Product search API](https://okdata.online/roles/products-search/)
- [Pinduoduo trending searches: today’s list](https://okdata.online/tools/hot-search/pinduoduo/)

## Sources

Where people asked this (read 2026-12-23): 

- https://okdata.online/zh/apis/pinduoduo/products/search/
- https://mobile.yangkeduo.com/goods.html?goods_id=979246730054

Updated 2026-12-23
