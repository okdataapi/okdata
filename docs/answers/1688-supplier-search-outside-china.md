Canonical page: https://okdata.online/answers/1688-supplier-search-outside-china/

# How can a seller outside China search 1688 for suppliers and factory prices from an AI agent or a script?

> Search 1688 offers, wholesale prices in yuan, minimum orders and suppliers from a script or AI agent abroad with no 1688 login, then compare with AliExpress in US dollars.

**Short answer: **Call 1688 through an API instead of the website: okdata returns public 1688 offers to callers in any country, with no 1688 account. A keyword search costs $0.035 for 20 offers with wholesale price in yuan, minimum order and supplier; the same search on AliExpress costs $0.022, priced in US dollars. Searching 3 keywords on 1688, opening 20 offers and reading reviews for 5 of them comes to $1.155.

A Shopify seller in Texas wants to add a hand-crank coffee grinder. Before she orders samples she wants three answers: what Chinese suppliers charge wholesale, which of them are factories rather than traders, and what the same grinder sells for on AliExpress. The obvious shortcut is to tell an AI agent to browse 1688, and it often stops at the door: the browser tool in at least one widely used coding agent has refused 1688.com and aliexpress.com under a site-safety policy, read-only research included. Users reported it in June 2026, and again for 1688 in October. An API call skips the browser. The script or agent asks for the data, okdata reads the public 1688 and AliExpress pages, and the same JSON comes back wherever it runs.

## Six endpoints that cover sourcing research

- [1688 product search](/apis/alibaba_1688/products/search/): offers for a keyword, in 1688's order or by sales or price, with an optional price range in yuan. Each offer has its title, price, currency, units sold and the supplier's name and member ID, and under `ext` the minimum order, repurchase rate, whether the supplier is marked as a factory, its years on 1688 and its location.
- [1688 product details](/apis/alibaba_1688/products/get/): one offer by ID, with its price range and tiered wholesale prices, minimum order, units sold this year, variants with stock, shipping fee and ship-from location, images and video. Most of these sit under `ext`, which product endpoints return by default (`view=full`).
- [1688 product reviews](/apis/alibaba_1688/products/reviews/list/): buyers' stars, text, date and the variant they bought, 10 a page, in 1688's order or newest first.
- [1688 supplier products](/apis/alibaba_1688/shops/products/list/): what one supplier sells, from the member ID in a search result (it starts with `b2b-`), with wholesale and dropshipping price, units sold, category and listing date.
- [AliExpress product search](/apis/aliexpress/products/search/): title, price in US dollars for the ship-to `country` you pass (US by default), units sold and star rating, in AliExpress's order or by sales or price.
- [AliExpress product reviews](/apis/aliexpress/products/reviews/list/): stars, text, date, the variant bought, photos and helpful votes, 20 a page. Reviews with text also carry an English translation in `translation`; star-only reviews have none.

## Chinese in, yuan out

- 1688 is not translated. Its titles, supplier names and reviews come back in Chinese, as they were written (only AliExpress reviews come with an English `translation`). Search with Chinese keywords (手摇咖啡磨豆机, not "manual coffee grinder") and let the model translate the query on the way in and the results on the way out.
- 1688 prices are in yuan (`currency: "CNY"`), and `price_min` and `price_max` take yuan too. AliExpress prices are in US dollars. Convert at the day's rate and add your own freight estimate before you put the two side by side.
- A search result carries one price per offer, the cheapest variant's. The per-unit price at each quantity break is only in product details.

## The job, priced

| Step | Calls | Cost |
|---|---|---|
| 3 Chinese keywords on 1688, one page each | 3 | $0.105 |
| Details of the 20 most promising offers | 20 | $0.70 |
| Reviews for 5 of them, 2 pages each | 10 | $0.35 |
| 1688 subtotal | 33 | $1.155 |
| The same 3 keywords in English on AliExpress | 3 | $0.066 |
| AliExpress reviews for 5 competing listings | 5 | $0.0125 |
| First catalog page of the 2 suppliers you shortlist | 2 | $0.07 |
| Whole job | 43 | $1.3035 |

Prices are in US dollars. The balance is prepaid by card, Alipay or WeChat Pay, and new accounts usually get $0.20 to try it.

## Code

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def call(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]

# 1688: Chinese keywords, prices in yuan. view=full (the default for products) puts minimum order and supplier details under ext.
offers = call("/v1/alibaba_1688/products/search", query="手摇咖啡磨豆机", sort="sales", view="full",
              fields="id,url,title,price,currency,sold,shop.id,shop.name,ext.min_order,ext.factory,ext.location")["items"]

# AliExpress: the same product in English, prices in US dollars for the ship-to country.
retail = call("/v1/aliexpress/products/search", query="manual coffee grinder", sort="sales", country="US",
              fields="id,url,title,price,currency,sold,rating")["items"]

for o in offers[:5]:
    x = o["ext"]
    print(o["price"], o["currency"], "MOQ", x["min_order"], "factory:", x["factory"], x["location"], o["url"])
for r in retail[:5]:
    print(r["price"], r["currency"], "sold", r["sold"], "stars", r["rating"], r["url"])
```

Feed both lists to your model with an instruction such as "translate the 1688 titles, convert yuan at the rate I give you, and flag the offers whose price leaves room under the AliExpress price". Pass `offers[0]["id"]` to product details for tiered prices, and `shop.id` to supplier products for the rest of that supplier's range.

## From Claude, Cursor or another agent

Add the okdata MCP server (https://api.okdata.online/mcp) with your key; setup for each client is on the [MCP page](/mcp/). Then ask in plain English:

- "Search 1688 for 手摇咖啡磨豆机 by sales, keep suppliers marked as factories, and list price in yuan, minimum order and city."
- "Search AliExpress for 'manual coffee grinder' shipping to the US and put the 5 best sellers next to those 1688 offers."

`find` and `describe` look up endpoints and prices, `read_more` returns the rest of a long answer, and `account` shows your balance; all four are free. `call` runs an endpoint and is billed like the HTTP API.

## Things that trip people up

- Each page is its own call. A call that reaches 1688 is billed even when the search finds nothing or the offer has been taken down. Calls refused before they reach it, for a bad parameter or a low balance, are free.
- Product endpoints answer in the full view unless you ask for less. With `view=standard` or `compact`, the minimum order, factory flag, tiered prices and shipping fields are left out.
- 1688 reviews come 10 at a time, so reading twice that many is two calls.
- AliExpress search results do not name the store, and AliExpress product details are paused for now. Compare from search results and reviews.
- This is research only. Nothing here messages a supplier, places an order or pays; that still happens on 1688 itself or through a sourcing agent.

## Other routes

1688 runs its own open platform for developers at open.1688.com. Its documentation is in Chinese, and one developer abroad called the account setup "not exactly straight forward". Logged-in browser tools and open-source scrapers work while a 1688 session stays logged in on your machine, and break when it expires or the page changes. Sourcing agents search, negotiate and ship for a fee, which suits the buying stage; an API fits the research before it, when you want a few hundred offers in a sheet. To turn buyer reviews into product decisions, see [mining competitors' reviews](/answers/product-review-mining/) and [product research](/solutions/product-research/).

## Endpoints used

- [1688 product search](https://okdata.online/apis/alibaba_1688/products/search/) `alibaba_1688.products.search`: $0.035 per call · about 20 products per page
- [1688 product details](https://okdata.online/apis/alibaba_1688/products/get/) `alibaba_1688.products.get`: $0.035 per call
- [1688 product reviews](https://okdata.online/apis/alibaba_1688/products/reviews/list/) `alibaba_1688.products.reviews.list`: $0.035 per call · about 10 reviews per page
- [1688 supplier products](https://okdata.online/apis/alibaba_1688/shops/products/list/) `alibaba_1688.shops.products.list`: $0.035 per call · about 20 products per page
- [AliExpress product search](https://okdata.online/apis/aliexpress/products/search/) `aliexpress.products.search`: $0.022 per call · about 20 products per page
- [AliExpress product reviews](https://okdata.online/apis/aliexpress/products/reviews/list/) `aliexpress.products.reviews.list`: $0.0025 per call · about 20 reviews per page

## More about 1688

- [1688 API](https://okdata.online/apis/alibaba_1688/)
- [How do I find the real best sellers on 1688 when every top result shows 100,000+ sold?](https://okdata.online/answers/1688-best-sellers-yearly-sales/)
- [How do I export every product from a 1688 supplier's shop, sorted by sales?](https://okdata.online/answers/1688-shop-all-products-export/)
- [How do I get a 1688 offer's tiered wholesale prices, minimum order and shipping fee through an API?](https://okdata.online/answers/1688-tiered-price-moq-shipping-fee/)
- [How much cheaper is 1688 than AliExpress for the same product, and how do I check it by API?](https://okdata.online/answers/aliexpress-vs-1688-price-gap/)
- [How can I compare 1688 wholesale, Taobao retail and Xianyu resale prices for one product from outside China?](https://okdata.online/answers/china-price-levels-1688-taobao-xianyu/)
- [Product detail API](https://okdata.online/roles/products-get/)
- [Product reviews API](https://okdata.online/roles/products-reviews-list/)
- [Product search API](https://okdata.online/roles/products-search/)
- [1688 trending searches: today’s list](https://okdata.online/tools/hot-search/1688/)

## Sources

Where people asked this (read 2026-11-17): 

- https://github.com/openai/codex/issues/30354
- https://github.com/openai/codex/issues/51945
- https://github.com/dako2/100_website_vibe_coding/issues/1
- https://github.com/mastertang/AlibabaApi/issues/1

Updated 2026-12-22
