Canonical page: https://okdata.online/answers/taobao-product-sales-last-30-days/

# How can I see how many units a Taobao or Tmall product sold in the last 30 days?

> Taobao's search list rounds sales into labels like 10,000+, so the top listings look tied. Read any Taobao or Tmall listing's units sold in the last 30 days by ID, with no Taobao account.

**Short answer: **Read each listing by ID with okdata's Taobao product sales endpoint: it returns the units paid for in the last 30 days for any Taobao or Tmall product, to callers in any country and with no Taobao account, for $0.06 a product. The search list only shows a rounded buyer count such as 1万+ (10,000 or more), so one search sorted by sales plus the exact figure for its top five listings costs $0.375.

A homeware brand in Europe wants to know whether its insulated cups are catching up with the best sellers on Tmall. A cross-border seller is choosing which of five Taobao products to stock. Both want one number per listing: how many units it sold last month.

Taobao's search list does not give that number. Sorted by sales, each result carries the past month's buyer count rounded down to a label, 1万+ (10,000 or more) or 1000+, so on a popular keyword the top listings can look tied. The [product sales](/apis/taobao/products/sales/get/) endpoint returns the count itself: units paid for in the last 30 days, one listing ID per call.

## Which endpoint answers what

| You want | Endpoint | What comes back | Price |
|---|---|---|---|
| The best-selling listings for a keyword | [product search](/apis/taobao/products/search/) | About 10 listings a page, by sales: title, price, shop, ship-from city and the rounded buyer label | $0.075 |
| Units sold in the last 30 days | [product sales](/apis/taobao/products/sales/get/) | One number per listing | $0.06 |
| Variants with their prices and stock | [product details](/apis/taobao/products/get/) | Every SKU's price and stock, item properties, the shop | $0.06 |
| Everything a rival shop sells | [shop products](/apis/taobao/shops/products/list/) | About 60 products a page, with price and buyers in the last 30 days | $0.075 |

Search finds the IDs. The sales endpoint turns each ID into a number you can sort, chart and compare week by week.

## What a real run looks like

On 16 December 2026 we searched Taobao for 保温杯 (insulated cup), sorted by sales. All 10 listings on the first page came from Tmall shops. Six were labelled 1万+ and four 1000+, so on the search page alone the top six were level. We then read the 30-day sales of two of the six:

| Listing | Search rank | Price shown | Search label | Units paid for, last 30 days |
|---|---|---|---|---|
| Pingu-licensed travel cup | 1 | 154 yuan | 1万+ | 43,658 |
| Large 316 stainless steel tea flask | 6 | 39.90 yuan | 1万+ | 15,641 |

One search and two lookups cost $0.195. What the two numbers show:

- **The label is a floor, not an estimate.** Both listings said 1万+, and the first sold 2.8 times as many units as the second. A sheet built from labels would have put them level.
- **The cheaper cup was not the bigger seller.** The licensed cup cost nearly four times as much and sold nearly three times as many. Picking by price would have picked the smaller seller.
- **Buyers and units are different counts.** The label counts people who paid and the endpoint counts units, so a shopper who buys a pair is one in the first and two in the second. Compare listings on the same measure.

## Re-rank a search page by 30-day sales

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def call(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]

listings = call("/v1/taobao/products/search", query="保温杯", sort="sales",
                fields="id,title,price,sold,shop.name")["items"][:5]

rows = []
for item in listings:
    sales = call("/v1/taobao/products/sales/get", id=item["id"])["item"]
    rows.append((sales["sold_30d"] or 0, item["sold"], item["price"], item["title"], item["shop"]["name"]))

for sold_30d, label, price, title, shop in sorted(rows, reverse=True):
    print(f"{sold_30d:>8,}  list says {label}+  ¥{price}  {title[:30]}  {shop}")
```

## A weekly sheet for one category

1. Search your category and your brand name by sales, and keep the top 10 to 20 listing IDs.
2. Read each ID's 30-day sales once a week and store it with the date.
3. Treat every reading as a rolling 30-day total. For month-on-month change, compare readings four weeks apart; for the trend, chart the weekly readings. Subtracting two readings a week apart does not give that week's sales.
4. When a new listing enters your top 10, read its [details](/apis/taobao/products/get/) for its variants and what each one costs.

Twenty listings a week plus one search a week comes to $5.10 a month. The same problem on 1688, where the list stops at 100,000+, is covered in [finding the real best sellers on 1688](/answers/1688-best-sellers-yearly-sales/), and prices across Taobao, 1688, Douyin Shop and Xianyu are compared in [this answer](/answers/brand-price-check-china-marketplaces/).

## From Claude, Cursor or another agent

Add the okdata MCP server (https://api.okdata.online/mcp) with your key; setup for each client is on the [MCP page](/mcp/). Then ask: "Search Taobao for 保温杯 by sales, read the 30-day sales of the top five listings and rank them with shop and price."

New accounts usually get $0.20 of trial credit to try it.

## Endpoints used

- [Taobao product sales](https://okdata.online/apis/taobao/products/sales/get/) `taobao.products.sales.get`: $0.06 per call
- [Taobao product search](https://okdata.online/apis/taobao/products/search/) `taobao.products.search`: $0.075 per call · about 10 products per page
- [Taobao product details](https://okdata.online/apis/taobao/products/get/) `taobao.products.get`: $0.06 per call
- [Taobao shop products](https://okdata.online/apis/taobao/shops/products/list/) `taobao.shops.products.list`: $0.075 per call · about 60 products per page

## More about Taobao & Tmall

- [Taobao & Tmall API](https://okdata.online/apis/taobao/)
- [Can I trust Taobao star ratings when I source a product from China?](https://okdata.online/answers/taobao-star-ratings-default-reviews/)
- [Is there a cheap, pay-per-call Taobao product search API?](https://okdata.online/answers/taobao-product-search-api-cheap/)
- [How can a brand outside China see what its products sell for on Taobao, 1688, Douyin Shop and Xianyu?](https://okdata.online/answers/brand-price-check-china-marketplaces/)
- [How do I export Taobao and Tmall product reviews for analysis?](https://okdata.online/answers/taobao-tmall-reviews-export/)
- [How do I compare second-hand prices on Xianyu with new prices on Taobao?](https://okdata.online/answers/xianyu-used-vs-taobao-new-price/)
- [Product detail API](https://okdata.online/roles/products-get/)
- [Product search API](https://okdata.online/roles/products-search/)
- [Taobao trending searches: today’s list](https://okdata.online/tools/hot-search/taobao/)

## Sources

Where people asked this (read 2026-12-16): 

- https://github.com/tmliang/Taobao_Spider/issues/2

Updated 2026-12-16
