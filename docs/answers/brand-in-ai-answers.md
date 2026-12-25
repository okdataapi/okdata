Canonical page: https://okdata.online/answers/brand-in-ai-answers/

# How do I check if DeepSeek, Doubao or Kimi mention my brand?

> Ask DeepSeek, Doubao, Qwen and Kimi what Chinese buyers ask, then find your brand and the pages each answer cites. In a Dec 11 test DeepSeek cited English reviews, Doubao Douyin videos. Code and cost.

**Short answer: **Ask the assistants the questions Chinese buyers ask, in Chinese, and look for your brand in the answers. The okdata AI search endpoints return one fresh answer from Doubao, DeepSeek, Kimi, Yuanbao, Qwen or Baidu AI, with the web pages it cites, for $0.028 a call ($0.035 for DeepSeek). On December 11 we asked three of them for running shoe recommendations: DeepSeek and Qwen named ASICS first, Doubao opened with Chinese brands, and DeepSeek cited English review sites such as RunRepeat while Doubao cited Douyin videos.

Chinese shoppers increasingly ask an AI assistant before they buy, and in China that means DeepSeek, Doubao (ByteDance), Qwen (Alibaba), Kimi or Tencent's Yuanbao rather than ChatGPT. If you sell there, two things matter: whether your brand is in the answer, and which pages the answer was built from. You can check a few questions by hand in each app, but the answers differ between assistants and change from one ask to the next. Tracking dozens of questions every week means fetching the answers in bulk and searching them for your brand.

## A test: one question, three assistants

On December 11 we asked DeepSeek, Doubao and Qwen the same question in Chinese, 跑步鞋推荐 ("running shoe recommendations"), once each:

| Assistant | Brands named | Named first | Pages cited | What it cited |
|---|---|---|---|---|
| DeepSeek | 7 | ASICS | 14 | English review and health sites (RunRepeat 3, Women's Health 2, GearLab, Marathon Handbook, a doctor's guide), brand sites (adidas 2, ASICS, Mizuno Hong Kong) and the Chinese running app Codoon (2) |
| Doubao | 8 | Xtep | 12 | 10 Douyin videos and 2 nike.com pages |
| Qwen | 6 | ASICS | 4 | Chinese sites: Toutiao, Weibo, Sohu Sports and a running-gear site |

Doubao's entry-level picks were all Chinese brands (Xtep, Li-Ning, Warrior); Brooks, HOKA, ASICS, Nike and Saucony came in its cushioning, support and racing sections. DeepSeek ran 12 searches of its own before answering, and the pages it cited show it read English-language reviews for a question asked in Chinese.

For a global brand that is the useful part: your own English reviews and product pages can end up behind a DeepSeek answer, while Doubao leans on Douyin, so being in Chinese review videos matters there.

## What one call returns

[DeepSeek answer](/apis/ai_search/deepseek/answers/get/), [Doubao answer](/apis/ai_search/doubao/answers/get/), [Qwen answer](/apis/ai_search/qwen/answers/get/) and the Kimi, Yuanbao and Baidu AI endpoints take one parameter, `query`: the question as a person would type it, up to 200 characters. Each call asks fresh with web search on and takes 20 to 90 seconds; Doubao usually takes 1 to 3 minutes. You get:

- `ai_overview`: the full answer in Markdown;
- `organic`: the pages the answer cites, with title, URL and snippet, plus a source name and date where the assistant gives them;
- `related_questions`: follow-ups the assistant suggests;
- `related_searches`: the searches it ran to answer.

All six assistants are on the [AI search API](/apis/ai_search/) page.

For shopping questions Qwen also recommends products. [Qwen product recommendations](/apis/ai_search/qwen/products/list/) returns the Taobao and Tmall items it shows, in order, with title, price, original price, units sold and shop, for $0.06 a call. Asked for robot vacuum recommendations (扫地机器人推荐) early on December 11, it picked four: an Ecovacs T80S Plus, two Narwal models and a Roborock P30 Pro, and one of the Narwals was a refurbished unit from a discount store. Asked again about 40 minutes later, it picked three: a Roborock P30 Pro, a Narwal JX Ultra and a Xiaomi Mijia 7C. Qwen does not show product cards every time, and when it doesn't, the call comes back empty. If you sell on Taobao or Tmall, check whether your product and your store get picked, and check more than once.

## Counting a mention properly

1. **Search every name you go by.** Chinese answers usually write foreign brands in Chinese: ASICS is 亚瑟士, Nike is 耐克, Saucony is 索康尼. Searching only the English name misses most mentions.
2. **A mention is not a recommendation.** A brand can appear in a warning or a comparison. Note whether it sits in the list of picks.
3. **Record the position.** The character offset of the first mention shows movement better than a yes or no.
4. **Ask more than once.** Answers change between calls: Qwen's product picks changed within the hour. Now and then an assistant stalls and replies only with something like 思考过久 ("thought for too long"); the endpoint asks again once by itself and returns an error if it stalls again, so try a few minutes later.
5. **Ask the way buyers ask.** A question that names your brand will always mention it. Use the questions people ask before they have picked one.

## Code for a weekly run

```python
import os, csv, requests
from urllib.parse import urlparse

NAMES = ["ASICS", "Asics", "亚瑟士"]        # every way your brand is written
QUESTIONS = ["跑步鞋推荐", "大体重跑步鞋推荐", "马拉松跑鞋怎么选"]
ASSISTANTS = ["deepseek", "doubao", "qwen"]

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
        hits = [text.find(n) for n in NAMES if n in text]
        sites = [o.get("source") or urlparse(o.get("url") or "").netloc for o in item.get("organic") or []]
        rows.append({
            "question": q, "assistant": a, "chars": len(text),
            "mentioned": bool(hits), "first_offset": min(hits) if hits else "",
            "cited": len(sites), "cited_sources": "; ".join(sorted(set(sites))),
            "answer": text,
        })

with open("ai_answers.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
```

Keep the `answer` column. Read a few weeks later, it shows whether the assistants describe you differently.

## Cost

| Run | Calls | Cost |
|---|---|---|
| One question to DeepSeek, Doubao and Qwen | 3 | $0.091 |
| 20 questions to the three, once a week | 60 | $1.82 |
| The same for four weeks | 240 | $7.28 |

## One test is not a rule

This was one question and one answer per assistant. Run your own category's questions every week, see which sources keep coming back, and put your content where they are. The whole workflow is on [AI search visibility](/solutions/ai-visibility/).

If you only care about a handful of questions, asking them in each app and saving screenshots is enough. The API pays off when you compare several assistants on dozens of questions and want the history.

## Endpoints used

- [DeepSeek answer](https://okdata.online/apis/ai_search/deepseek/answers/get/) `ai_search.deepseek.answers.get`: $0.035 per call
- [Doubao answer](https://okdata.online/apis/ai_search/doubao/answers/get/) `ai_search.doubao.answers.get`: $0.028 per call
- [Qwen answer](https://okdata.online/apis/ai_search/qwen/answers/get/) `ai_search.qwen.answers.get`: $0.028 per call
- [Kimi answer](https://okdata.online/apis/ai_search/kimi/answers/get/) `ai_search.kimi.answers.get`: $0.028 per call
- [Yuanbao answer](https://okdata.online/apis/ai_search/yuanbao/answers/get/) `ai_search.yuanbao.answers.get`: $0.028 per call
- [Baidu AI answer](https://okdata.online/apis/ai_search/baidu/answers/get/) `ai_search.baidu.answers.get`: $0.028 per call
- [Qwen product recommendations](https://okdata.online/apis/ai_search/qwen/products/list/) `ai_search.qwen.products.list`: $0.06 per call

## More about AI search

- [AI search API](https://okdata.online/apis/ai_search/)
- [How do I check if ChatGPT, Perplexity or Google AI Overviews mention my brand?](https://okdata.online/answers/brand-in-chatgpt-perplexity-ai-overviews/)

## Sources

Where people asked this (read 2026-12-11): 

- https://developer.aliyun.com/article/1740674

Updated 2026-12-20
