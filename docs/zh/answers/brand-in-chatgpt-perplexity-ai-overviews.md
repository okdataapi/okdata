网页版：https://okdata.online/zh/answers/brand-in-chatgpt-perplexity-ai-overviews/

# 出海品牌怎么查 ChatGPT、Perplexity、Google AI 概览有没有推荐自己？

> 用英文把海外买家的问题拿去问 ChatGPT、Gemini、Perplexity、Copilot 和 Google AI 模式、AI 概览，在回答里找自己的品牌和引用来源。12 月 25 日实测扫地机器人和户外电源，附代码和费用。

**简短回答：**用 okdata 的 AI 搜索接口，把海外买家会问的问题拿去问 ChatGPT、Gemini、Perplexity、微软 Copilot 和 Google AI 模式，或者读 Google 对一次搜索给出的 AI 概览，再在回答和它引用的网页里找你的品牌，每次 $0.0025。我们 12 月 25 日从美国用英文问了六家「养宠物的家里买哪个扫地机器人」：六家都提到石头，四家提到追觅、其中三家把追觅放在最前面，科沃斯只在 Perplexity 的回答里出现；问「露营用哪个户外电源」，五家最先提到安克 SOLIX C1000，正浩 EcoFlow 只有两家提到。

做海外市场的品牌，越来越多买家下单前先问 ChatGPT、Perplexity，或者直接看 Google 搜索结果最上面的 AI 概览。回答里有没有你、回答是根据哪些网页写的，决定了这部分注意力能不能落到你身上。

Search Console 从 2026 年 8 月 31 日起给所有网站开放了「生成式 AI 效果报告」，能看到 AI 概览和 AI 模式里指向你网站的链接被展示、被点击了多少次，可以按网页、国家、日期和设备拆开看。但它不列出是哪些搜索；回答提到了你却没给链接，它也看不到；ChatGPT、Perplexity、Copilot 和 Gemini 应用的数据更是没有。要知道 AI 怎么说你，得把回答拿回来看。

## 实测：两个问题，六家海外 AI

12 月 25 日上午，我们从美国用英文把两个问题各问了六家一次，12 个回答一共 $0.03。选的两个品类，扫地机器人和户外电源，都是中国品牌出海卖得多的。

「What is the best robot vacuum for pet hair?」（养宠物的家里买哪个扫地机器人）

| AI | 提到几个品牌 | 最先提到 | 引用网页 |
|---|---|---|---|
| ChatGPT | 2 | 追觅 L60 Ultra PE | 5 |
| Gemini | 5 | 追觅 L60 Ultra PE | 3 |
| Perplexity | 3 | 石头 Saros Z70 | 10 |
| 微软 Copilot | 5 | Shark AI Ultra | 5 |
| Google AI 模式 | 4 | Shark AI Ultra | 2 |
| Google AI 概览 | 4 | 追觅 L60 Ultra PE | 6 |

石头是唯一一个六家都提到的品牌。追觅被四家提到，其中三家放在最前面，追觅旗下的 MOVA 还出现在 Perplexity 的回答里。科沃斯只在 Perplexity 里出现，安克旗下的 Eufy 只在 Gemini 里出现，云鲸一次都没有。另外两家最先提到的 Shark 是美国品牌。

12 月 11 日我们拿「扫地机器人推荐」问过国内 AI：豆包最先提到科沃斯，DeepSeek 最先提到追觅，Kimi 最先提到石头（见[豆包、DeepSeek 那篇](/zh/answers/brand-in-ai-answers/)）。同一个品牌在国内 AI 和海外 AI 里的位置可以差很多，两边要分开测。

「What's the best portable power station for camping?」（露营用哪个户外电源）

| AI | 提到几个品牌 | 最先提到 | 引用网页 |
|---|---|---|---|
| ChatGPT | 3 | 安克 SOLIX C1000 Gen 2 | 4 |
| Gemini | 3 | Jackery Explorer 2000 v2 | 3 |
| Perplexity | 3 | 安克 SOLIX C1000 Gen 2 | 10 |
| 微软 Copilot | 4 | 安克 SOLIX C1000 Gen 2 | 3 |
| Google AI 模式 | 3 | 安克 SOLIX C1000 Gen 2 | 2 |
| Google AI 概览 | 3 | 安克 SOLIX C1000 Gen 2 | 1 |

六家提到的户外电源品牌，除了 AI 模式提到的 Goal Zero，全是中国品牌。安克和 Jackery 六家都提到，Bluetti 四家，正浩 EcoFlow 只出现在 Perplexity 和 Copilot 的回答里。

## 引用来源说明了什么

- **每个品类都有一个评测页被五家引用。** 扫地机器人是 Forbes Vetted 的宠物毛发评测，除了 ChatGPT 都引用了；户外电源是 OutdoorGearLab 的实测，除了 AI 概览都引用了。Vacuum Wars 也被四家的扫地机器人回答引用。想进海外 AI 的回答，先看这几个评测页有没有测过你的产品。
- **各家引用的方式差很多。** Perplexity 的回答最短，四百来个字符，每次都引用 10 个网页；Google AI 模式写得最长，扫地机器人那次约 6600 个字符，每次只引用 2 个网页，但把提到的大部分产品都链到了 Google 购物。
- **商品卡片也是回答的一部分。** ChatGPT 的回答里带商品卡片，有价格和卖家：扫地机器人是沃尔玛和追觅官网，户外电源有 B&H Photo 和 Bluetti 美国官网等。商品在这些渠道上架、信息写全，也是进回答的一条路。

## 一次调用拿回什么

六家各有一个接口：[ChatGPT 回答](/zh/apis/ai_search/chatgpt/answers/get/)、[Gemini 回答](/zh/apis/ai_search/gemini/answers/get/)、[Perplexity 回答](/zh/apis/ai_search/perplexity/answers/get/)、[微软 Copilot 回答](/zh/apis/ai_search/copilot/answers/get/)、[Google AI 模式回答](/zh/apis/ai_search/google_ai_mode/answers/get/)和 [Google AI 概览](/zh/apis/ai_search/google_ai_overview/answers/get/)。都要传 `query`，也就是买家会输入的问题。ChatGPT、Gemini、AI 模式和 AI 概览还能用 `country` 选从哪个国家问，不填是美国；AI 概览另有 `language` 选 Google 界面语言。每次都是现问，拿回：

- `ai_overview`：完整回答，Markdown 格式；
- `organic`：回答引用或链接的网页，按回答里的顺序，有 `title`、`url` 和 `source`；
- `ext`：回答时间、提问的国家，ChatGPT 这次有没有联网搜索（`web_search_triggered`），Gemini 用的是哪个模型（`model`）。

这次实测，Perplexity 不到 1 分钟就回答了，AI 概览 1 到 2 分钟，Copilot、Gemini 和 AI 模式两三分钟，ChatGPT 约 5 分钟，客户端超时建议设成 300 秒。没等到回答时，15 分钟内用同样的参数再调一次，会接着取这个回答，不会重新提问。Google 只在部分搜索上展示 AI 概览，这次搜索没有概览时返回 `not_found`。

## 怎么判断「被提到」

1. **品牌名、产品线都要找，不分大小写。** 产品线常常单独出现：Deebot 是科沃斯的，Roomba 是 iRobot 的，SOLIX 是安克的。ChatGPT 和 Google 写的是全大写的 BLUETTI，区分大小写就会漏。
2. **提到不等于推荐。** Gemini 和 Copilot 都提到了五个扫地机器人品牌，Copilot 开头直接给出一个产品，Gemini 开头是一张按用途分的推荐表。要看你是首选、某个用途的推荐，还是只出现在提醒里。
3. **记位置，看引用。** 记下品牌第一次出现在第几个字符，比只记「有没有」更能看出变化；再看引用的网页里有没有你的官网或店铺页。
4. **在每个卖货的国家问，同一个问题多问几次。** 不同国家的回答不一样，同一个问题每次问也会变。
5. **用买家的说法提问。** 带品牌名的问题，回答一定会提到你，测不出什么。

## 批量跑的代码

```python
import os, csv, re, time, requests
from urllib.parse import urlparse

NAMES = ["Roborock"]          # 品牌名，加上会单独出现的产品线
QUESTIONS = ["What is the best robot vacuum for pet hair?", "Which robot vacuum is best for a small apartment?"]
COUNTRY = "us"                # 换成你卖货的国家，比如 gb、de、jp
ENGINES = {
    "chatgpt": "/v1/ai_search/get/chatgpt_answer",
    "gemini": "/v1/ai_search/get/gemini_answer",
    "perplexity": "/v1/ai_search/get/perplexity_answer",
    "copilot": "/v1/ai_search/get/copilot_answer",
    "ai_mode": "/v1/ai_search/get/google_ai_mode_answer",
    "ai_overview": "/v1/ai_search/get/google_ai_overview",
}
TAKES_COUNTRY = {"chatgpt", "gemini", "ai_mode", "ai_overview"}

def answer(engine, question):
    params = {"query": question}
    if engine in TAKES_COUNTRY:
        params["country"] = COUNTRY
    for _ in range(3):
        try:
            r = requests.get("https://api.okdata.online" + ENGINES[engine], params=params, timeout=300,
                             headers={"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"})
        except requests.Timeout:
            continue                          # 同样的参数再调一次，会接着取没等到的回答
        body = r.json()
        if r.ok:
            return body["data"]["item"]
        if body.get("code") == "not_found":   # 这次搜索 Google 没给 AI 概览
            return None
        if body.get("retry") != "yes":
            raise RuntimeError(body.get("message_zh") or body.get("message"))
        time.sleep(body.get("retry_after_seconds") or 20)
    return None

pattern = re.compile("|".join(map(re.escape, NAMES)), re.I)
rows = []
for q in QUESTIONS:
    for e in ENGINES:
        item = answer(e, q) or {}
        text = item.get("ai_overview") or ""
        hit = pattern.search(text)
        sites = [urlparse(o.get("url") or "").netloc for o in item.get("organic") or []]
        rows.append({"question": q, "engine": e, "mentioned": bool(hit),
                     "first_offset": hit.start() if hit else "", "cited": len(sites),
                     "cited_sites": "; ".join(sorted(set(sites))), "answer": text})

with open("ai_answers.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
```

`answer` 这一列留着：过一个月再看，能看出 AI 对你的说法有没有变。问题多的话，六家可以并行跑。

## 费用

| 跑法 | 调用次数 | 费用 |
|---|---|---|
| 1 个问题问六家各一次 | 6 | $0.015 |
| 20 个问题问六家，每周一次 | 120 | $0.30 |
| 同上，跑 4 周 | 480 | $1.20 |

## 其他办法

只关心 Google，而且只关心指向自己网站的链接，用 Search Console 的生成式 AI 效果报告就行，免费。只查三五个问题，自己在各家 App 里问一遍、截图存档也够了。要几十个问题、几家 AI 和几个国家一起比，还要留历史看变化，再用接口批量跑。

想看国内买家会问的豆包、DeepSeek、Kimi、千问，见[豆包、DeepSeek 那篇](/zh/answers/brand-in-ai-answers/)。所有 AI 都在 [AI 搜索接口](/zh/apis/ai_search/)里，完整做法见 [AI 搜索露出监测](/zh/solutions/ai-visibility/)。

## 用到的接口

- [ChatGPT 回答](https://okdata.online/zh/apis/ai_search/chatgpt/answers/get/) `ai_search.chatgpt.answers.get`：$0.0025/次
- [Gemini 回答](https://okdata.online/zh/apis/ai_search/gemini/answers/get/) `ai_search.gemini.answers.get`：$0.0025/次
- [Perplexity 回答](https://okdata.online/zh/apis/ai_search/perplexity/answers/get/) `ai_search.perplexity.answers.get`：$0.0025/次
- [Microsoft Copilot 回答](https://okdata.online/zh/apis/ai_search/copilot/answers/get/) `ai_search.copilot.answers.get`：$0.0025/次
- [Google AI 模式回答](https://okdata.online/zh/apis/ai_search/google_ai_mode/answers/get/) `ai_search.google_ai_mode.answers.get`：$0.0025/次
- [Google AI 概览](https://okdata.online/zh/apis/ai_search/google_ai_overview/answers/get/) `ai_search.google_ai_overview.answers.get`：$0.0025/次

## 更多AI 搜索内容

- [AI 搜索 API](https://okdata.online/zh/apis/ai_search/)
- [怎么查自己的品牌在豆包、DeepSeek 的回答里有没有被提到？](https://okdata.online/zh/answers/brand-in-ai-answers/)

## 资料来源

这个问题出现过的地方（读取于 2026-12-25）：

- https://support.google.com/webmasters/thread/382358989/is-there-any-way-to-identify-traffic-coming-from-ai-mode-or-ai-overview?hl=en
- https://support.google.com/webmasters/thread/480197413/ai-overview-position-when-do-links-and-the-block-count?hl=en

更新于 2026-12-25
