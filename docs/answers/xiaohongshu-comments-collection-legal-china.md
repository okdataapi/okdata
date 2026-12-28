Canonical page: https://okdata.online/answers/xiaohongshu-comments-collection-legal-china/

# Is collecting Xiaohongshu comments legal under China's personal information law?

> General information, not legal advice: how China's PIPL treats public Xiaohongshu and Douyin comments and information people made public, and how to collect less.

**Short answer: **China's PIPL lets you handle personal information that people made public themselves, but only within a reasonable scope, not where the person has clearly refused, and with consent where the handling significantly affects them. This is general information, so check your project with a lawyer. For aggregate research the lower-risk pattern is to keep comment text without identities: Xiaohongshu comments cost $0.06 a page on okdata, and a fields filter leaves authors out.

The question comes up whenever someone plans a study of what Xiaohongshu users say about a product, a city or a policy. A V2EX thread asks it in exactly those words: [is scraping Xiaohongshu comments legal?](https://www.v2ex.com/t/1138599) What follows is general information about the law, not legal advice.

## What the law says

The Personal Information Protection Law ([full text on the CAC site](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm)) is the main reference:

- **Article 4.** Personal information is any information about an identified or identifiable person; properly anonymised information is not. A comment with a nickname, avatar and IP location can identify someone.
- **Article 13(6) and Article 27.** You may handle information a person made public themselves, or that was otherwise lawfully made public, within a reasonable scope, unless the person clearly refuses. Where the handling significantly affects their rights, you need consent.
- **Article 3.** The law also reaches handling outside China when it analyses the behaviour of people in China, which matters for overseas researchers.
- **Articles 19 and 51.** Keep data no longer than the purpose needs, and protect it.

Separately from PIPL, platforms have taken data collectors to court for unfair competition, and their user agreements restrict automated collection.

## A lower-risk way to run the study

1. Collect only the fields the research question needs. Comment text, likes and time answer most questions about opinion.
2. Do not build profiles of individual commenters or link their accounts across platforms.
3. Report in aggregate and paraphrase quotes so they cannot be searched back to a person.
4. Set a deletion date for raw data and keep it access-controlled.

```python
import os, requests

URL = "https://api.okdata.online/v1/xiaohongshu/list/note_comments"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

body = requests.get(URL, headers=H, timeout=60, params={
    "id": "6650a1b2000000001e00abcd",
    "fields": "text,likes,published_at",   # no author fields at all
}).json()
comments = body["data"]["items"]
```

The same filter works on [Douyin video comments](/apis/douyin/videos/comments/list/), $0.0025 a page. On [Xiaohongshu note comments](/apis/xiaohongshu/notes/comments/list/), 1,000 comments cost $6.00.

## Where okdata sits

It returns public data, and you never sign in to Xiaohongshu or hand over a cookie or account. It does not decide for you what is a reasonable scope for your purpose; you are the one handling the data, so the PIPL questions above are yours to answer with counsel and, for academic work, your ethics review. If your study needs consent anyway, a survey or interviews may serve it better. For turning comments into themes without identities, see [word-of-mouth research](/solutions/word-of-mouth/).

## Endpoints used

- [Xiaohongshu note comments](https://okdata.online/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.notes.comments.list`: $0.06 per call · about 10 comments per page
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
- [How much does it cost to collect 1,000 comments from TikTok, YouTube or Douyin?](https://okdata.online/answers/social-media-comments-cost-per-1000/)
- [How do I connect Douyin, Xiaohongshu and WeChat data in WorkBuddy?](https://okdata.online/answers/workbuddy-douyin-xiaohongshu-wechat-data/)
- [How do I install Xiaohongshu, Douyin and WeChat data skills in OpenClaw?](https://okdata.online/answers/openclaw-xiaohongshu-douyin-skill/)
- [How do I get Douyin, Xiaohongshu and WeChat data into Qwen?](https://okdata.online/answers/qwen-douyin-xiaohongshu-data/)
- [How can Doubao read Douyin and Xiaohongshu data?](https://okdata.online/answers/doubao-douyin-xiaohongshu-data/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://www.v2ex.com/t/1138599

Updated 2026-11-12
