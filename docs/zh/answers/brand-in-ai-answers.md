网页版：https://okdata.online/zh/answers/brand-in-ai-answers/

# 怎么查自己的品牌在豆包、DeepSeek 的回答里有没有被提到？

> 把用户会问的问题拿去问豆包、DeepSeek、Kimi，在回答里找自己的品牌，再看回答引用了哪些网页。12 月 11 日实测「扫地机器人推荐」：三家最先提到的品牌各不相同，豆包引用的 11 个网页里 10 个是抖音视频。附代码和费用。

**简短回答：**把用户会问的问题原样拿去问 AI，再在回答里找你的品牌。okdata 的 AI 搜索接口按问题取豆包、DeepSeek、Kimi、元宝、千问和百度 AI 的当次回答，连同回答引用的网页，每次 $0.028（DeepSeek $0.035）。我们 12 月 11 日拿「扫地机器人推荐」问了三家：豆包最先提到科沃斯，DeepSeek 最先提到追觅，Kimi 最先提到石头；豆包引用的 11 个网页里有 10 个是抖音视频，DeepSeek 引用的 11 个全是科技媒体和新闻站。

越来越多人买东西之前先问 AI：「扫地机器人推荐」「3000 元以内哪款好」。品牌方想知道两件事：回答里有没有自己，排在谁前面；回答是照着哪些网页写的。自己打开 App 问几次能看个大概，但每家回答都不一样，同一家每次问也会变，要几十个问题、几家 AI、每周对比，就得批量取回答，再在文本里找品牌名。

## 实测：同一个问题，三家 AI 的回答

12 月 11 日，同一个问题「扫地机器人推荐」，分别问豆包、DeepSeek 和 Kimi，各取一次回答：

| AI 助手 | 回答长度 | 提到几个品牌 | 最先提到 | 引用网页 | 引用最多的来源 |
|---|---|---|---|---|---|
| 豆包 | 约 1100 字 | 5 | 科沃斯 | 11 | 抖音视频 10 个，品牌官网 1 个 |
| DeepSeek | 约 2400 字 | 10 | 追觅 | 11 | 中关村在线 4、IT之家 3、新浪 2、央广网 1、网易 1 |
| Kimi | 约 1000 字 | 4 | 石头 | 35 | 新浪 10、搜狐 4、什么值得买 4 |

三家最先提到的品牌都不一样。豆包按价位分档推荐了 9 款具体型号；DeepSeek 开头先引了北京市消协对 20 款机型的测评，再按预算推荐；Kimi 先说今年的变化，再按预算和人群给结论。

DeepSeek 这次还自己搜了 12 个词，其中 5 个带品牌名：科沃斯、石头、追觅、云鲸、米家。豆包搜了 2 个，并建议了 2 个追问（其中一个是「科沃斯 T80S 扫地机器人的优缺点」）。这些都在返回里，能看出 AI 把哪些品牌当成了主流。

## 一次调用拿回什么

[豆包回答](/zh/apis/ai_search/doubao/answers/get/)、[DeepSeek 回答](/zh/apis/ai_search/deepseek/answers/get/)、[Kimi 回答](/zh/apis/ai_search/kimi/answers/get/)，以及元宝、千问、百度 AI 的接口，参数都只有一个 `query`：问题原文，最多 200 字。每次现问，开着联网搜索，一次要 20 到 90 秒，豆包一般要 1 到 3 分钟。返回：

- `ai_overview`：完整回答，Markdown 格式；
- `organic`：回答引用的网页，有标题、链接和摘要，DeepSeek 和 Kimi 还带来源名，有的带日期；
- `related_questions`：AI 建议的追问；
- `related_searches`：AI 为了回答这个问题实际搜了哪些词。

全部 6 家见 [AI 搜索接口](/zh/apis/ai_search/)。

购物类的问题，千问还会直接推荐商品。[千问推荐商品](/zh/apis/ai_search/qwen/products/list/)按它展示的顺序返回淘宝、天猫商品，带标题、价格、原价、销量和店铺，每次 $0.06。12 月 11 日凌晨问它「扫地机器人推荐」，推荐了 4 件：科沃斯 T80S PLUS、云鲸的两款和石头 P30 Pro，其中一款云鲸是折扣店卖的官翻机；约 40 分钟后再问，换成了石头 P30 Pro、云鲸 JX Ultra 和米家 7C 三件。千问也不是每次都给商品卡，没给的时候返回为空。做电商的可以看自己的商品、自己的店有没有被选中，而且要多问几次。

## 怎么判断「被提到」

1. **品牌名和别名一起找**：小米和米家算一家；DeepSeek 的回答里还单独写了 MOVA，它是追觅的子品牌。只搜一个名字会漏。
2. **提到不等于推荐**：DeepSeek 那次把云鲸、鲨客写在「部分样品表现相对一般」那一句里。除了有没有出现，还要看出现在推荐清单里，还是在提醒和对比里。
3. **看位置**：最先出现的品牌最容易被记住。记下品牌名第一次出现在第几个字，比只记「有/没有」更能看出变化。
4. **同一个问题多问几次**：回答每次都不一样，千问推荐的商品隔 40 分钟就换了。AI 偶尔会卡住，只回「思考过久」这类提示，接口会自动重问一次，还卡就返回失败，过几分钟再问就行。
5. **用用户的说法提问**：「石头扫地机怎么样」这种带品牌的问题，回答一定会提到石头，测不出什么。要问用户在不知道买哪家时会怎么问。

## 批量跑的代码

```python
import os, csv, requests
from urllib.parse import urlparse

BRAND = ["石头", "Roborock"]          # 你的品牌名和常见写法
QUESTIONS = ["扫地机器人推荐", "养猫用什么扫地机器人", "3000元以内扫地机器人哪款好"]
ASSISTANTS = ["doubao", "deepseek", "kimi"]

rows = []
for q in QUESTIONS:
    for a in ASSISTANTS:
        r = requests.get(
            f"https://api.okdata.online/v1/ai_search/{a}/answers/get",
            headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"},
            params={"query": q},
            timeout=180,
        )
        item = r.json()["data"]["item"]
        text = item.get("ai_overview") or ""
        hits = [text.find(b) for b in BRAND if b in text]
        sites = [o.get("source") or urlparse(o.get("url") or "").netloc for o in item.get("organic") or []]
        rows.append({
            "问题": q, "助手": a, "字数": len(text),
            "提到我们": bool(hits), "第一次出现在第几个字": min(hits) if hits else "",
            "引用网页数": len(sites), "引用来源": "、".join(sorted(set(sites))),
            "回答": text,
        })

with open("ai_answers.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
```

代码把回答全文也存进了「回答」一列，过几周回头对比，能看到 AI 对你的描述有没有变。

## 费用

| 跑法 | 调用次数 | 费用 |
|---|---|---|
| 1 个问题问豆包、DeepSeek、Kimi 各一次 | 3 | $0.091 |
| 20 个问题问这三家，每周一次 | 60 | $1.82 |
| 同上，跑 4 周 | 240 | $7.28 |

## 被引用的网页能说明什么

回答是照着引用的网页写的，所以引用来源就是露出的入口。这一次，豆包 11 个引用里 10 个是抖音视频，DeepSeek 全是中关村在线、IT之家这类科技媒体，Kimi 引用最多的是新浪、搜狐和什么值得买。想在豆包的回答里出现，抖音上要有讲到你的测评视频；想在 DeepSeek 里出现，媒体评测稿更管用。

这只是一个问题、一次回答，不能当成规律。拿你自己品类的问题每周跑一遍，看哪些来源反复出现，再决定把内容投到哪里。整套做法见 [AI 搜索露出监测](/zh/solutions/ai-visibility/)。

## 其他办法

只查三五个问题，自己在各家 App 里问一遍、截图存档就够了。要几十个问题、几家 AI 一起比，还要留历史看变化，再用接口批量跑。

## 用到的接口

- [豆包回答](https://okdata.online/zh/apis/ai_search/doubao/answers/get/) `ai_search.doubao.answers.get`：$0.028/次
- [DeepSeek 回答](https://okdata.online/zh/apis/ai_search/deepseek/answers/get/) `ai_search.deepseek.answers.get`：$0.035/次
- [Kimi 回答](https://okdata.online/zh/apis/ai_search/kimi/answers/get/) `ai_search.kimi.answers.get`：$0.028/次
- [元宝回答](https://okdata.online/zh/apis/ai_search/yuanbao/answers/get/) `ai_search.yuanbao.answers.get`：$0.028/次
- [千问回答](https://okdata.online/zh/apis/ai_search/qwen/answers/get/) `ai_search.qwen.answers.get`：$0.028/次
- [百度 AI 回答](https://okdata.online/zh/apis/ai_search/baidu/answers/get/) `ai_search.baidu.answers.get`：$0.028/次
- [千问推荐商品](https://okdata.online/zh/apis/ai_search/qwen/products/list/) `ai_search.qwen.products.list`：$0.06/次

## 更多AI 搜索内容

- [AI 搜索 API](https://okdata.online/zh/apis/ai_search/)
- [出海品牌怎么查 ChatGPT、Perplexity、Google AI 概览有没有推荐自己？](https://okdata.online/zh/answers/brand-in-chatgpt-perplexity-ai-overviews/)

## 资料来源

这个问题出现过的地方（读取于 2026-12-11）：

- https://developer.aliyun.com/article/1740674

更新于 2026-12-20
