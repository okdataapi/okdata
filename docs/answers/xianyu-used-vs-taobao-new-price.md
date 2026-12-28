Canonical page: https://okdata.online/answers/xianyu-used-vs-taobao-new-price/

# How do I compare second-hand prices on Xianyu with new prices on Taobao?

> Search Xianyu and Taobao for the same product from any country, then filter by title before comparing. A real run on an Instax camera and Labubu: what to drop, and the cost.

**Short answer: **Search both with the same keyword through okdata, then filter listings by title before you compare: Xianyu (闲鱼) mixes in anything that shares a word. One search on each costs $0.11. Searching 拍立得 mini12 (Instax mini 12), 7 of 9 Xianyu results were not the camera, so the raw Xianyu median of ¥56 meant nothing; the two real used cameras asked ¥500 and ¥560, against ¥578 for the cheapest new mini 13 on Taobao.

Xianyu (闲鱼) is China's biggest second-hand marketplace; Taobao is where the same products sell new. Resellers, collectors and brands watching their resale value all want the same thing: what an item goes for used, next to what it costs new. Both apps need a Chinese account, and neither exports anything.

## The two searches

| Marketplace | Endpoint | Gives you | Price |
|---|---|---|---|
| Xianyu, used | [Xianyu listing search](/apis/xianyu/products/search/) | title, asking price, region, how many people want it | $0.035 |
| Taobao and Tmall, new | [Taobao product search](/apis/taobao/products/search/) | title, price, sales, shop | $0.075 |

A listing ID from Xianyu then gives the condition, views and saves through [Xianyu listing details](/apis/xianyu/products/get/) at $0.035.

## Real run: December 6, 2026

We searched both for two products with the open-source [taobao-1688-price-monitor](https://github.com/okdataapi/taobao-1688-price-monitor), one page each, four searches for $0.22:

```bash
python3 monitor.py --keyword "拍立得 mini12" --keyword "Labubu" --platforms taobao,xianyu --lang zh
```

**Instax mini 12 (拍立得 mini12).** Xianyu returned 9 listings. Only 2 were the camera (¥500 and ¥560). The rest: 2 iPhone 12 minis, 3 albums and photo cards from a K-pop release also called "mini12", and 2 camera rentals. The raw median across all 9 was ¥56. On Taobao, 7 of 10 results were the newer mini 13, mostly ¥659, the cheapest an overseas-version listing at ¥578. So a used mini 12 cost less than ¥80 under a new mini 13.

**Labubu.** Both lists mixed single blind boxes, sealed sets of six (¥630 on Xianyu) and loose parts (a ¥14.90 spare head), so their medians (¥90.71 on Taobao, ¥112 on Xianyu) compare different things. You'd filter by series name and "整端" (sealed set) before comparing.

## What to filter

- **Other products that share the keyword.** Model numbers like "mini12" match phones and albums.
- **Rentals and services**: titles with 租 (rent) or 出租.
- **Bundles and parts**: 整端 (sealed set), 头 (head), 配件 (accessory).
- **Wanted ads**: titles starting with 收 (buying).

A keyword filter on the title is usually enough; for anything that's left, an AI model can sort listings into "the product", "an accessory" and "unrelated" from the title alone.

New accounts usually get $0.20 of free credit, enough for this comparison several times.

## Endpoints used

- [Xianyu listing search](https://okdata.online/apis/xianyu/products/search/) `xianyu.products.search`: $0.035 per call · about 10 products per page
- [Taobao product search](https://okdata.online/apis/taobao/products/search/) `taobao.products.search`: $0.075 per call · about 10 products per page
- [Xianyu listing details](https://okdata.online/apis/xianyu/products/get/) `xianyu.products.get`: $0.035 per call

## More about Xianyu (Goofish)

- [Xianyu (Goofish) API](https://okdata.online/apis/xianyu/)
- [How can I monitor Taobao and Xianyu prices for a product every week from outside China?](https://okdata.online/answers/xianyu-taobao-resale-price-monitor/)
- [How can I compare 1688 wholesale, Taobao retail and Xianyu resale prices for one product from outside China?](https://okdata.online/answers/china-price-levels-1688-taobao-xianyu/)
- [How can a brand outside China see what its products sell for on Taobao, 1688, Douyin Shop and Xianyu?](https://okdata.online/answers/brand-price-check-china-marketplaces/)
- [How do I search Xianyu listings by keyword and export them?](https://okdata.online/answers/xianyu-search-export/)
- [How can I see how many units a Taobao or Tmall product sold in the last 30 days?](https://okdata.online/answers/taobao-product-sales-last-30-days/)
- [Product detail API](https://okdata.online/roles/products-get/)
- [Product search API](https://okdata.online/roles/products-search/)
- [Xianyu trending searches: today’s list](https://okdata.online/tools/hot-search/xianyu/)

## Sources

Where people asked this (read 2026-12-06): 

- https://okdata.online/answers/xianyu-search-export/

Updated 2026-12-06
