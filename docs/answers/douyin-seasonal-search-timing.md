Canonical page: https://okdata.online/answers/douyin-seasonal-search-timing/

# When do people in China start searching for winter products, and how can a brand outside China see it?

> A year of Douyin search data for down jackets and heat patches: searches peak around Singles' Day, weeks before the cold. Pull the same curve for your category from abroad.

**Short answer: **Earlier than the weather suggests. On Douyin, searches for down jackets (羽绒服) peaked on 9 November 2026, two days before Singles' Day, and by 1 December were 49% below that peak; outdoor jackets peaked on 24 October. You can pull the same daily curve for any keyword through okdata's Douyin Index endpoint from any country, with no Chinese account: up to five keywords and a year of days per call, $0.007 a call.

A brand selling outerwear or home heating into China has to decide when to launch content, book creators and stock up. The usual instinct is to follow the temperature. Douyin's own search index says Chinese shoppers move earlier, and the gap is large enough to miss the busiest weeks.

The Douyin Index (巨量算数) records how often each keyword is searched on Douyin every day. It is public, but the site is in Chinese and built for looking at charts, not exporting them. Through okdata the same daily figures come back as JSON to callers in any country.

## What a year of winter searches looked like

We pulled 365 days for five winter keywords on 2 December 2026 with the open-source [douyin-keyword-trends](https://github.com/okdataapi/douyin-keyword-trends) script. Eleven calls, including related words, cost $0.026.

| Keyword | Peak day | Search index that day | 1 December | First day at half the peak |
|---|---|---|---|---|
| Outdoor jacket (冲锋衣) | 24 Oct | 3,989,227 | 1,586,712 | 9 Sep |
| Roasted sweet potato (烤红薯) | 7 Nov | 298,677 | 177,184 | 17 Oct |
| Down jacket (羽绒服) | 9 Nov | 22,212,480 | 11,324,045 | 1 Nov |
| Heat patch (暖宝宝) | 9 Nov | 416,403 | 121,254 | 29 Oct |

Three things a brand team can use:

- **The peak follows the shopping festival, not the cold.** Down jackets and heat patches both peaked on 9 November, two days before Singles' Day (11.11), while December is colder.
- **Lighter layers come first.** Outdoor jackets peaked 16 days before down jackets and passed half their peak in early September.
- **The run-up is short.** Down jacket searches went from half the peak to the peak in eight days. Content and stock planned for "when it gets cold" lands after it.

One year is one season, and a heavy cold snap can move a curve. Pull your own keywords for two or three years before setting a calendar on it.

## How to get the same curve for your category

1. Choose up to five keywords as people type them in Chinese: the category, your brand name, a competitor.
2. Call [Douyin Index keyword history](/apis/douyin/index/keywords/history/) with a start and end date, up to a year. Each call returns the daily search index and composite index of every keyword.
3. Once a week, add [related words](/apis/douyin/index/keywords/related/) ($0.0025 per keyword) to see what people search alongside your category, and the [audience](/apis/douyin/index/keywords/audience/get/) ($0.0025 per keyword) to see who they are.
4. Store each run and compare the week with the week before, or this season with last.

Twenty keywords a week, with their trends, related words and audience, comes to $0.128. The calls also work from Claude, Cursor or any MCP client through the [okdata MCP server](/mcp/), so you can ask: "On Douyin, when did searches for down jackets peak this year?"

A new key comes with $0.20 of trial credit to try it.

## Endpoints used

- [Douyin index: keyword trends](https://okdata.online/apis/douyin/index/keywords/history/) `douyin.index.keywords.history`: $0.007 per call · about 1 results per page
- [Douyin index: related keywords](https://okdata.online/apis/douyin/index/keywords/related/) `douyin.index.keywords.related`: $0.0025 per call · about 170 results per page
- [Douyin index: keyword audience](https://okdata.online/apis/douyin/index/keywords/audience/get/) `douyin.index.keywords.audience.get`: $0.0025 per call

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [How do I get Douyin Index (巨量算数) keyword trends through an API?](https://okdata.online/answers/douyin-index-keyword-trend-api/)
- [Is there one API to monitor competitors on Douyin, RedNote and Bilibili?](https://okdata.online/answers/competitor-monitoring-douyin-xiaohongshu-bilibili/)
- [Which pay-per-call APIs give an AI agent live data from Chinese social media?](https://okdata.online/answers/china-pay-per-call-social-data-ai-agents/)
- [What do view=compact and fields= do, and do they change the price?](https://okdata.online/answers/api-view-fields-params/)
- [How do I get Douyin and Xiaohongshu data into a Coze or Dify workflow without cookies?](https://okdata.online/answers/coze-dify-douyin-xiaohongshu-data/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)

## Sources

Where people asked this (read 2026-12-02): 

- https://trendinsight.oceanengine.com/

Updated 2026-12-02
