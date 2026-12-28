网页版：https://okdata.online/zh/answers/google-trends-api-search-interest/

# 做美国站选品，怎么用接口批量查 Google Trends 搜索热度？

> 跨境卖家看美国需求：一次最多比 5 个英文关键词在 Google 上的搜索热度，可按国家、按网页、新闻、YouTube 等搜索类型，过去 30 天到 5 年都能查；再配亚马逊月搜索量看体量。

**简短回答：**用okdata的 Google 搜索热度接口：一次最多比 5 个关键词，全球或单个国家都行，网页、新闻、YouTube、图片、购物五种搜索可选，过去 30 天、90 天按天给，12 个月、5 年按周给。不用 Google 账号，也不用排队申请官方内测。调一次 $0.022，返回的数和 Google Trends 网站一样是 0 到 100 的指数。想知道每月到底有多少人在搜，再查亚马逊关键词月搜索量，一次最多 20 个词，$0.028。

做美国市场的卖家，每年 9 月前后都要定冬季品备多少货：暖风机、电热毯、加热马甲，哪个先起量，哪个涨得最猛，黑五那天谁最热。Google Trends 网站上能看，但一次只能比 5 个词，还得一个个手动导表。要每周跟一二十个词，就得用接口。

官方接口现在还拿不到。Google 在 2025 年 7 月 24 日宣布推出 Trends API，到现在仍是内测（alpha），要提交申请，只放少量测试名额。以前常用的 Python 库 pytrends 是非官方的，2025 年 4 月 17 日已经归档，不再维护。

## 实跑：三个冬季品在美国的 90 天

12 月 22 日，我们用 [Google 搜索热度接口](/zh/apis/google/trends/interest/history/) 查了美国过去 90 天的网页搜索。查美国市场要用英文词：space heater（暖风机）、electric blanket（电热毯）、heated vest（加热马甲）。三个词放进一次调用，数值就在同一个尺度上，100 是三者里的最高点。当天的数据还没出全，接口会标出来（ext.latest_partial），下面的数都不含 12 月 22 日。

| 关键词 | 90 天平均 | 峰值 | 峰值那天 | 9 月底一周 → 12 月中一周 |
|---|---|---|---|---|
| space heater 暖风机 | 45.7 | 100 | 11 月 14 日 | 25 → 64（2.5 倍） |
| electric blanket 电热毯 | 17.6 | 38 | 11 月 27 日（黑五） | 10 → 26（2.5 倍） |
| heated vest 加热马甲 | 22.4 | 62 | 11 月 27 日（黑五） | 7 → 40（6.1 倍） |

- 加热马甲涨得最猛，12 月中的热度是 9 月底的 6 倍多，另外两个都是 2.5 倍。
- 黑五当天是电热毯和加热马甲的最高点。暖风机早了将近两周，11 月 14 日就到顶，按热度排备货的话，它要比另外两个早到仓。
- 90 天里暖风机天天排第一；加热马甲有 54 天高过电热毯。

## 节奏看 Google，体量看亚马逊

Google 的指数只能说明谁高谁低，说明不了有多少人在搜。同样三个词，我们又查了一次 [亚马逊关键词月搜索量](/zh/apis/amazon/keywords/volume/list/)：暖风机 51,724，电热毯 40,990，加热马甲 25,619。

加热马甲两边对得上：Google 上是暖风机的 49%，亚马逊上是 50%。电热毯差得远，Google 上只有暖风机的 38%，三个里最低；到了亚马逊是 79%，排第二。只看 Google 选品，会低估电热毯在亚马逊上的需求。

## Google 购物搜索的量少，常常是 0

接口也能查 Google 购物搜索（type=shopping），但它比网页搜索稀得多：一个词在 Google 购物里搜的人太少时，Google 直接记 0，所以按天看、查小众词、几个词放在一起比的时候，连着好几天是 0 很正常。这三个词 90 天里有 31 天同时是 0，感恩节和黑五都在里面；暖风机还有过头一天是 0、第二天 88 的情况。改成 12 个月按周看，加热马甲 52 周里也有 30 周是 0。我们直接拿 Google Trends 的数对过，Google 自己的数据就是这样，不是漏了数。新闻搜索（type=news）更稀。所以我们看节奏用网页搜索，看体量用亚马逊。

## 超过 5 个词怎么比

每次调用单独换算，100 是这一次里的最高点，两次调用里的 40 不是一个量。要跟一二十个词，就每次带上同一个参照词（比如 space heater），再放 4 个要看的词，最后把每条曲线除以参照词的平均值。参照词最好和要看的词热度差不多，不然小词会被取整成 0。20 个词每次要调 5 次，花 $0.11；每周跟一次，一个月约 $0.44。

其他参数：

- `window`：`30d`、`90d` 按天；`12m`（默认）、`5y` 按周。
- `type`：`web`（默认，网页）、`news`、`youtube`、`images`、`shopping`。
- `country`：两位国家代码，比如 US、GB、JP；不填就是全球。
- `keyword` 或 `keywords`：一个词，或最多 5 个，词里不能有逗号。

想看 Google 此刻在热搜什么，而不是一段时间的走势，用 [Google 实时热搜](/zh/apis/google/trends/trending/list/)（$0.012）。

同样的调用在 Claude、Cursor 等支持 MCP 的工具里也能用，接上 [okdata 的 MCP 服务](/zh/mcp/)后，可以直接问：「比一下美国过去 90 天 space heater、electric blanket、heated vest 在 Google 上的搜索热度。」本页四次调用一共花了 $0.094。

新注册的账户一般自带 $0.20 试用额度。

## 用到的接口

- [Google Trends 搜索热度走势](https://okdata.online/zh/apis/google/trends/interest/history/) `google.trends.interest.history`：$0.022/次 · 每页约 5 条结果
- [Amazon 关键词搜索量](https://okdata.online/zh/apis/amazon/keywords/volume/list/) `amazon.keywords.volume.list`：$0.028/次 · 每页约 20 条结果
- [Google 趋势：当下热搜](https://okdata.online/zh/apis/google/trends/trending/list/) `google.trends.trending.list`：$0.012/次 · 每页约 100 条榜单

## 更多Google内容

- [Google API](https://okdata.online/zh/apis/google/)
- [怎么在 Google 广告透明中心列出某个品牌的全部广告](https://okdata.online/zh/guides/google-ads-transparency-advertiser-ads/)
- [怎么一次看全竞品在 Meta、Google 和 TikTok 上投的广告？](https://okdata.online/zh/answers/competitor-ads-meta-google-tiktok/)
- [怎么把 Google 广告透明中心里竞品的广告导出来？](https://okdata.online/zh/answers/export-google-ads-transparency-center/)
- [Google 广告透明中心的广告主 ID（AR 开头）是什么？](https://okdata.online/zh/answers/google-ads-advertiser-id/)
- [Google 趋势：当下热搜：今日榜单](https://okdata.online/zh/tools/hot-search/google-trends/us/)

## 资料来源

这个问题出现过的地方（读取于 2026-12-22）：

- https://developers.google.com/search/apis/trends
- https://developers.google.com/search/blog/2025/07/trends-api
- https://github.com/GeneralMills/pytrends

更新于 2026-12-22
