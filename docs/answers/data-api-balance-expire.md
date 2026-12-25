Canonical page: https://okdata.online/answers/data-api-balance-expire/

# Does prepaid data API balance expire if I don't use it?

> Whether prepaid balance for a social data API expires, what to ask any vendor before topping up, and how long a small balance lasts for Weibo or Xiaohongshu jobs.

**Short answer: **On okdata it does not: money you top up stays on the account until you spend it, with no monthly reset. That suits occasional jobs, such as a quarterly check of 200 Xiaohongshu searches ($9.00) or saving the Weibo hot search list every hour for a year ($21.90). Many other APIs do expire credits, so ask before you top up anywhere.

The worry is reasonable. Developers on V2EX have been caught out when [AI API credits expired](https://www.v2ex.com/t/1099592) before they were used, and plan-based data tools reset unused quota every month. For a team that buys social data a few times a year, expiry rules can matter more than the price.

## How it works here

- Your balance is in US dollars and stays until you spend it. There is no plan, no monthly fee and no reset.
- Each call takes its price from the balance, including an empty or failed answer that reached the platform; calls refused before that take nothing.
- A new key starts with $0.20 to try things.

## How long a small balance lasts

| Job | Endpoint | Calls | Cost |
|---|---|---|---|
| Quarterly brand check, 200 searches | [Xiaohongshu note search](/apis/xiaohongshu/notes/search/) | 200 | $9.00 |
| Same check, four quarters | Xiaohongshu note search | 800 | $36.00 |
| Weibo hot search saved hourly for a year | [Weibo hot search](/apis/weibo/trends/list/) | 8,760 | $21.90 |

Because nothing expires, topping up once for a year of occasional work is fine; you do not have to spend it by a deadline.

## Check what is left

```bash
# Balance and your key's rate limit
curl -s "https://api.okdata.online/v1/account" -H "Authorization: Bearer $OKDATA_API_KEY"

# Every call also reports the balance after it
curl -s "https://api.okdata.online/v1/weibo/list/trends" -H "Authorization: Bearer $OKDATA_API_KEY" \
  | jq '.meta.billing'
```

## Questions to ask any vendor before topping up

1. Does paid balance expire, and after how long?
2. Do bonus or promotional credits have their own, shorter expiry, and are they spent first?
3. Does an unused monthly quota roll over, or reset?
4. Can unused balance be refunded, and how?

On okdata, top-ups are final under the [terms of service](/terms/): unused balance is not refunded, which is the other side of it never expiring. If you plan a large top-up and want to talk it through, ask hello@okdata.online first. Everything about prices and what is never charged is on the [pricing page](/pricing/).

## Endpoints used

- [Weibo hot search](https://okdata.online/apis/weibo/trends/list/) `weibo.trends.list`: $0.0025 per call · about 50 board entries per page
- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page

## More about Weibo

- [Weibo API](https://okdata.online/apis/weibo/)
- [Weibo API in Python: search, profiles and hot search (2026)](https://okdata.online/guides/weibo-api-python/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [Can I connect ChatGPT to Douyin or Xiaohongshu data?](https://okdata.online/answers/chatgpt-douyin-xiaohongshu-data/)
- [What should a social media monitoring job cost per month?](https://okdata.online/answers/social-listening-monthly-budget/)
- [What do view=compact and fields= do, and do they change the price?](https://okdata.online/answers/api-view-fields-params/)
- [How can a university outside China see what Chinese students say about it on Xiaohongshu (RedNote) and Zhihu?](https://okdata.online/answers/chinese-students-university-xiaohongshu-zhihu/)
- [How do I build a bot that posts an AI summary of China's hot search lists every morning?](https://okdata.online/answers/ai-hot-search-digest-bot/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

Where people asked this (read 2026-11-12): 

- https://www.v2ex.com/t/1099592
- https://www.v2ex.com/t/929295

Updated 2026-11-12
