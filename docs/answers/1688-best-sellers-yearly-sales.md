Canonical page: https://okdata.online/answers/1688-best-sellers-yearly-sales/

# How do I find the real best sellers on 1688 when every top result shows 100,000+ sold?

> 1688's search list rounds units sold and stops at 100,000, so the top offers look tied. Read each offer's units sold this year by ID and re-rank. Two real runs from December 2026, with code and cost.

**Short answer: **Search 1688 by sales with okdata, then read the top offers one by one with 1688 product details: the search list carries a rounded units-sold figure that stops at 100,000, while the details carry the offer's units sold this year, and that is the number that separates the real best seller from the rest. One search page plus ten detail reads costs $0.385, from any country and with no 1688 login.

An Amazon or TikTok Shop seller researching products on 1688 usually starts the same way: type the product in Chinese, sort by sales, look at the top of the list. On a popular keyword the list cannot tell the top offers apart. The units-sold figure in search results is rounded and stops at 100,000, so the first page reads "100,000+" all the way down.

The offer itself has the better number: units sold this year. Opening twenty offer pages by hand is slow, but through an API it is one call per offer, and a script or an AI assistant can re-rank the list in seconds.

## What the list shows and what the details show

| | [1688 product search](/apis/alibaba_1688/products/search/) | [1688 product details](/apis/alibaba_1688/products/get/) |
|---|---|---|
| Units sold | Rounded, stops at 100,000 | Units sold this year, unrounded |
| Price | The list price, usually the cheapest tier | Price range and tiered wholesale prices |
| Also | Title, supplier, link | Minimum order, variants with stock, shipping fee, ship-from location, images |
| Price per call | $0.035 a page of about 20 | $0.035 an offer |

## Two real runs

On the morning of 14 December 2026 (Beijing time) we searched two keywords sorted by sales and read the top offers by ID.

**手机支架 (phone holder).** All 20 offers on the first page showed 100,000+. Reading the first seven took one search and seven detail calls, $0.28, and gave yearly sales from 1.48 to 4.60 million:

| Search rank | What it is | Units sold this year |
|---|---|---|
| 1 | Magnetic car mount | 4,600,146 |
| 2 | Magnetic plate for MagSafe mounts | 2,523,463 |
| 3 | Wall-mounted charging holder | 2,396,328 |
| 4 | Same title as rank 3, another supplier | 1,887,937 |
| 5 | Steel plate for magnetic mounts | 1,597,326 |
| 6 | Silicone suction-cup pad | 1,505,246 |
| 7 | Steel plate for magnetic mounts | 1,483,135 |

Only seven of the 20 were holders or stands. Nine were the thin metal plates that make a phone stick to a magnetic mount, and four were suction-cup pads. A broad keyword sorted by sales pulls in cheap parts, so filter titles before you rank.

**平安果包装盒 (Christmas Eve apple gift boxes, a seasonal item in China).** One search and ten detail reads, $0.385. The first five all showed 100,000+, yet their yearly sales ran from 120,659 to 1,472,633, a 12-fold spread. The top offer alone outsold numbers 2 to 10 combined (1,104,846). The first two had word-for-word identical titles and the same 0.23-yuan price, one from a supplier in Yiwu and one in Baigou, Hebei: 1,472,633 units against 221,487. On the search page they look the same.

## Re-rank a search page by yearly sales

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def call(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]

offers = call("/v1/alibaba_1688/products/search", query="手机支架", sort="sales",
              fields="id,title,price,sold,shop.name")["items"]

# Drop parts first (引磁 = magnetic plate, 吸盘 = suction cup), then read each offer's yearly sales.
keep = [o for o in offers if "引磁" not in o["title"] and "吸盘" not in o["title"]][:10]
rows = []
for o in keep:
    item = call("/v1/alibaba_1688/products/get", id=o["id"])["item"]
    rows.append((item["sold"], item["price"], item["title"], item["shop"]["name"], item["url"]))

for sold, price, title, shop, url in sorted(rows, reverse=True):
    print(f"{sold:>10,}  ¥{price}  {title[:30]}  {shop}  {url}")
```

## Three things to check before you trust the ranking

- **Same title, different sales.** Identical titles are common on 1688, and sales belong to each offer, not to the product. To see who else sells the same item, run [image search](/apis/alibaba_1688/products/search_by_image/) on the offer's picture; to see what else a supplier sells, use [supplier products](/apis/alibaba_1688/shops/products/list/).
- **Quote prices from the details.** The list price is usually the cheapest tier and sometimes a different variant. The wall holder above was 0.02 yuan in the list and 0.20 yuan on the offer. Tiered prices and the minimum order are covered in [this answer](/answers/1688-tiered-price-moq-shipping-fee/).
- **The sales order is 1688's own.** It does not simply follow the rounded figure: in the gift-box run, an offer showing 92,000 sat at 13th, below offers showing 70,000 and 64,000.

## From Claude, Cursor or another agent

Add the okdata MCP server (https://api.okdata.online/mcp) with your key; setup for each client is on the [MCP page](/mcp/). Then ask:

- "Search 1688 for 手机支架 by sales, drop magnetic plates and suction pads, read each remaining offer's yearly sales and list the top five with supplier and price."

Tracking three keywords every week, ten offers each, comes to $4.62 a month. New accounts usually get $0.20 of trial credit to try it.

## Endpoints used

- [1688 product search](https://okdata.online/apis/alibaba_1688/products/search/) `alibaba_1688.products.search`: $0.035 per call · about 20 products per page
- [1688 product details](https://okdata.online/apis/alibaba_1688/products/get/) `alibaba_1688.products.get`: $0.035 per call
- [1688 supplier products](https://okdata.online/apis/alibaba_1688/shops/products/list/) `alibaba_1688.shops.products.list`: $0.035 per call · about 20 products per page
- [1688 image search](https://okdata.online/apis/alibaba_1688/products/search_by_image/) `alibaba_1688.products.search_by_image`: $0.035 per call · about 20 products per page

## More about 1688

- [1688 API](https://okdata.online/apis/alibaba_1688/)
- [How can a seller outside China search 1688 for suppliers and factory prices from an AI agent or a script?](https://okdata.online/answers/1688-supplier-search-outside-china/)
- [How do I export every product from a 1688 supplier's shop, sorted by sales?](https://okdata.online/answers/1688-shop-all-products-export/)
- [How do I find the same product on 1688 from a photo, from outside China?](https://okdata.online/answers/1688-search-by-image-same-product/)
- [How do I get a 1688 offer's tiered wholesale prices, minimum order and shipping fee through an API?](https://okdata.online/answers/1688-tiered-price-moq-shipping-fee/)
- [How can I compare 1688 wholesale, Taobao retail and Xianyu resale prices for one product from outside China?](https://okdata.online/answers/china-price-levels-1688-taobao-xianyu/)
- [Product detail API](https://okdata.online/roles/products-get/)
- [Product search API](https://okdata.online/roles/products-search/)
- [1688 trending searches: today’s list](https://okdata.online/tools/hot-search/1688/)

## Sources

Where people asked this (read 2026-12-14): 

- https://www.amz123.com/ask/7qJ3dB4j
- https://www.helium10.com/blog/save-money-sourcing-with-1688-com/

Updated 2026-12-14
