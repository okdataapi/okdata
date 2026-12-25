Canonical page: https://okdata.online/answers/douyin-affiliate-high-commission-products/

# How do creators find Douyin affiliate products that pay well and actually sell?

> Sorting Douyin's affiliate marketplace by commission rate surfaces products nobody buys. Rank by commission per sale × monthly sales instead; check competition and shop score. Tested 24 Dec 2026.

**Short answer: **okdata's Douyin Shop product search returns a page of about 30 products from 精选联盟, Douyin's affiliate marketplace and the counterpart of TikTok Shop's affiliate product pool, for $0.095; with view=full each product carries its commission rate, commission per sale, monthly sales, how many creators already sell it and its shop score. Rank by commission per sale times monthly sales rather than by rate, then use the creator count to judge competition and the shop score as a floor.

If you have used TikTok Shop's affiliate center, 精选联盟 (Jingxuan Lianmeng) will look familiar: merchants list products with a commission, and creators add them to their showcase and earn on every sale. One category keyword returns hundreds of products. Sort them by commission rate and the top of the list is often goods that sell a few dozen units a month from low-scoring shops. A high rate is frequently the reason nobody else has picked them up. What a creator wants is three things at once: decent money per sale, real demand, and not so many creators on the product already that a new account can't get a look in.

## What one search returns

Call [Douyin Shop product search](/apis/douyin_shop/products/search/) with the category word in `query` and `view=full`. Each product has:

| Field | Meaning |
|---|---|
| `price` | price the buyer pays, in yuan (CNY) |
| `sold` | monthly sales; `ext.sold_label` is `month` |
| `ext.commission_rate` | commission rate, 0.15 = 15% |
| `ext.commission_per_sale` | commission per sale, in yuan |
| `ext.creators_selling` | creators currently promoting the product |
| `ext.shop_score` | the shop's score |
| `ext.category` | category path; the last entry is the leaf category |
| `ext.tags` | product labels such as 流量扶持 (traffic support), 商家投千川 (the merchant buys Qianchuan ads) or 高结算率 (high settlement rate) |

In our test on 24 December 2026, `commission_per_sale` equalled `price × commission_rate` to the cent for all 60 products, so you can sort on it directly.

## Tested on 24 December 2026: laundry pods and insulated cups

One page each at 17:34 and 17:35 Beijing time, 30 products per page:

| | Laundry pods (洗衣凝珠) | Insulated cups (保温杯) |
|---|---|---|
| In the searched category | 27 | 26 |
| Median price | about ¥9.9 | ¥16.8 |
| Commission rate | 5–40%, median 15% | 5–30%, median 9% |
| Paying only 5% | 7 | 12 |
| Median commission per sale | about ¥1.69 | ¥1.50 |
| Median monthly sales | about 1,678 | 8,895 |
| Median creators selling | about 85 | 470 |
| Shop score | 72–99, 4 below 80 | 73–90, 3 below 80 |

The two categories behave differently. Laundry pods pay higher rates on smaller volumes; cups mostly pay little, with 12 of 30 at 5%, yet their median monthly sales are more than five times higher. None of the 60 products paid less than 5%.

## Why the rate alone misleads

The two products at the top rate on the laundry-pod page, 40%, were:

- one with 28,038 monthly sales and 2,250 creators, whose leaf category is underwear detergent: the keyword pulled in a neighbouring product, not a laundry pod;
- one with 15 monthly sales, 6 creators and a shop score of 73.

Of the six products paying 25% or more, only two were laundry pods selling over a thousand a month, and one had sold nothing.

## Rank by commission per sale × monthly sales

Treat `commission_per_sale × sold` as roughly what the product pays out in commission each month. It is a ceiling, since monthly sales include the shop's own livestreams, search and other channels, but it is good enough for ranking: it pushes down both "high rate, no buyers" and "huge volume, a few cents a sale".

The top three on the cup page by that number (titles shortened):

| Product | Price | Rate | Per sale | Monthly sales | Rough monthly commission | Creators | Shop score |
|---|---|---|---|---|---|---|---|
| Large office water cup | ¥29.9 | 15% | ¥4.49 | 105,579 | about ¥474,000 | 4,881 | 87 |
| 316 steel tea-infuser cup | ¥16.8 | 15% | ¥2.52 | 91,553 | about ¥231,000 | 7,735 | 87 |
| Men's 316 two-way-lid cup | ¥29.9 | 16% | ¥4.78 | 25,566 | about ¥122,000 | 2,228 | 81 |

Divide by the creator count to see how crowded each one is: about ¥97 per creator for the first, about ¥30 for the second, where 7,735 creators share the pool. Fifth place, a 200 ml mini pocket cup, pays 30% or ¥5.04 a sale, sells 18,839 a month and has only 631 creators: about ¥150 each, though its shop score of 80 is right on the line. The average is crude, because top creators take most of the sales and a new account gets far less, so use it only to compare how crowded a few candidates are.

On the laundry-pod page the leader pays 30%, ¥4.77 a sale, with 8,876 monthly sales and 285 creators. The best seller, at 97,520 a month, pays 10% or ¥0.39 a sale and ranks only fourth.

## Shop score and tags

Drop low shop scores first. Seven of the 60 products scored below 80; 13 laundry-pod products and only 8 cups scored 85 or more.

`ext.tags` shows whether the merchant is buying traffic: 7 laundry-pod products carried 商家投千川 and 2 carried 自动投千川 (automatic Qianchuan ads), against 4 and 5 among the cups. 流量扶持 appeared on 19 cups and 7 laundry-pod products, and 6 cups were labelled 高结算率. These are labels the platform puts on products. Use them to break ties between close candidates, not as a promise of sales.

## What the search does not show

- **Only the public commission.** The rate in the results is the one every creator sees. Targeted rates a merchant sets for particular creators, and the Queqiao plan (鹊桥计划) rates that only invited creators can see, are not there; if you negotiate a better rate, your own dashboard is the record.
- **Only products in 精选联盟.** Products not opened to creators are outside the search.
- **Monthly sales count every channel,** including the shop's own livestreams and search orders, not just creator sales.
- **Keywords drift.** Three of the 30 laundry-pod results were not pods, and four of the 30 cup results were flasks, glasses or straw cups. Filter on the last entry of `ext.category`.
- **About 30 products a page.** To cover a category, search a few related words (laundry pods, scent beads, laundry liquid) one page each and de-duplicate by product `id`.

## Cost

| What | Calls | Cost |
|---|---|---|
| One page for one category word (about 30 products) | 1 | $0.095 |
| Five related words, one page each, merged into one shortlist | 5 | $0.475 |
| 20 category words every week to watch rates and sales move | 20 | $1.90 |

## Related

- The seller's view of other shops' prices, sales and reviews: [How do I get Douyin Shop product and review data?](/answers/douyin-shop-products-reviews/)
- Once you have candidates, read what buyers say: [How do I mine competitors' product reviews to find what buyers complain about?](/answers/product-review-mining/)
- Live rooms and the streamers who sell: [How do I get Douyin live room data: viewers, products and top streamers?](/answers/douyin-live-room-data/)

## Endpoints used

- [Douyin Shop product search](https://okdata.online/apis/douyin_shop/products/search/) `douyin_shop.products.search`: $0.095 per call · about 30 products per page

## More about Douyin Shop

- [Douyin Shop API](https://okdata.online/apis/douyin_shop/)
- [How can a brand outside China see what its products sell for on Taobao, 1688, Douyin Shop and Xianyu?](https://okdata.online/answers/brand-price-check-china-marketplaces/)
- [How do I get Douyin Shop product and review data?](https://okdata.online/answers/douyin-shop-products-reviews/)
- [Product search API](https://okdata.online/roles/products-search/)

## Sources

- [How to join Douyin 精选联盟 as a merchant (general plans are visible to every creator; Queqiao plan rates only to invited creators)](https://www.amz123.com/ask/3lEGsIdo) (read 2026-12-24)

Where people asked this (read 2026-12-24): 

- https://www.amz123.com/ask/3lEGsIdo

Updated 2026-12-24
