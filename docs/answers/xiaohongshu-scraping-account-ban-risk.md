Canonical page: https://okdata.online/answers/xiaohongshu-scraping-account-ban-risk/

# Will scraping Xiaohongshu get my account banned?

> Why Xiaohongshu bans or freezes accounts used by scrapers, what the warnings look like, and how to collect public notes and comments without risking any account.

**Short answer: **It can: accounts used by scrapers get rate limited, flagged for automated activity and sometimes banned for good, and the risk grows with volume. The safe way is to keep your accounts out of it; okdata reads public notes and comments without any Xiaohongshu login, at $0.045 per search page and $0.06 per page of comments.

Yes, and it is the most common way these projects end. A brand manager logs a scraper in with the company account to pull comments for a launch report. A few hundred requests later the app shows a warning about automated activity, search stops working, and in the worst cases the account is banned permanently. People report it in open-source scraper issue trackers every month, sometimes after nothing more than viewing notes and saving videos at speed. Nobody outside Xiaohongshu knows exactly where the line is, and it moves.

## Keep accounts out of data collection

The rule that works: never collect data with an account you care about, and preferably with no account at all. okdata fetches public Xiaohongshu data on its side and hands you JSON. You send an API key, never a cookie, so your brand account and your personal account are not involved in any request.

- [Note search](/apis/xiaohongshu/notes/search/): about 20 notes per page for any keyword.
- [Note comments](/apis/xiaohongshu/notes/comments/list/): about 10 comments per page, with likes and reply counts.
- [Note detail](/apis/xiaohongshu/notes/get/): full text and images of one note.

## A launch report, priced

| Step | Calls | Cost |
|---|---|---|
| Find 100 notes about the product | 5 search pages | $0.225 |
| 50 comments on each of the top 20 | 100 comment pages | $6.00 |
| Total | 105 | $6.225 |

No account warm-up, no proxies, no captcha service. Each page is one charge; stop paging and the charges stop.

## Example

```bash
curl -G "https://api.okdata.online/v1/xiaohongshu/list/note_comments" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=6650a1b2000000001e00abcd'
```

The note ID is the 24-character string after `/explore/` in a note link.

## Fair limits

- Only public data. You cannot read anything a logged-out visitor could not see.
- Replies to comments are not returned; each top-level comment carries its reply count.
- Xiaohongshu hides view counts, so `metrics.views` is always null.

## If you still want to scrape yourself

Open-source tools like MediaCrawler are fine for small research jobs. Use a spare account that you can afford to lose, keep the pace slow, run during normal hours, and stop for the day at the first captcha or warning. If the data feeds a weekly report or a product, per-call pricing is usually cheaper than replacing accounts. The [word-of-mouth](/solutions/word-of-mouth/) page shows how a comment report is put together.

## Endpoints used

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Xiaohongshu note comments](https://okdata.online/apis/xiaohongshu/notes/comments/list/) `xiaohongshu.notes.comments.list`: $0.06 per call · about 10 comments per page
- [Xiaohongshu note detail](https://okdata.online/apis/xiaohongshu/notes/get/) `xiaohongshu.notes.get`: $0.045 per call

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How do I get Xiaohongshu (RedNote) note data in bulk?](https://okdata.online/answers/xiaohongshu-batch-notes-data/)
- [How can a university outside China see what Chinese students say about it on Xiaohongshu (RedNote) and Zhihu?](https://okdata.online/answers/chinese-students-university-xiaohongshu-zhihu/)
- [How can a tourism board or hotel outside China see what Chinese travelers post on Xiaohongshu (RedNote)?](https://okdata.online/answers/chinese-travelers-xiaohongshu-posts/)
- [How much does a Xiaohongshu (RedNote) note search API cost, per 1,000 notes and comments?](https://okdata.online/answers/xiaohongshu-note-search-api-price/)
- [Is there a Xiaohongshu MCP server that doesn't need a QR code login?](https://okdata.online/answers/xiaohongshu-mcp-qr-login-expires/)
- [How do I get Douyin, Xiaohongshu and WeChat data into Qwen?](https://okdata.online/answers/qwen-douyin-xiaohongshu-data/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/xpzouying/xiaohongshu-mcp/issues/728

Updated 2026-11-12
