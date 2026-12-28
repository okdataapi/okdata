Canonical page: https://okdata.online/answers/jd-brand-price-check/

# How can a brand outside China see who sells its products on JD.com, and at what price?

> Search JD.com for your model number from any country: every listing's price, review count and shop, so you can tell JD's own stores from resellers, cross-border shops and look-alikes.

**Short answer: **Search JD.com for your brand and model number through okdata's JD.com product search (/v1/jd/products/search): every result comes back with its price, review count and shop, from any country and with no JD account. A page of 48 results costs $0.06, and sorting the listings by shop separates JD's own stores from resellers, cross-border shops, look-alike listings that borrow your model number, and accessories.

A lot of shoppers in China buy branded electronics, appliances, toys and baby products on JD.com. For a brand outside China that raises the same questions every week. What does JD's own store charge? Which other shops sell the product, and do they undercut that price? Are imported or second-hand units around? Are there listings that use your name and model number for something else?

All of it is public on JD, but reading it by hand means typing each model number into the search box and paging through results in Chinese. Reading the same search through one API gets the whole page back as JSON, ready for a sheet or an AI assistant.

## What to call

| Step | Endpoint | Price |
|---|---|---|
| Search by brand and model number, 48 results a page | [JD.com product search](/apis/jd/products/search/) | $0.06 |
| Read one listing's variants (SKUs), their prices and stock | [product details](/apis/jd/products/get/) | $0.15 |
| See everything one shop sells | [shop products](/apis/jd/shops/products/list/) | $0.075 |

Each search result has the listing ID and link, title, price in yuan, JD's review count and the shop's name and ID.

## What a real run looks like

On 19 December 2026 we searched JD.com for "乐高 42224", a LEGO Technic Porsche 911 GT3 R set that JD also sells through its own store. Two pages for it, plus one page for an older set below, took three search calls and cost $0.18. The two pages held 96 results; after removing repeats, 39 listings had 42224 in the title, from 22 shops.

| Who listed it | Listings | Price (yuan) |
|---|---|---|
| JD's own LEGO store (self-operated) | 1 | 1,069 |
| JD's own cross-border store, imported stock | 1 | 855 |
| JD's own second-hand outlet, "95% new" | 1 | 769 |
| Other JD shops | 9 | 789 to 1,009 |
| Cross-border shops | 3 | 1,122 to 2,366.70 |
| Look-alike listings | 5 | 180 to 613.70 |
| Display cases and frames "for 42224" | 19 | 44.50 to 339 |

What a brand team would take from it:

- **All nine other shops were under JD's own price.** They asked 789 to 1,009 yuan, median 977.92, against 1,069 in JD's own store, which shows 50,000+ reviews.
- **JD's own import was cheaper.** JD's cross-border store sold the set for 855 yuan, 20% under JD's domestic price, with 20,000+ reviews. Cross-border shops went the other way, up to 2.2 times JD's price.
- **More than half the listings were not the set.** Five look-alikes put the brand name and the set number in their titles at 180 to 613.70 yuan, and four of those titles also carry another brand's name. Nineteen more were display cases and frames.

An older set looks different. For 42115, a Lamborghini set from 2020, 16 of the 48 results came from LEGO's stores on JD (JD's self-operated LEGO store and LEGO's official stores), and all 16 were other sets. The 23 listings that did have 42115 came from 11 other shops: 19 at 2,369 to 4,188 yuan, six of them offering to build the set before shipping, and four at 125.54 to 356 yuan with the name and set number in the title. Three of those four also carry another product number, 81996.

## Things to know before you build a sheet

- JD fills the page with related items. On the 42115 search, 25 of 48 results did not mention the set, so keep only titles that contain your model number.
- Results repeat. Nine of the second page's 48 results were already on the first, so deduplicate by listing ID.
- Review counts are JD's rounded figures: 50,000+ comes back as 50000.
- Some cross-border listings put several set numbers in one title, so the price shown may belong to another variant. [Product details](/apis/jd/products/get/) lists each variant with its own price.

## A weekly JD sheet for one brand

1. Search your brand plus each model number, two pages each.
2. Keep listing ID, title, price, review count and shop; deduplicate by ID and store every run.
3. Sort shops into JD's own stores, your official store, other shops, cross-border shops and the rest, and flag prices under your authorised price.
4. For a flagged shop, pull its full range with [shop products](/apis/jd/shops/products/list/) and hand the rows to your AI assistant to translate and summarise.

Ten model numbers, two pages each, once a week comes to $4.80 a month. For Taobao, 1688, Douyin Shop and Xianyu, the same approach is in [how a brand outside China checks its prices on Chinese marketplaces](/answers/brand-price-check-china-marketplaces/). The calls also work from Claude, Cursor or any MCP client through the [okdata MCP server](/mcp/), so you can ask: "Who sells set 42224 on JD this week, and who is under 1,069 yuan?"

New accounts usually get $0.20 of trial credit to try it.

## Endpoints used

- [JD.com product search](https://okdata.online/apis/jd/products/search/) `jd.products.search`: $0.06 per call · about 48 products per page
- [JD.com product details](https://okdata.online/apis/jd/products/get/) `jd.products.get`: $0.15 per call
- [JD.com shop products](https://okdata.online/apis/jd/shops/products/list/) `jd.shops.products.list`: $0.075 per call · about 24 products per page

## More about JD.com

- [JD.com API](https://okdata.online/apis/jd/)
- [Product detail API](https://okdata.online/roles/products-get/)
- [Product search API](https://okdata.online/roles/products-search/)
- [JD.com trending searches: today’s list](https://okdata.online/tools/hot-search/jd/)

## Sources

Where people asked this (read 2026-12-19): 

- https://search.jd.com/Search?keyword=%E4%B9%90%E9%AB%98%2042224
- https://okdata.online/apis/jd/products/search/

Updated 2026-12-19
