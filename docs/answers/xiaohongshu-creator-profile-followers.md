Canonical page: https://okdata.online/answers/xiaohongshu-creator-profile-followers/

# How do I get a Xiaohongshu creator's follower count, likes and note count by API?

> Look up any Xiaohongshu (RedNote) creator by profile link or user ID and get followers, likes and saves, note count, bio and verification, priced per creator.

**Short answer: **Send the creator's profile link, xhslink.com share link or user ID to the okdata Xiaohongshu account profile endpoint. Each lookup costs $0.022 and returns followers, following, total likes and saves, note count, bio and verification; checking 50 creators costs $1.10.

An agency sends you a shortlist of 50 Xiaohongshu creators as a pile of links, and you need follower counts and engagement in one table before the Friday call. Opening each profile and typing numbers takes an afternoon. Scraper "creator mode" tends to fail on exactly this step, with empty profiles or parse errors after a page change. One profile call per creator, straight from the link, returns those numbers.

## One call per creator

[Xiaohongshu account profile](/apis/xiaohongshu/users/get/) takes either `url` (a `xiaohongshu.com/user/profile/...` link or an xhslink.com share link copied from the app) or `id` (the 24-character user ID). It returns:

- `followers` and `following`
- `likes`: Xiaohongshu shows likes and saves as one combined number, and that is what you get
- `posts`: how many notes the account has published
- `name`, `username` (the Xiaohongshu ID shown on the profile), `bio`, `verified`, `avatar_url`
- with `view=full`, the IP location shown on the profile under `ext`

## Cost

| Creators | Calls | Cost |
|---|---|---|
| 1 | 1 | $0.022 |
| 50 | 50 | $1.10 |
| 500 | 500 | $11.00 |

To judge recent performance too, add the first page of [their notes](/apis/xiaohongshu/users/notes/list/), about 20 notes with like, save and comment counts: profile plus one page for 50 creators is $2.85.

## Example

```bash
curl -G "https://api.okdata.online/v1/xiaohongshu/get/user" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'url=https://www.xiaohongshu.com/user/profile/5f1234567890abcdef123456' \
  --data-urlencode 'fields=id,name,followers,likes,posts,verified'
```

`fields` keeps the response to the columns you want in the sheet.

## Follower growth

The profile only shows today's number. For creators listed on PGY, [PGY follower history](/apis/xiaohongshu/pgy/creators/followers/history/) returns the count for each of the last 30 or 60 days, $0.045 a creator. For anyone else, look each creator up on a schedule, weekly is usually enough, and store the result with the `meta.fetched_at` time. Ten creators every week for a year is 520 calls, $11.44.

## Limits

- Public profiles only. Private or banned accounts return `not_found`, which is still charged as one call.
- No audience demographics, rates or campaign data in the profile. Rates and audience live in Xiaohongshu's creator marketplace (蒲公英 / PGY); for creators listed there, [PGY creator detail](/apis/xiaohongshu/pgy/creators/get/) and [PGY audience](/apis/xiaohongshu/pgy/creators/audience/get/) read them, for $0.045 and $0.045.
- Search and comment results do not include follower counts; this endpoint is where they come from.

## Alternatives

For a handful of creators, reading the profile in the app is quicker. If you buy campaigns through PGY, see [PGY creator data through an API](/answers/xiaohongshu-pgy-creator-data-api/) for reading rates and audiences in bulk. For public numbers at scale, the [creator discovery](/solutions/creator-discovery/) page shows how to go from a keyword to a ranked creator list.

## Endpoints used

- [Xiaohongshu account profile](https://okdata.online/apis/xiaohongshu/users/get/) `xiaohongshu.users.get`: $0.022 per call
- [Xiaohongshu account notes](https://okdata.online/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`: $0.035 per call · about 20 notes per page
- [Xiaohongshu PGY creator follower history](https://okdata.online/apis/xiaohongshu/pgy/creators/followers/history/) `xiaohongshu.pgy.creators.followers.history`: $0.045 per call
- [Xiaohongshu PGY creator detail](https://okdata.online/apis/xiaohongshu/pgy/creators/get/) `xiaohongshu.pgy.creators.get`: $0.045 per call
- [Xiaohongshu PGY creator audience](https://okdata.online/apis/xiaohongshu/pgy/creators/audience/get/) `xiaohongshu.pgy.creators.audience.get`: $0.045 per call

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [How do I find Xiaohongshu KOLs in a niche and get their follower counts?](https://okdata.online/answers/xiaohongshu-find-kol-creators/)
- [Is there an API for Xiaohongshu PGY (Pugongying) creator data and rates?](https://okdata.online/answers/xiaohongshu-pgy-creator-data-api/)
- [Is there an API for Chinese influencer (KOL) data and rates?](https://okdata.online/answers/chinese-kol-data-rates-api/)
- [Can an AI agent shortlist Xiaohongshu or Douyin creators for a campaign?](https://okdata.online/answers/ai-agent-creator-shortlist/)
- [How do I get an AI daily report of what competitors posted on Xiaohongshu and Douyin?](https://okdata.online/answers/ai-competitor-daily-report/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)

## Sources

Where people asked this (read 2026-11-17): 

- https://github.com/xpzouying/xiaohongshu-mcp/issues/206
- https://github.com/xpzouying/xiaohongshu-mcp/issues/871

Updated 2026-12-12
