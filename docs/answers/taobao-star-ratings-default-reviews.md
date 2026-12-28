Canonical page: https://okdata.online/answers/taobao-star-ratings-default-reviews/

# Can I trust Taobao star ratings when I source a product from China?

> Most Taobao reviews on a best-seller can be auto-filled five-star text. How to strip them out from abroad and read the written reviews that remain, with a real run.

**Short answer: **Not on their own. When a Taobao buyer leaves no words, the platform fills in a default five-star review, so a 4.9-star average can rest mostly on reviews nobody wrote. In a December 2026 run on three best-selling electric blankets, 75 of 119 recent reviews were that default text. Pull the reviews through okdata from any country, drop the default ones and read what is left: $0.15 gets about 40 recent reviews of one product.

You found a product on Taobao or Tmall that you might import, private-label or sell against. It shows thousands of sales and close to five stars. Before you order samples, the useful question is how much of that rating is real feedback.

## Why the stars run high

When a Taobao buyer confirms receipt and doesn't write a review, the platform posts one for them: 该用户觉得商品非常好，给出5星好评 ("this user found the product very good and gave five stars"), or 该用户觉得商品还不错 ("this user found the product fairly good") with four stars. These count in the star average like any other review. Some sellers also offer cash back for a good review, which pushes the written ones up too.

So the average tells you little. What you want is the share of reviews with real text, and what that text says.

## What a real run showed

On 3 December 2026 we searched Taobao for 电热毯 (electric blanket) and pulled the two newest pages of reviews for three best-sellers with the open-source [review-pain-points](https://github.com/okdataapi/review-pain-points) script: one search plus six review pages, $0.301 in all.

| Listing | Reviews | With written text | Average stars |
|---|---|---|---|
| Rainbow (彩虹) flagship store blanket | 39 | 7 | 4.92 |
| AUX graphene blanket | 40 | 24 | 4.88 |
| 51.9-yuan unbranded blanket | 40 | 12 | 4.88 |

75 of the 119 reviews were default text: 68 five-star and 7 four-star. On the best-known brand, only 7 of 39 buyers wrote anything.

The written reviews held the signal. The only one-star review, on the graphene blanket, said it was an ordinary blanket with no graphene marking on the label, thinner than a normal one, and that the seller still offered 20 yuan back for a good review. A five-star review of the cheap one said the cord was a bit short. Neither shows up in a 4.88 average.

## How to check a product from abroad

1. **Get the product ID.** It is the number after `id=` in an `item.taobao.com` or `detail.tmall.com` link. To find candidates by keyword, use [Taobao product search](/apis/taobao/products/search/) ($0.075 a page); it takes Chinese keywords and returns price, a sales band and the shop.
2. **Pull the newest reviews.** [Taobao product reviews](/apis/taobao/products/reviews/list/) returns about 20 a page with `rating`, `text`, `published_at` and the variant bought, $0.075 a page. No Chinese account or phone number is needed.
3. **Drop the default text** and anything that is only 好评 ("good") or 可以 ("OK").
4. **Read what is left,** low stars first, then the "but" sentences hiding in five-star reviews. The script does steps 2 to 4 and writes a Markdown report and a CSV; set an OpenAI-compatible model and it adds a short summary on top.

Checking five candidate products at two pages each costs $0.75. The same calls work from Claude or Cursor through the [okdata MCP server](/mcp/), so you can ask: "Pull the last 40 reviews of Taobao item 842654152684, drop the default ones and translate the complaints."

## Limits

- Two pages are the newest 40 or so reviews, not a sample of all of them. Pull more pages for a steady product.
- The share of default reviews varies by category and season; treat the 75 of 119 above as one data point.
- A low written-review count isn't a red flag by itself. It tells you how little the star average is built on.

New accounts usually get $0.20 of free credit to try it.

## Endpoints used

- [Taobao product search](https://okdata.online/apis/taobao/products/search/) `taobao.products.search`: $0.075 per call · about 10 products per page
- [Taobao product reviews](https://okdata.online/apis/taobao/products/reviews/list/) `taobao.products.reviews.list`: $0.075 per call · about 20 reviews per page
- [Taobao product details](https://okdata.online/apis/taobao/products/get/) `taobao.products.get`: $0.06 per call

## More about Taobao & Tmall

- [Taobao & Tmall API](https://okdata.online/apis/taobao/)
- [Is there a cheap, pay-per-call Taobao product search API?](https://okdata.online/answers/taobao-product-search-api-cheap/)
- [How can a brand outside China see what its products sell for on Taobao, 1688, Douyin Shop and Xianyu?](https://okdata.online/answers/brand-price-check-china-marketplaces/)
- [How do I export Taobao and Tmall product reviews for analysis?](https://okdata.online/answers/taobao-tmall-reviews-export/)
- [How can I see how many units a Taobao or Tmall product sold in the last 30 days?](https://okdata.online/answers/taobao-product-sales-last-30-days/)
- [How do I compare second-hand prices on Xianyu with new prices on Taobao?](https://okdata.online/answers/xianyu-used-vs-taobao-new-price/)
- [Product detail API](https://okdata.online/roles/products-get/)
- [Product reviews API](https://okdata.online/roles/products-reviews-list/)
- [Product search API](https://okdata.online/roles/products-search/)
- [Taobao trending searches: today’s list](https://okdata.online/tools/hot-search/taobao/)

## Sources

Where people asked this (read 2026-12-03): 

- https://github.com/okdataapi/review-pain-points

Updated 2026-12-03
