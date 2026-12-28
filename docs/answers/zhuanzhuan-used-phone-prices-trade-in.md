Canonical page: https://okdata.online/answers/zhuanzhuan-used-phone-prices-trade-in/

# What does a used iPhone sell for in China, and what does trade-in pay? Zhuanzhuan's prices by API

> Checked December 26 for the iPhone 16 Pro: mainland 256 GB phones sold for a median 4,388 yuan that day, trade-in paid 3,913. In five weeks from late September, trade-in fell 22% and sold prices 15%.

**Short answer: **okdata returns Zhuanzhuan's second-hand market by phone model: weekly sold and listed averages, the latest 40 sales and the trade-in reference price, one call each at $0.035 or $0.06. Zhuanzhuan (转转) is a Chinese marketplace for inspected second-hand phones and electronics that also buys phones back. On December 26, 2026, 20 mainland-version 256 GB iPhone 16 Pros sold there for a median 4,388 yuan; the trade-in reference price for the same configuration, the weighted average of the last four full weeks of trade-ins, was 3,913 yuan, 475 less. The 5,665-yuan top trade-in price its search shows is a ceiling. Between the weeks of September 21 and October 26, the weekly trade-in average fell 22% and the sold average 15%; neither has moved much since.

On [V2EX](https://www.v2ex.com/t/1018467), someone about to pay 4,000 yuan for a used 256 GB mainland iPhone 13 Pro Max asked two things: what trade-in pays for one now, and how 13 Pro Max and 14 Pro Max prices moved the previous September and October, when the new iPhones came out. The replies offered a recycler's quote, Apple's trade-in credit and a sale price on Xianyu, each measured a different way.

Zhuanzhuan publishes all three kinds of price for each model: what phones are listed at, what buyers paid, and what its trade-in pays. Here they are for the iPhone 16 Pro, checked at 21:18 Beijing time on December 26, 2026. Prices are in yuan; 国行 in Zhuanzhuan's labels means the version sold in mainland China.

## Where each price comes from

- **Listed and sold price trends**: [model resale prices](/apis/zhuanzhuan/models/prices/history/) returns two series, sold (deal) and listed (listing), each with the weekly average, low and high over about half a year, $0.035.
- **Individual sales**: [model purchases](/apis/zhuanzhuan/models/deals/list/) returns up to the latest 40, each with the price, condition grade, storage, version and time, $0.06.
- **Trade-in**: [model trade-in quote](/apis/zhuanzhuan/trade_in/quote/get/) returns the weighted average of the last four full weeks of trade-ins and 16 weeks of weekly averages, $0.035.
- **The model ID**: [trade-in model search](/apis/zhuanzhuan/models/search/) finds it by name and adds the top trade-in price, $0.06. The iPhone 16 Pro is 381411.

## The iPhone 16 Pro on December 26

| Price | Yuan | What it measures |
|---|---|---|
| Top trade-in price | 5,665 | The ceiling trade-in search shows |
| Sold that day, 256 GB mainland | median 4,388 | 20 phones, 3,988 to 4,968 |
| Trade-in reference, 256 GB mainland | 3,913 | Weighted average of trade-ins, November 23 to December 20 |
| Listed, weekly average | 4,736 | Week from December 21, every configuration |
| Sold, weekly average | 4,590 | Same week, every configuration |

The same day, 11 mainland 128 GB phones sold for a median 3,688 yuan and 7 mainland 512 GB phones for 5,278.

## Around the autumn launch

| Week of | Sold, weekly average | Listed, weekly average | Trade-in, weekly average |
|---|---|---|---|
| June 29 | 5,534 | 5,684 | — |
| September 21 | 5,405 | 5,477 | 4,925 |
| October 26 | 4,586 | 4,699 | 3,833 |
| December 14 | 4,639 | 4,766 | 3,922 |

Weekly trade-in averages start with the week of August 31 (4,978 yuan), hence the gap in June.

## What stands out

- **Trade-in pays 475 yuan less than buyers pay.** The 256 GB mainland phones sold for a median 4,388 yuan that day against a trade-in reference of 3,913, so trade-in comes to about 89% of the sale price. The conditions don't quite match: 16 of the 20 sold phones were graded 95 (95% new), while the trade-in average weighs every condition together.
- **The top trade-in price is not a quote.** 5,665 yuan is 45% above the reference price. It is the most trade-in will pay; the average actually paid over four weeks was 3,913.
- **Trade-in fell harder in the autumn.** From the week of September 21 to the week of October 26, the weekly trade-in average fell 22%, the sold average 15% and the listed average 14%. Since then both have been flat: sold between 4,500 and 4,639 yuan, trade-in between 3,784 and 3,982. Selling before the end of September fetched about 1,000 yuan more than selling at the end of October.
- **Condition is worth a few hundred yuan.** Among 256 GB mainland phones, the five graded 95A sold for a median 4,708 yuan, the seven graded 95B for 4,348 and the four graded 95C for 4,108.
- **More than 40 sales a day.** The purchases list holds at most 40, and all 40 were from December 26, the newest two four minutes before the check. For a popular model it only reaches back to the same day, so save it daily if you want a history.

## Every model in one call

The [trade-in price table](/apis/zhuanzhuan/trade_in/prices/list/) returns the top trade-in price of every model in a category in one call, about 4,000 models for phones, $0.06. With `brand=10530` it is Apple only, 50 iPhone models: 3,520 yuan for the iPhone 15 Pro, 5,665 for the 16 Pro, 7,820 for the 17 Pro and 13,480 for the 18 Pro. Pull it once a day and you have trade-in trends for every model; for a model's sold prices and trade-in averages, call the endpoints above with its ID.

## Run the same check yourself

This looks up the four prices for one model in four calls, $0.19:

```python
import os
import statistics
from collections import defaultdict

import requests

API = "https://api.okdata.online"
HEADERS = {"Authorization": "Bearer " + os.environ["OKDATA_API_KEY"]}

def get(path, **params):
    body = requests.get(API + path, headers=HEADERS, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]

found = get("/v1/zhuanzhuan/search/models", query="iPhone 16 Pro")["items"]
model = next(m for m in found if m["name"] == "iPhone 16 Pro")
print(f"{model['name']}: model ID {model['id']}, top trade-in price {model['price']} yuan")

for quote in get("/v1/zhuanzhuan/history/model_prices", id=model["id"])["items"]:
    weeks = quote["history"]
    label = "Sold" if quote["type"] == "deal" else "Listed"
    print(f"{label}, weekly average: {weeks[0]['price']} yuan in the week of {weeks[0]['date']}, {weeks[-1]['price']} in the week of {weeks[-1]['date']}")

sold = defaultdict(list)
for deal in get("/v1/zhuanzhuan/list/model_deals", id=model["id"])["items"]:
    grade, storage, version = deal["name"].split()[:3]
    sold[f"{storage} {version}"].append(deal["price"])
for config, prices in sorted(sold.items(), key=lambda kv: -len(kv[1])):
    if len(prices) >= 3:
        print(f"Latest sales, {config}: {len(prices)} phones, median {statistics.median(prices):.0f} yuan")

trade_in = get("/v1/zhuanzhuan/get/trade_in_quote", id=model["id"])["item"]
first, last = trade_in["history"][0], trade_in["history"][-1]
print(f"Trade-in reference price: {trade_in['price']:.0f} yuan (weekly average {first['price']:.0f} in the week of {first['date']}, {last['price']:.0f} in the week of {last['date']})")
```

What it printed on December 26:

```text
iPhone 16 Pro: model ID 381411, top trade-in price 5665 yuan
Sold, weekly average: 5534 yuan in the week of 2026-06-29, 4590 in the week of 2026-12-21
Listed, weekly average: 5684 yuan in the week of 2026-06-29, 4736 in the week of 2026-12-21
Latest sales, 256G 国行: 20 phones, median 4388 yuan
Latest sales, 128G 国行: 11 phones, median 3688 yuan
Latest sales, 512G 国行: 7 phones, median 5278 yuan
Trade-in reference price: 3913 yuan (weekly average 4978 in the week of 2026-08-31, 3922 in the week of 2026-12-14)
```

New accounts usually get $0.20 of trial credit, enough to run this once. [Create a key in the console](/console/) and swap in the model you want. Or connect the [MCP server](/mcp/) and ask Claude or Cursor: "What have iPhone 15 Pros sold for on Zhuanzhuan lately, and what does trade-in pay?"

## FAQ

**What is the difference between the trade-in reference price and the top trade-in price?** The reference price is the total paid in trade-ins over the last four full calendar weeks divided by the number of trade-ins, for one configuration. The top price is the ceiling that trade-in search shows. For the iPhone 16 Pro they were 3,913 and 5,665 yuan.

**Can I price my own configuration?** Yes. The trade-in quote lists the options for storage, colour, sales region, network and warranty, each with an attr_pair; pass them joined by commas in `filters`, such as `10491:678741` for 128 GB. Options you leave out take their defaults. Without filters it prices the default configuration, which this answer gave as 256 GB, white titanium, mainland version, all networks, under 30 days of warranty or none left.

**Do the sold prices include Xianyu or phone shops?** No, only sales on Zhuanzhuan, at what buyers paid. For individual sellers on Xianyu, see [how Xianyu second-hand prices compare with new prices on Taobao](/answers/xianyu-used-vs-taobao-new-price/).

**How fresh is it?** Sales are live: the newest two were four minutes old at the check. Weekly averages follow calendar weeks, and the week from December 21 was not over. The trade-in quote said it was updated on December 25.

## Limits

- This is one model on one day. Other models may fall on a different schedule; run the same code with another model ID.
- The weekly sold and listed averages mix every configuration and condition, while the trade-in reference prices one configuration. Compare like with like.
- Prices change daily; cite them with the date you checked.

## Endpoints used

- [Zhuanzhuan trade-in model search](https://okdata.online/apis/zhuanzhuan/models/search/) `zhuanzhuan.models.search`: $0.06 per call · about 50 results per page
- [Zhuanzhuan model resale prices](https://okdata.online/apis/zhuanzhuan/models/prices/history/) `zhuanzhuan.models.prices.history`: $0.035 per call · about 2 results per page
- [Zhuanzhuan model purchases](https://okdata.online/apis/zhuanzhuan/models/deals/list/) `zhuanzhuan.models.deals.list`: $0.06 per call · about 40 results per page
- [Zhuanzhuan model trade-in quote](https://okdata.online/apis/zhuanzhuan/trade_in/quote/get/) `zhuanzhuan.trade_in.quote.get`: $0.035 per call
- [Zhuanzhuan trade-in price table](https://okdata.online/apis/zhuanzhuan/trade_in/prices/list/) `zhuanzhuan.trade_in.prices.list`: $0.06 per call · about 4000 results per page

## More about Zhuanzhuan (转转)

- [Zhuanzhuan (转转) API](https://okdata.online/apis/zhuanzhuan/)
- [Zhuanzhuan search hot words: today’s list](https://okdata.online/tools/hot-search/zhuanzhuan/)

## Sources

- [V2EX: buying a used 256 GB iPhone 13 Pro Max for 4,000 yuan; what does trade-in pay, and how did prices move last autumn?](https://www.v2ex.com/t/1018467) (read 2026-12-26)

Where people asked this (read 2026-12-26): 

- https://www.v2ex.com/t/1018467

Updated 2026-12-26
