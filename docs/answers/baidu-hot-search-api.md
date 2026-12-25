Canonical page: https://okdata.online/answers/baidu-hot-search-api/

# Is there an API for Baidu's hot search list, with heat values?

> Baidu hot search, the top 50 rising searches in China, with rank, heat and search link, no page parsing. A real run from 29 November 2026, price, and how to archive it hourly.

**Short answer: **Yes. okdata's Baidu hot search returns the roughly 50 searches on Baidu's board right now, with rank, heat value and the Baidu search link, for $0.0025 a call. Hourly polling costs $0.06 a day, about $1.80 a month.

Baidu is still China's default search engine, and its hot search board (百度热搜) shows the 50 queries rising fastest across the country. It leans more toward news, policy and everyday life than Weibo's celebrity-heavy list, so analysts, newsrooms and SEO teams watching China use it as a read on mainstream attention. Baidu offers no API for the board, and scripts that parse the page break whenever the layout changes.

## What you get

Call [Baidu hot search](/apis/baidu/trends/list/) with no parameters and the full board comes back:

- `rank`: 1 to 50
- `name`: the search term, in Chinese
- `heat`: the heat index Baidu shows
- `url`: the Baidu results page for the term

It is a shared snapshot at most 10 minutes old. You can preview it on the [live Baidu hot search page](/tools/hot-search/baidu/).

## A real run

On 29 November 2026 one call returned 50 entries for $0.002. The top term, about a civil-service exam candidate who filed over 700 fake registrations to crowd out rivals, had a heat of 7,809,124; second place had 7,713,805 and 50th had 3,140,340. Three of the 50 entries (ranks 1, 5 and 40) were about the national civil-service exam, held that day. One story often appears as several terms, so group by event before counting.

## Archiving it hourly

| Need | Endpoint | Price |
|---|---|---|
| Baidu hot search | [Baidu hot search](/apis/baidu/trends/list/) | $0.0025 |
| Several Chinese boards at once | [All hot lists](/apis/all/trends/list/) | $0.035 |

Call once an hour and store `rank`, `name`, `heat` and the time. A week of that gives you a heat curve per term and shows which stories burned out in an hour and which held all day. The Chinese terms translate well with any LLM, so an English morning digest is one more step. To compare Baidu with Weibo, Zhihu and Douyin, use the combined endpoint or read [China's hot lists from one API](/answers/china-hot-lists-one-api/). New accounts get free credit.

## Endpoints used

- [Baidu hot search](https://okdata.online/apis/baidu/trends/list/) `baidu.trends.list`: $0.0025 per call · about 50 board entries per page
- [All hot lists in one call](https://okdata.online/apis/all/trends/list/) `all.trends.list`: $0.035 per call · about 400 board entries per page

## More about Baidu

- [Baidu API](https://okdata.online/apis/baidu/)
- [Trending topics API](https://okdata.online/roles/trends-list/)
- [Baidu hot search: today’s list](https://okdata.online/tools/hot-search/baidu/)

## Sources

Where people asked this (read 2026-11-29): 

- https://okdata.online/zh/apis/baidu/trends/list/

Updated 2026-11-29
