Canonical page: https://okdata.online/answers/mediacrawler-alternative-paid-api/

# MediaCrawler keeps breaking for me. Is a paid API worth it instead?

> When MediaCrawler's QR login expires or Xiaohongshu comment pulls fail: what the same Xiaohongshu and Douyin jobs cost per call, and when to keep MediaCrawler.

**Short answer: **It is worth it once your time costs more than the data. The jobs people run with MediaCrawler need no login on okdata: 1,000 Xiaohongshu notes from search cost $2.25, 1,000 Xiaohongshu comments $6.00, and 1,000 Douyin comments $0.125. Keep MediaCrawler for platforms this catalog does not cover, or when you are happy to maintain it.

MediaCrawler is a good project, and its issue tracker is an honest record of what browser-based crawling costs: Xiaohongshu QR logins that stop working, comment pulls that end in RetryError a few seconds after login, risk-control warnings on the account. Each of those is an afternoon lost. The question is whether paying per call is cheaper than those afternoons.

## The same jobs, priced

MediaCrawler's main modes map onto endpoints like this:

| MediaCrawler mode | Endpoint | Price | 1,000 items |
|---|---|---|---|
| Xiaohongshu keyword search | [Xiaohongshu note search](/apis/xiaohongshu/notes/search/) | $0.045 / 20 notes | $2.25 |
| Xiaohongshu comments | [Xiaohongshu note comments](/apis/xiaohongshu/notes/comments/list/) | $0.06 / 10 comments | $6.00 |
| Douyin keyword search | [Douyin video search](/apis/douyin/videos/search/) | $0.022 / 7 videos | $3.146 |
| Douyin comments | [Douyin video comments](/apis/douyin/videos/comments/list/) | $0.0025 / 20 comments | $0.125 |
| Creator mode | [Xiaohongshu account notes](/apis/xiaohongshu/users/notes/list/), [Douyin account videos](/apis/douyin/users/videos/list/) | per page | see the endpoint pages |

A typical run, five keywords with ten pages of Xiaohongshu search each and three comment pages on 50 notes, costs $11.25.

## The same pipeline without a browser

```python
import json, os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def get(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body

notes = get("/v1/xiaohongshu/search/notes", query="露营 装备", sort="popular")["data"]["items"]
with open("xhs_comments.jsonl", "w", encoding="utf-8") as out:
    for note in notes[:10]:
        for c in get("/v1/xiaohongshu/list/note_comments", id=note["id"])["data"]["items"]:
            out.write(json.dumps({"note_id": note["id"], **c}, ensure_ascii=False) + "\n")
```

No QR code, no cookie, no Playwright, and each call is charged once however many times we retry it behind the scenes.

## Differences to know before switching

- MediaCrawler can fetch second-level replies; these endpoints return top-level comments with a reply count.
- MediaCrawler also covers Kuaishou, Tieba and Zhihu, which are not in this catalog.
- Anything visible only when logged in is out of scope here. okdata returns public data only.

## When to stay

Stay with MediaCrawler if you need one of those extra platforms, if the volume is so large that per-call pricing adds up to more than your maintenance time, or if learning how the crawler works is the point. Otherwise the [content research guide](/solutions/content-research/) shows a full Xiaohongshu workflow on the API.

## Endpoints used

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Xiaohongshu note comments](https://okdata.online/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.notes.comments.list`: $0.06 per call · about 10 comments per page
- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page
- [Douyin video comments](https://okdata.online/apis/douyin/videos/comments/list/) `douyin.videos.comments.list`: $0.0025 per call · about 20 comments per page

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [How do I install Xiaohongshu, Douyin and WeChat data skills in OpenClaw?](https://okdata.online/answers/openclaw-xiaohongshu-douyin-skill/)
- [How do I get Douyin, Xiaohongshu and WeChat data into Qwen?](https://okdata.online/answers/qwen-douyin-xiaohongshu-data/)
- [How can Doubao read Douyin and Xiaohongshu data?](https://okdata.online/answers/doubao-douyin-xiaohongshu-data/)
- [Can Tencent Yuanbao read Douyin and Xiaohongshu data?](https://okdata.online/answers/yuanbao-douyin-xiaohongshu-data/)
- [How do I use an LLM to find customer pain points in Douyin and Xiaohongshu comments?](https://okdata.online/answers/llm-comment-pain-points-douyin-xiaohongshu/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)

## Sources

Where people asked this (read 2026-11-17): 

- https://github.com/linwenqiang/ai-workbench-3/issues/13
- https://github.com/D-ing-Y/Campus-Recruitment-Agent/issues/1

Updated 2026-11-12
