网页版：https://okdata.online/zh/answers/zhuanzhuan-used-phone-prices-trade-in/

# 二手 iPhone 现在成交多少、回收多少？怎么用接口查转转的成交价和回收价

> 12 月 26 日实测 iPhone 16 Pro：256G 国行当天 20 笔成交，中位数 4388 元；回收参考价 3913 元，最高回收价 5665 元。9 月 21 日那周起的五周里，回收价跌 22%，成交价跌 15%。附按机型查价的代码。

**简短回答：**okdata 能按机型取转转的二手行情：成交和在售的周均价、最近 40 笔成交、回收参考价，各一次调用，每次 $0.035 或 $0.06。12 月 26 日查 iPhone 16 Pro：256G 国行当天成交 20 台，中位数 4388 元；同配置的回收参考价（近 4 周回收成交的加权均价）是 3913 元，低 475 元；回收搜索里的最高回收价 5665 元只是上限。9 月 21 日那周到 10 月 26 日那周，回收周均价跌了 22%，成交周均价跌了 15%，之后两个月基本没动。

[V2EX 上有人](https://www.v2ex.com/t/1018467)想花 4000 元收一台 256G 国行的 iPhone 13 Pro Max，发帖问了两件事：现在回收价多少；前一年 9、10 月新机上市前后，13 Pro Max 和 14 Pro Max 的价格是怎么走的。回帖里有回收价、官网换购价、闲鱼成交价好几个数，口径各不一样。

这两件事都能拿数据回答。转转按机型给了三种价：挂着卖的在售价，买家实际付的成交价，还有卖给转转回收能拿到的回收价。下面用 iPhone 16 Pro 实查一遍，查的时间是 2026 年 12 月 26 日 21:18。

## 三种价，从哪儿查

- **在售价和成交价的走势**：[机型二手行情](/zh/apis/zhuanzhuan/models/prices/history/)一次给两条，成交（deal）和在售（listing），各有近半年每周的均价、最低价和最高价，$0.035。
- **一笔一笔的成交**：[机型成交记录](/zh/apis/zhuanzhuan/models/deals/list/)给最近最多 40 笔，每笔有价格、成色等级、存储、版本和成交时间，$0.06。
- **回收价**：[机型回收参考价](/zh/apis/zhuanzhuan/trade_in/quote/get/)给近 4 个完整自然周回收成交的加权均价，加上近 16 周的周均价，$0.035。
- **机型 ID**：[回收机型搜索](/zh/apis/zhuanzhuan/models/search/)按名字查，顺带给最高回收价，$0.06。iPhone 16 Pro 的机型 ID 是 381411。

## iPhone 16 Pro：12 月 26 日的价

| 价格 | 金额 | 口径 |
|---|---|---|
| 最高回收价 | 5665 元 | 回收机型搜索给的上限 |
| 当天成交，256G 国行 | 中位数 4388 元 | 20 台，3988～4968 元 |
| 回收参考价，256G 国行 | 3913 元 | 11 月 23 日至 12 月 20 日回收成交的加权均价 |
| 在售周均价 | 4736 元 | 12 月 21 日起这一周，全部配置 |
| 成交周均价 | 4590 元 | 同一周，全部配置 |

同一天的另外两种配置：128G 国行成交 11 台，中位数 3688 元；512G 国行成交 7 台，中位数 5278 元。

## 新机上市前后

| 那一周 | 成交周均价 | 在售周均价 | 回收周均价 |
|---|---|---|---|
| 6 月 29 日 | 5534 元 | 5684 元 | — |
| 9 月 21 日 | 5405 元 | 5477 元 | 4925 元 |
| 10 月 26 日 | 4586 元 | 4699 元 | 3833 元 |
| 12 月 14 日 | 4639 元 | 4766 元 | 3922 元 |

回收周均价从 8 月 31 日那周开始有（4978 元），所以 6 月那一行是空的。

## 几个看点

- **回收比成交少 475 元。** 256G 国行当天成交中位数 4388 元，回收参考价 3913 元，回收价大约是成交价的 89%。两边的成色不完全对得上：这 20 笔成交里 16 台是 95 新，回收参考价是各种成色一起加权。
- **最高回收价别当报价看。** 5665 元比回收参考价高 45%。估价页写的「最高」是上限，近 4 周实际回收成交的均价是 3913 元。
- **秋天回收价跌得比成交价狠。** 9 月 21 日那周到 10 月 26 日那周，回收周均价跌了 22%，成交跌了 15%，在售跌了 14%。之后两个月都很平：成交在 4500～4639 元之间，回收在 3784～3982 元之间。要卖旧机，赶在 9 月底之前卖，比 10 月底卖多拿 1000 元左右。
- **成色差几百元。** 同是 256G 国行，95A 的 5 台中位数 4708 元，95B 的 7 台 4348 元，95C 的 4 台 4108 元。
- **一天成交 40 台以上。** 成交记录一次最多给 40 笔，这 40 笔全是 12 月 26 日当天的，最新两笔在查询前 4 分钟。热门机型只能回看当天，想攒历史就每天存一次。

## 一次查全部机型

[回收价目表](/zh/apis/zhuanzhuan/trade_in/prices/list/)一次返回一个类目下所有机型的最高回收价，手机约 4000 个机型，$0.06。加上 `brand=10530` 只看苹果，是 50 个 iPhone 机型：iPhone 15 Pro 3520 元，16 Pro 5665 元，17 Pro 7820 元，18 Pro 13480 元。每天拉一次存下来，就是全部机型的回收价走势；某个机型的成交价和回收均价，再按机型 ID 调上面几个接口。

## 代码

下面这段查一个机型的四种价，一共 4 次调用，$0.19：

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
print(f"{model['name']}：机型 ID {model['id']}，最高回收价 {model['price']} 元")

for quote in get("/v1/zhuanzhuan/history/model_prices", id=model["id"])["items"]:
    weeks = quote["history"]
    label = "成交" if quote["type"] == "deal" else "在售"
    print(f"{label}周均价：{weeks[0]['date']} 那周 {weeks[0]['price']} 元，{weeks[-1]['date']} 那周 {weeks[-1]['price']} 元")

sold = defaultdict(list)
for deal in get("/v1/zhuanzhuan/list/model_deals", id=model["id"])["items"]:
    grade, storage, version = deal["name"].split()[:3]
    sold[f"{storage} {version}"].append(deal["price"])
for config, prices in sorted(sold.items(), key=lambda kv: -len(kv[1])):
    if len(prices) >= 3:
        print(f"最近成交 {config}：{len(prices)} 台，中位数 {statistics.median(prices):.0f} 元")

trade_in = get("/v1/zhuanzhuan/get/trade_in_quote", id=model["id"])["item"]
first, last = trade_in["history"][0], trade_in["history"][-1]
print(f"回收参考价：{trade_in['price']:.0f} 元（周均价 {first['date']} 那周 {first['price']:.0f} 元，{last['date']} 那周 {last['price']:.0f} 元）")
```

12 月 26 日的输出：

```text
iPhone 16 Pro：机型 ID 381411，最高回收价 5665 元
成交周均价：2026-06-29 那周 5534 元，2026-12-21 那周 4590 元
在售周均价：2026-06-29 那周 5684 元，2026-12-21 那周 4736 元
最近成交 256G 国行：20 台，中位数 4388 元
最近成交 128G 国行：11 台，中位数 3688 元
最近成交 512G 国行：7 台，中位数 5278 元
回收参考价：3913 元（周均价 2026-08-31 那周 4978 元，2026-12-14 那周 3922 元）
```

新注册的账户一般自带 $0.20 试用额度，够把这段跑一遍。[在控制台创建 key](/zh/console/)，把 iPhone 16 Pro 换成你要查的机型就行。也可以接上 [MCP](/zh/mcp/)，直接问 Claude 或 Cursor：「查一下 iPhone 15 Pro 在转转最近的成交价和回收价。」

## 常见问题

**回收参考价和最高回收价有什么区别？** 回收参考价是近 4 个完整自然周回收成交的总额除以单量，按一个具体配置算；最高回收价是回收机型搜索里给的上限。iPhone 16 Pro 一个是 3913 元，一个是 5665 元。

**能按手上这台的配置查回收价吗？** 能。回收参考价的返回里列着存储容量、颜色、购买渠道、网络制式和保修期的选项，每个选项带一个 attr_pair，用逗号连起来传进 `filters`，比如 `10491:678741` 是 128G，没传的规格按默认。不传时按默认配置报价，这次返回里标的是 256G、白色钛金属、国行、全网通、保修不到 30 天或已过保。

**成交价包括闲鱼和线下店吗？** 不包括，只是转转上的成交，买家实际付的价格。闲鱼上个人卖家的价格，见[闲鱼二手价和淘宝新品价怎么对比](/zh/answers/xianyu-used-vs-taobao-new-price/)。

**数据多新？** 成交记录是实时的，这次最新两笔在查询前 4 分钟。周均价按自然周算，12 月 21 日起的这一周还没过完。回收参考价这次返回的更新日期是 12 月 25 日。

## 局限

- 这是一个机型、一天的数据，别的机型涨跌的节奏可能不一样，换个机型 ID 再查一遍就知道。
- 成交和在售的周均价是全部配置、全部成色放在一起算的，回收参考价按一个配置算，比较时注意口径。
- 价格每天在变，引用时带上查询日期。

## 用到的接口

- [转转回收机型搜索](https://okdata.online/zh/apis/zhuanzhuan/models/search/) `zhuanzhuan.models.search`：$0.06/次 · 每页约 50 条结果
- [转转机型二手行情](https://okdata.online/zh/apis/zhuanzhuan/models/prices/history/) `zhuanzhuan.models.prices.history`：$0.035/次 · 每页约 2 条结果
- [转转机型成交记录](https://okdata.online/zh/apis/zhuanzhuan/models/deals/list/) `zhuanzhuan.models.deals.list`：$0.06/次 · 每页约 40 条结果
- [转转机型回收参考价](https://okdata.online/zh/apis/zhuanzhuan/trade_in/quote/get/) `zhuanzhuan.trade_in.quote.get`：$0.035/次
- [转转回收价目表](https://okdata.online/zh/apis/zhuanzhuan/trade_in/prices/list/) `zhuanzhuan.trade_in.prices.list`：$0.06/次 · 每页约 4000 条结果

## 更多转转内容

- [转转 API](https://okdata.online/zh/apis/zhuanzhuan/)
- [转转搜索热词：今日榜单](https://okdata.online/zh/tools/hot-search/zhuanzhuan/)

## 资料来源

- [V2EX：4000 收一部 13promax](https://www.v2ex.com/t/1018467) (读取于 2026-12-26)

这个问题出现过的地方（读取于 2026-12-26）：

- https://www.v2ex.com/t/1018467

更新于 2026-12-26
