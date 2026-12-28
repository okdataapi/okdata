Canonical page: https://okdata.online/answers/china-price-levels-1688-taobao-xianyu/

# How can I compare 1688 wholesale, Taobao retail and Xianyu resale prices for one product from outside China?

> Search 1688, Taobao and Xianyu with one keyword from any country, with no Chinese account, and put factory, retail and resale prices side by side to read the margin.

**Short answer: **Search the same Chinese keyword on 1688, Taobao and Xianyu through okdata: it works from any country with no Chinese account or phone number. One product on all three costs $0.145 and returns the first page of listings from each with price and shop, so you see the factory price and minimum order, the retail price Chinese shoppers pay, and what the same item resells for second-hand.

You import from China into the US, Mexico, Korea or Europe, and you are weighing one product. Before you order, you want three numbers: what the factory charges on 1688, what Chinese shoppers pay for it on Taobao and Tmall, and what it fetches second-hand or as clearance on Xianyu. The gap between the first two tells you how much room the market already gives resellers. Xianyu tells you where the price floor is once the product stops being new.

All three are public, but each sits behind its own Chinese app, and Xianyu barely works outside China. okdata reads them for you: one keyword per platform, listings back as JSON, from any country.

## The easy route: ask your AI assistant

Add one MCP URL, `https://api.okdata.online/mcp`, as a connector in Claude, ChatGPT or Cursor (setup on the [MCP page](/mcp/)). Then ask in plain words:

> "Search 1688, Taobao and Xianyu for 手持小风扇 (handheld fan). Give me the lowest, median and highest price on each, the typical 1688 minimum order, and how many times the Taobao median is over the 1688 median."

The assistant picks the three search endpoints, runs them and builds the table. Searching in Chinese gives far better matches than English on all three.

## The three price levels

| Level | Platform | What you read | Endpoint | Price per call |
|---|---|---|---|---|
| Factory / wholesale | 1688 | Unit price in yuan, minimum order, supplier and region | [product search](/apis/alibaba_1688/products/search/) | $0.035 |
| Retail | Taobao and Tmall | What shoppers pay, units sold, Tmall flagship vs small shops | [product search](/apis/taobao/products/search/) | $0.075 |
| Resale / clearance | Xianyu | Used, "brand new unopened" and leftover stock | [product search](/apis/xianyu/products/search/) | $0.035 |

One page returns about 20 offers on 1688 and 10 listings each on Taobao and Xianyu. For tiered 1688 prices on one offer, read it with [product detail](/apis/alibaba_1688/products/get/).

## A short Python script

```python
import os, statistics, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def search(path, query, **params):
    body = requests.get(API + path, headers=H, params={"query": query, **params}, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]["items"]

def prices(items):
    out = []
    for it in items:
        try:
            out.append(float(it["price"]))
        except (KeyError, TypeError, ValueError):
            pass
    return sorted(out)

query = "手持小风扇"  # handheld fan
levels = {
    "1688 wholesale": search("/v1/alibaba_1688/products/search", query, sort="sales"),
    "Taobao retail": search("/v1/taobao/products/search", query, sort="sales"),
    "Xianyu resale": search("/v1/xianyu/products/search", query),
}

print(f"{'level':<16}{'n':>4}{'low':>9}{'median':>9}{'high':>9}  (yuan)")
medians = {}
for name, items in levels.items():
    p = prices(items)
    if not p:
        print(f"{name:<16}   0  no priced listings")
        continue
    medians[name] = statistics.median(p)
    print(f"{name:<16}{len(p):>4}{p[0]:>9.2f}{medians[name]:>9.2f}{p[-1]:>9.2f}")

if {"1688 wholesale", "Taobao retail"} <= medians.keys():
    print("Retail / wholesale:", round(medians["Taobao retail"] / medians["1688 wholesale"], 1), "x")
```

Set `OKDATA_API_KEY` to your key and run it. Swap the query for your product's Chinese name or a model number.

## Reading the spread

- **Retail over wholesale.** A Taobao median several times the 1688 median means Chinese resellers already live on that gap. If your landed cost (1688 price plus agent, freight and duty) still sits well under your home market price, the product has room.
- **Xianyu near Taobao.** "Brand new" resale close to retail suggests steady demand and little dumped stock. Xianyu far below 1688 often means a fading product, overstock, or copies.
- **Compare like with like.** One keyword can mix product types: single pieces on Taobao, bulk lots on 1688. Filter titles, or search a model number. 1688 prices also depend on order size; check the minimum order before you trust the number.

For the 1688 side alone, with suppliers and minimum orders, see [searching 1688 from outside China](/answers/1688-supplier-search-outside-china/). To track your own brand's prices across Chinese marketplaces each week, see [brand price check](/answers/brand-price-check-china-marketplaces/). To pull and export many Xianyu listings, see [Xianyu search and export](/answers/xianyu-search-export/).

## What a real job costs

Pay per call, no subscription; every endpoint has its own price.

| Job | Calls | Cost |
|---|---|---|
| One product, three platforms, first page | 3 | $0.145 |
| 20 products, three platforms, first page | 60 | $2.90 |
| 20 products, two pages each, plus detail on the best 1688 offer | 140 | $6.50 |

New accounts usually get $0.20 of trial credit, enough to check a shortlist before you order samples.

## Endpoints used

- [1688 product search](https://okdata.online/apis/alibaba_1688/products/search/) `alibaba_1688.products.search`: $0.035 per call · about 20 products per page
- [Taobao product search](https://okdata.online/apis/taobao/products/search/) `taobao.products.search`: $0.075 per call · about 10 products per page
- [Xianyu listing search](https://okdata.online/apis/xianyu/products/search/) `xianyu.products.search`: $0.035 per call · about 10 products per page
- [1688 product details](https://okdata.online/apis/alibaba_1688/products/get/) `alibaba_1688.products.get`: $0.035 per call

## More about 1688

- [1688 API](https://okdata.online/apis/alibaba_1688/)
- [How can a brand outside China see what its products sell for on Taobao, 1688, Douyin Shop and Xianyu?](https://okdata.online/answers/brand-price-check-china-marketplaces/)
- [How can a seller outside China search 1688 for suppliers and factory prices from an AI agent or a script?](https://okdata.online/answers/1688-supplier-search-outside-china/)
- [How do I find the real best sellers on 1688 when every top result shows 100,000+ sold?](https://okdata.online/answers/1688-best-sellers-yearly-sales/)
- [How do I compare second-hand prices on Xianyu with new prices on Taobao?](https://okdata.online/answers/xianyu-used-vs-taobao-new-price/)
- [How do I get a 1688 offer's tiered wholesale prices, minimum order and shipping fee through an API?](https://okdata.online/answers/1688-tiered-price-moq-shipping-fee/)
- [Product detail API](https://okdata.online/roles/products-get/)
- [Product search API](https://okdata.online/roles/products-search/)
- [1688 trending searches: today’s list](https://okdata.online/tools/hot-search/1688/)

## Sources

Where people asked this (read 2026-12-04): 

- https://community.shopify.com/t/are-there-services-to-purchase-from-1688-instead-of-aliexpress/50396
- https://community.shopify.com/t/can-you-achieve-dropshipping-with-1688/19950

Updated 2026-12-04
