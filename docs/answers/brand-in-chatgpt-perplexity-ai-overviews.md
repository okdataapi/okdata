Canonical page: https://okdata.online/answers/brand-in-chatgpt-perplexity-ai-overviews/

# How do I check if ChatGPT, Perplexity or Google AI Overviews mention my brand?

> Ask ChatGPT, Gemini, Perplexity, Copilot and Google's AI Mode and AI Overviews what your buyers ask, then find your brand and the pages each answer cites. A Dec 25 test, code and cost.

**Short answer: **Use okdata's AI search endpoints to put your buyers' questions to ChatGPT, Gemini, Perplexity, Microsoft Copilot and Google AI Mode, or to read the AI Overview Google shows for a search, and look for your brand in each answer and in the pages it cites; each call is one fresh answer for $0.0025. On December 25 we asked all six which robot vacuum is best for pet hair: all six named Roborock, four named Dreame, and only Perplexity named Ecovacs. Asked about power stations for camping, five put the Anker SOLIX C1000 first and two mentioned EcoFlow. Each time one review site turned up in five of the six answers: Forbes Vetted for the vacuums, OutdoorGearLab for the power stations.

More buyers now ask ChatGPT or Perplexity which product to get, and Google often answers a search with an AI Overview before the first link. Whether your brand is in those answers, and which pages they were built from, decides whether that attention reaches you.

Search Console's generative AI performance report, open to every site since 31 August 2026, counts clicks and impressions of links to your pages in AI Overviews and AI Mode, by page, country, date and device. It lists no searches, says nothing about an answer that names you without linking you, and has no data from ChatGPT, Perplexity, Copilot or the Gemini app. To know what the answers say, you need the answers.

## A test: two buyer questions, six engines

On the morning of December 25 we asked each engine two questions in English, from the US, once each. Twelve answers cost $0.03.

"What is the best robot vacuum for pet hair?"

| Engine | Brands named | Named first | Pages cited |
|---|---|---|---|
| ChatGPT | 2 | Dreame L60 Ultra PE | 5 |
| Gemini | 5 | Dreame L60 Ultra PE | 3 |
| Perplexity | 3 | Roborock Saros Z70 | 10 |
| Microsoft Copilot | 5 | Shark AI Ultra | 5 |
| Google AI Mode | 4 | Shark AI Ultra | 2 |
| Google AI Overview | 4 | Dreame L60 Ultra PE | 6 |

"What's the best portable power station for camping?"

| Engine | Brands named | Named first | Pages cited |
|---|---|---|---|
| ChatGPT | 3 | Anker SOLIX C1000 Gen 2 | 4 |
| Gemini | 3 | Jackery Explorer 2000 v2 | 3 |
| Perplexity | 3 | Anker SOLIX C1000 Gen 2 | 10 |
| Microsoft Copilot | 4 | Anker SOLIX C1000 Gen 2 | 3 |
| Google AI Mode | 3 | Anker SOLIX C1000 Gen 2 | 2 |
| Google AI Overview | 3 | Anker SOLIX C1000 Gen 2 | 1 |

What stood out:

- **Brands come and go between engines.** Roborock was the only vacuum brand all six named. Ecovacs appeared only in Perplexity's answer and Eufy only in Gemini's. For power stations, Jackery and Anker were in all six, Bluetti in four, and EcoFlow only in Perplexity's and Copilot's.
- **One review page feeds most answers.** Forbes Vetted's pet-hair roundup was cited by every engine except ChatGPT; OutdoorGearLab's power station tests by every engine except the AI Overview. Vacuum Wars was behind four of the vacuum answers. If your product is not on the page every engine reads, start there.
- **Engines cite very differently.** Perplexity wrote the shortest answers, about 440 characters, and cited 10 pages each time. Google AI Mode wrote the longest of the twelve, about 6,600 characters on vacuums, cited 2 pages each time and linked most of the products it named to Google Shopping.
- **Shopping listings are part of the answer.** ChatGPT's answers carried product cards with a price and a store: Walmart and Dreame's own shop for the vacuums, B&H Photo and Bluetti's US store among those for the power stations.

## What one call returns

Each engine has its own endpoint: [ChatGPT answer](/apis/ai_search/chatgpt/answers/get/), [Gemini answer](/apis/ai_search/gemini/answers/get/), [Perplexity answer](/apis/ai_search/perplexity/answers/get/), [Microsoft Copilot answer](/apis/ai_search/copilot/answers/get/), [Google AI Mode answer](/apis/ai_search/google_ai_mode/answers/get/) and [Google AI Overview](/apis/ai_search/google_ai_overview/answers/get/). All take `query`, the question as a person would type it. ChatGPT, Gemini, AI Mode and AI Overview also take `country`, since answers differ by country (US when you leave it out), and the AI Overview endpoint takes `language` as well. Every call asks fresh. You get:

- `ai_overview`: the whole answer in Markdown;
- `organic`: the pages the answer cites or links, in its order, with `title`, `url` and `source`;
- `ext`: when it answered, the country it was asked from, whether ChatGPT searched the web for this answer (`web_search_triggered`) and which Gemini model answered (`model`).

In this test Perplexity answered in under a minute, the AI Overview in one to two minutes, Copilot, Gemini and AI Mode in about two to three, and ChatGPT in about five. Set your client timeout to 300 seconds. If an answer is not ready in time, the same call made again within 15 minutes picks it up instead of asking anew. Google shows an AI Overview on some searches only; when there is none for yours, the call returns `not_found`.

## Counting a mention properly

1. **Search every name you go by.** Product lines often stand alone: Deebot for Ecovacs, Roomba for iRobot, SOLIX for Anker. Search without case: ChatGPT and Google wrote BLUETTI in capitals.
2. **A mention is not a pick.** Gemini and Copilot named five vacuum brands each. Copilot opened with one product; Gemini opened with a table of picks by use case. Note whether you are the first pick, a pick for one use case, or only in a warning.
3. **Record the position and the sources.** The character offset of your first mention shows movement better than yes or no. Check too whether your site or your store listing is among the cited pages.
4. **Ask from every market you sell in, more than once.** Answers differ by country and change from one ask to the next.
5. **Ask the way buyers ask.** A question that names your brand will always mention it.

## Code for a weekly run

```python
import os, csv, re, time, requests
from urllib.parse import urlparse

NAMES = ["Roborock"]          # your brand and the product lines people use on their own
QUESTIONS = ["What is the best robot vacuum for pet hair?", "Which robot vacuum is best for a small apartment?"]
COUNTRY = "us"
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
            continue                          # the same call made again picks up a late answer
        body = r.json()
        if r.ok:
            return body["data"]["item"]
        if body.get("code") == "not_found":   # no AI Overview for this search
            return None
        if body.get("retry") != "yes":
            raise RuntimeError(body.get("message"))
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

Keep the `answer` column: read a month later, it shows whether the engines describe you differently. With many questions, run the engines in parallel threads.

## Cost

| Run | Calls | Cost |
|---|---|---|
| One question to all six engines | 6 | $0.015 |
| 20 questions to all six, once a week | 120 | $0.30 |
| The same for four weeks | 480 | $1.20 |

## When you do not need this

- If you only care about Google, and only about links to your own site, the generative AI performance report in Search Console is free.
- For a handful of questions, asking in each app and saving screenshots is enough. The API pays off when you follow dozens of questions across engines and countries and want the history.
- For buyers in China, ask DeepSeek, Doubao, Kimi and Qwen instead: see [checking Chinese AI assistants](/answers/brand-in-ai-answers/). Every assistant is on the [AI search API](/apis/ai_search/) page, and the whole workflow is on [AI search visibility](/solutions/ai-visibility/).

## Endpoints used

- [ChatGPT answer](https://okdata.online/apis/ai_search/chatgpt/answers/get/) `ai_search.chatgpt.answers.get`: $0.0025 per call
- [Gemini answer](https://okdata.online/apis/ai_search/gemini/answers/get/) `ai_search.gemini.answers.get`: $0.0025 per call
- [Perplexity answer](https://okdata.online/apis/ai_search/perplexity/answers/get/) `ai_search.perplexity.answers.get`: $0.0025 per call
- [Microsoft Copilot answer](https://okdata.online/apis/ai_search/copilot/answers/get/) `ai_search.copilot.answers.get`: $0.0025 per call
- [Google AI Mode answer](https://okdata.online/apis/ai_search/google_ai_mode/answers/get/) `ai_search.google_ai_mode.answers.get`: $0.0025 per call
- [Google AI Overview for a search](https://okdata.online/apis/ai_search/google_ai_overview/answers/get/) `ai_search.google_ai_overview.answers.get`: $0.0025 per call

## More about AI search

- [AI search API](https://okdata.online/apis/ai_search/)
- [How do I check if DeepSeek, Doubao or Kimi mention my brand?](https://okdata.online/answers/brand-in-ai-answers/)

## Sources

Where people asked this (read 2026-12-25): 

- https://support.google.com/webmasters/thread/382358989/is-there-any-way-to-identify-traffic-coming-from-ai-mode-or-ai-overview?hl=en
- https://support.google.com/webmasters/thread/480197413/ai-overview-position-when-do-links-and-the-block-count?hl=en

Updated 2026-12-25
