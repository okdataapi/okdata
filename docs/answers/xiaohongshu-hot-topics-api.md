Canonical page: https://okdata.online/answers/xiaohongshu-hot-topics-api/

# Is there an API for Xiaohongshu trending topics?

> Get the hot topics Xiaohongshu (RedNote) is pushing to creators right now, with heat scores, through an API, and how that differs from the in-app search hot list.

**Short answer: **Yes. The okdata Xiaohongshu hot topics endpoint returns the topics Xiaohongshu currently suggests to creators, each with a heat score, about 20 per call at $0.035; a daily snapshot for a month costs $1.05. It is the creator inspiration list, not the in-app search hot list, so pair it with note search to see what is actually being posted.

A content team plans next week's Xiaohongshu posts every Monday and wants to start from what the platform is pushing, not from guesses. The creator center shows suggested hot topics inside the app, but there is no export, and copying them into a planning doc every week is tedious. The hot topics endpoint gives you that list as data, ready for the planning doc.

## What the endpoint returns

[Xiaohongshu hot topics](/apis/xiaohongshu/trends/list/) returns the hot topics Xiaohongshu suggests to creators right now. Each row has a `rank`, the topic `name`, a `heat` score and a `url` that opens a Xiaohongshu search for that topic. One call returns about 20 topics; follow `page.next_cursor` for more if the list continues.

Be clear about what it is: the creator inspiration feed, the topics Xiaohongshu wants creators to write about. It is not the "hot search" list in the app's search box, and it is not a list of trending notes.

## From topic to notes

To see how a topic is landing, search it:

1. Pull the hot topics.
2. For the topics that fit your brand, call [note search](/apis/xiaohongshu/notes/search/) with `sort=popular` to see the notes already doing well, or `sort=latest` to see how crowded it is.

| Weekly plan | Calls | Cost |
|---|---|---|
| Hot topics, 1 page | 1 | $0.035 |
| 5 chosen topics, 1 search page each | 5 | $0.225 |
| Per week | 6 | $0.26 |

## Example

```bash
curl -s "https://api.okdata.online/v1/xiaohongshu/list/trends" \
  -H "Authorization: Bearer $OKDATA_API_KEY" | jq -r '.data.items[] | "\(.rank)\t\(.heat)\t\(.name)"'
```

## History and limits

- There is no history endpoint. If you want to see how topics rise and fall, store a snapshot every day with its `meta.fetched_at` time. Thirty daily snapshots cost $1.05.
- The list reflects what Xiaohongshu shows at the time of the call. It changes during the day.
- Heat scores are Xiaohongshu's own numbers and are only comparable within the same list.

## Alternatives

The creator center in the app is free and fine for a person checking once a week. Douyin's and Weibo's hot search boards are covered too ([Douyin hot search](/apis/douyin/trends/list/)) if you plan across platforms. For a full topic-planning routine, see [trend research](/solutions/trend-research/).

## Endpoints used

- [Xiaohongshu hot topics](https://okdata.online/apis/xiaohongshu/trends/list/) `xiaohongshu.trends.list`: $0.035 per call · about 20 board entries per page
- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How can an AI agent outside China read Xiaohongshu instead of being sent to RedNote?](https://okdata.online/answers/xiaohongshu-data-for-agents-outside-china/)
- [How do I build a swipe file of high-performing Xiaohongshu (RedNote) notes to find topics and study what works?](https://okdata.online/answers/xiaohongshu-viral-notes-library/)
- [How do I get Xiaohongshu (RedNote) trending topics and notes by category or industry from outside China?](https://okdata.online/answers/xiaohongshu-trending-topics-by-category/)
- [What do view=compact and fields= do, and do they change the price?](https://okdata.online/answers/api-view-fields-params/)
- [How can a university outside China see what Chinese students say about it on Xiaohongshu (RedNote) and Zhihu?](https://okdata.online/answers/chinese-students-university-xiaohongshu-zhihu/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/newsnext/newsnow/issues/19
- https://github.com/fxbin/TopicEye/issues/215

Updated 2026-11-12
