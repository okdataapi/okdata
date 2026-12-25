Canonical page: https://okdata.online/answers/xiaohongshu-trending-topics-by-category/

# How do I get Xiaohongshu (RedNote) trending topics and notes by category or industry from outside China?

> Xiaohongshu's hot topics list has no category filter. How to get one industry's trending topics and notes as data from abroad: PGY trending notes, hashtag pages, prices, code.

**Short answer: **Through okdata, from any country and with no Xiaohongshu account: the hot topics list costs $0.035 a call for about 20 topics, and PGY's trending notes $0.045 a call for about 34 notes with reads, likes and saves. No endpoint takes a category or industry parameter, so you narrow by words: PGY trending notes take a Chinese keyword such as 护肤 (skincare), and topic notes return the hottest notes under one hashtag page. A daily snapshot of hot topics plus the top notes under 5 hashtags costs $6.30 a month.

An agency in London sends a skincare client a note every Monday on what Chinese consumers are excited about. Xiaohongshu (RedNote) is where those trends show up first, but the app has no export and its hot topics list mixes every subject. The list for Nov 16 opened with an Egyptian-pharaoh ice cream, a fictional character's backstory and a TV drama plot; a Labrador knocking over a guzheng was sixth. None of its 20 entries was about beauty.

So "by category" is something you build. None of the endpoints below has a category or industry parameter. What works is a short list of Chinese words for your industry, the few hashtag pages your category gathers around, and an LLM to sort the general list.

## The easy route: ask an agent

Connect once: add https://api.okdata.online/mcp as an MCP server in Claude, Cursor or another client (steps on the [MCP page](/mcp/)), or give your agent the one-sentence setup in [agents.md](/agents.md). Then ask in plain words:

- "Show Xiaohongshu's trending notes about 护肤 (skincare) from the last 7 days. Translate the titles and list reads, likes and saves."
- "Get today's Xiaohongshu hot topics, translate them, and keep only the ones about beauty, food or travel."
- "For the hashtag page in this link, get its views and its 10 hottest notes, and summarise them in English."

The agent picks the endpoint, writes the Chinese query and translates the answer. For an agent that runs on a server abroad, see [Xiaohongshu data for AI agents outside China](/answers/xiaohongshu-data-for-agents-outside-china/).

## What each endpoint lets you narrow

| Endpoint | How to narrow it | What comes back | Price |
|---|---|---|---|
| [Hot topics](/apis/xiaohongshu/trends/list/) | It can't be narrowed; tag the topics yourself | About 20 topics with rank, heat and a search link | $0.035 |
| [PGY trending notes](/apis/xiaohongshu/pgy/notes/trending/) | `query` words, `board`, `window` (3d, 7d, 14d or 30d), `type` (image or video) | About 34 notes a page with reads, likes, saves, comments and the creator's followers | $0.045 |
| [Topic notes](/apis/xiaohongshu/topics/notes/list/) | One hashtag page ID | The 10 or so hottest notes under it, with full text | $0.035 |
| [Topic detail](/apis/xiaohongshu/topics/get/) | One hashtag page ID | The page's views and how many people it says are discussing it | $0.022 |
| [Note search](/apis/xiaohongshu/notes/search/) | Words, `sort=popular` | About 20 notes a page | $0.045 |

PGY (蒲公英) is Xiaohongshu's marketplace where brands book creators, and its content square ranks trending notes. Its eight `board` values are commercial purposes, not industries: `hot` (the default), `seeding` for product seeding, `shop_hot` and `shop_promo` for e-commerce, `pgy` for sponsored notes, `leads`, `direct_seeding` and `app_promo`. For a consumer brand, `query` does the category work: 护肤 for skincare, 彩妆 for makeup, 咖啡 for coffee, 露营 for camping, 宠物 for pets. The words are matched against the whole note.

## A month of one industry, priced

The job: a snapshot of the hot topics every day, the hottest notes under 5 hashtag pages every day, the views of those pages once a week, and PGY trending notes for 3 industry words once a week.

| Task | Calls | Cost |
|---|---|---|
| Hot topics, once a day for 30 days | 30 | $1.05 |
| Hottest notes under 5 hashtag pages, daily | 150 | $5.25 |
| Views of the 5 hashtag pages, weekly | 20 | $0.44 |
| PGY trending notes for 3 words, 7-day window, weekly | 12 | $0.54 |
| The month | 212 | $7.28 |

You pay per call, with no subscription. Every endpoint has its own price, shown on its page, and a new key comes with $0.20 of credit.

## Code

```python
import os, requests

API = "https://api.okdata.online"
H = {"Authorization": f"Bearer {os.environ['OKDATA_API_KEY']}"}

def get(path, **params):
    body = requests.get(API + path, headers=H, params=params, timeout=60).json()
    if body["code"] != "ok":
        raise RuntimeError(f"{body['code']}: {body['message']}")
    return body["data"]["items"]

# 1. Trending notes for one industry word over the last 7 days
for n in get("/v1/xiaohongshu/trending/pgy_notes", query="护肤", window="7d",
             fields="title,url,metrics.views,metrics.likes,metrics.favorites,author.followers")[:10]:
    print(n["metrics"]["views"], n["metrics"]["favorites"], n["title"])

# 2. The hottest notes under the hashtag pages you follow (24-character IDs from hashtag links)
for topic_id in ["5ee1c0a110694c00010b4ae9"]:
    notes = get("/v1/xiaohongshu/list/topic_notes", id=topic_id, fields="title,text,url,metrics.likes")
    print(topic_id, len(notes), "notes")

# 3. Today's hot topics, for an LLM to tag by industry
topics = get("/v1/xiaohongshu/list/trends", fields="rank,name,heat")
print([t["name"] for t in topics])
```

## Free, in English, without a key

- The [Xiaohongshu hot topics board](/tools/hot-search/xiaohongshu/) shows today's list with each entry in English and the Chinese beside it.
- The [weekly digest](/reports/) picks the stories that stayed longest on China's hot lists, translated, with where they ranked.
- The [china-trends repository](https://github.com/okdataapi/china-trends) keeps a CSV of the Xiaohongshu list for every day since Nov 12, 2026, with a machine-translated `name_en` column; check the Chinese before quoting it. Give a month of it to an LLM with your category's definition and you have a category history without running a scraper.

## Things that trip people up

- Hot topics come back as names with a search link, not hashtag page IDs. To see the notes behind a hot topic, run note search on its name with `sort=popular`. Topic notes and topic detail need the 24-character ID from a hashtag's link, which you copy once for each hashtag you follow.
- A PGY board never goes past its top 100 notes, with or without words, so a narrow word over 3 days may return only a few.
- PGY trending notes carry reads, which public Xiaohongshu pages don't show, but only titles, no note text. Topic notes carry the full text and no reads.
- Search in Chinese. 护肤 finds far more than "skincare".
- Neither list keeps history. Store each day's answer with its `meta.fetched_at` time, or start from the CSVs.

## Related answers

- What the hot topics list is, and how it differs from the hot searches in the app's search box: [Xiaohongshu hot topics API](/answers/xiaohongshu-hot-topics-api/).
- The creators behind the trending notes, with their rates: [PGY creator data](/answers/xiaohongshu-pgy-creator-data-api/).
- Every new note for your industry's keywords: [keyword monitoring](/answers/xiaohongshu-keyword-monitoring-new-notes/).

A Chinese-speaking colleague with the app can scroll the same lists for free, which is enough for a one-off look. The data route pays off when you need the same view every week, in English, in a spreadsheet or a report.

## Endpoints used

- [Xiaohongshu hot topics](https://okdata.online/apis/xiaohongshu/trends/list/) `xiaohongshu.trends.list`: $0.035 per call · about 20 board entries per page
- [Xiaohongshu PGY trending notes](https://okdata.online/apis/xiaohongshu/pgy/notes/trending/) `xiaohongshu.pgy.notes.trending`: $0.045 per call · about 34 notes per page
- [Xiaohongshu topic notes](https://okdata.online/apis/xiaohongshu/topics/notes/list/) `xiaohongshu.topics.notes.list`: $0.035 per call · about 10 notes per page
- [Xiaohongshu topic detail](https://okdata.online/apis/xiaohongshu/topics/get/) `xiaohongshu.topics.get`: $0.022 per call
- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How do I build a swipe file of high-performing Xiaohongshu (RedNote) notes to find topics and study what works?](https://okdata.online/answers/xiaohongshu-viral-notes-library/)
- [How can an AI agent outside China read Xiaohongshu instead of being sent to RedNote?](https://okdata.online/answers/xiaohongshu-data-for-agents-outside-china/)
- [Is there an API for Xiaohongshu trending topics?](https://okdata.online/answers/xiaohongshu-hot-topics-api/)
- [What do view=compact and fields= do, and do they change the price?](https://okdata.online/answers/api-view-fields-params/)
- [How can a university outside China see what Chinese students say about it on Xiaohongshu (RedNote) and Zhihu?](https://okdata.online/answers/chinese-students-university-xiaohongshu-zhihu/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

Where people asked this (read 2026-11-18): 

- https://github.com/DanielZhong24/chinese-bottle-collage/issues/2
- https://github.com/tamnd/xiaohongshu-cli/issues/12
- https://github.com/newsnext/newsnow/issues/289
- https://github.com/FL2744/SUGAR/issues/8

Updated 2026-11-18
