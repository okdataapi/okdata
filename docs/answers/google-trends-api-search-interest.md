Canonical page: https://okdata.online/answers/google-trends-api-search-interest/

# Is there a Google Trends API you can use without applying for the alpha?

> Google's own Trends API is an alpha for accepted testers and pytrends is archived. Compare up to five keywords' search interest by country and search type in one API call, as JSON.

**Short answer: **Call okdata's Google Trends endpoint: it compares up to five keywords' search interest worldwide or in one country, for web, news, YouTube, image or shopping search, over the past 30 or 90 days day by day or 12 months or 5 years week by week, with no Google account and no application to wait on. One call costs $0.022 and returns a series on the same 0 to 100 scale the Trends website uses. Google's official Trends API is still an alpha open only to the testers it accepts, and the pytrends library was archived in April 2025.

A developer builds a weekly report for an online store: how US search interest moves for the twenty products the store sells. For years the usual tool was pytrends, an unofficial Python library that read the Trends website. Its repository was archived on 17 April 2025 and is now read-only. Google announced an official Trends API on 24 July 2025, but it is an alpha: Google lets in a limited number of testers who apply, so there is no key to sign up for today.

## The ways to get Trends data

| Route | What you get | The catch |
|---|---|---|
| Trends website, by hand | A CSV of up to five terms | One comparison at a time, by hand |
| Official Trends API (alpha) | Five years of data on one consistent scale, daily to yearly, by region | Apply and wait; few testers get in |
| pytrends and other website scrapers | Free | pytrends is unmaintained since April 2025; scrapers break when the site changes |
| [Google search interest](/apis/google/trends/interest/history/) | The website's 0 to 100 scale as JSON, up to five terms per call | $0.022 a call; each call has its own scale |

## What a real run looks like

On 22 December 2026 we compared three winter products in the US over the past 90 days of web search: space heater, electric blanket and heated vest. One call returns all three on one scale, where 100 is the highest point among them. The newest day is still filling in, and the endpoint flags it (ext.latest_partial), so we left 22 December out.

| Keyword | 90-day average | Peak | Peak day | Late-September week → mid-December week |
|---|---|---|---|---|
| space heater | 45.7 | 100 | 14 November | 25 → 64 (×2.5) |
| electric blanket | 17.6 | 38 | 27 November | 10 → 26 (×2.5) |
| heated vest | 22.4 | 62 | 27 November | 7 → 40 (×6.1) |

- Space heaters led on all 90 days. Heated vests beat electric blankets on 54 of them.
- Heated vests grew fastest, to six times their late-September level by mid-December. The other two grew two and a half times.
- Black Friday, 27 November, was the top day for heated vests and electric blankets. Space heaters peaked two weeks earlier.

## Google shows interest, Amazon shows searches

The index says which term is bigger, not how many people searched. So we sent the same three terms to [Amazon keyword search volume](/apis/amazon/keywords/volume/list/), which estimates monthly searches on amazon.com: 51,724 for space heater, 40,990 for electric blanket and 25,619 for heated vest.

Heated vests come out about the same in both places: 49% of space heaters on Google, 50% on Amazon. Electric blankets do not. They averaged 38% of space heaters on Google, but their Amazon searches are 79% of space heaters'. Judged on Google alone, they would look like the smallest of the three.

## Where the data gets thin

Shopping search is one of the five types, and it reads far thinner than web search. When too few people search a term on Google Shopping, Google records 0, so runs of zeros are normal day by day, for small terms, or with several terms in one call. For these three terms all three came back as zero on 31 of the 90 days, Thanksgiving and Black Friday included, and space heaters went from 0 one day to 88 the next. Even week by week over 12 months, heated vests were zero in 30 of 52 weeks. We checked these readings against Google Trends directly: that is Google's own data, not missing data. News search is thinner still. We used web search for timing and Amazon for size.

## Tracking more than five terms

Each call is scaled on its own, so a 40 in one call and a 40 in another are not the same amount. To follow twenty products, keep one anchor term in every call, send four others with it, and divide each series by the anchor's average. Pick an anchor about as popular as the terms you track, or small terms round down to zero. Twenty terms take five calls, $0.11 a run, or about $0.44 a month if you run it weekly.

The other parameters:

- `window`: `30d` or `90d` day by day; `12m` (the default) or `5y` week by week.
- `type`: `web` (the default), `news`, `youtube`, `images` or `shopping`.
- `country`: a two-letter code such as US, GB or JP; worldwide when left out.
- `keyword` or `keywords`: one term, or up to five, each without a comma.

For what is trending on Google right now rather than interest over time, read [trending searches](/apis/google/trends/trending/list/) ($0.012).

The same calls work from Claude, Cursor or any MCP client through the [okdata MCP server](/mcp/), so you can just ask: "Compare US Google searches for space heater, electric blanket and heated vest over the last 90 days." The four calls behind this page cost $0.094.

New accounts usually get $0.20 of trial credit to try it.

## Endpoints used

- [Google Trends interest over time](https://okdata.online/apis/google/trends/interest/history/) `google.trends.interest.history`: $0.022 per call · about 5 results per page
- [Amazon keyword search volume](https://okdata.online/apis/amazon/keywords/volume/list/) `amazon.keywords.volume.list`: $0.028 per call · about 20 results per page
- [Google Trends trending now](https://okdata.online/apis/google/trends/trending/list/) `google.trends.trending.list`: $0.012 per call · about 100 board entries per page

## More about Google

- [Google API](https://okdata.online/apis/google/)
- [How to list a brand's ads in the Google Ads Transparency Center](https://okdata.online/guides/google-ads-transparency-advertiser-ads/)
- [How do I see all the ads a competitor is running on Meta, Google and TikTok?](https://okdata.online/answers/competitor-ads-meta-google-tiktok/)
- [How do I export a competitor's ads from the Google Ads Transparency Center?](https://okdata.online/answers/export-google-ads-transparency-center/)
- [What is a Google Ads Transparency advertiser ID (AR…)?](https://okdata.online/answers/google-ads-advertiser-id/)
- [Google Trends trending now: today’s list](https://okdata.online/tools/hot-search/google-trends/us/)

## Sources

Where people asked this (read 2026-12-22): 

- https://developers.google.com/search/apis/trends
- https://developers.google.com/search/blog/2025/07/trends-api
- https://github.com/GeneralMills/pytrends

Updated 2026-12-22
