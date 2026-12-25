Canonical page: https://okdata.online/answers/is-scraping-public-social-media-data-legal/

# Is it legal to scrape public social media data?

> General information, not legal advice: what US court cases, platform terms and privacy laws like GDPR and China's PIPL mean for public data from X, TikTok or YouTube.

**Short answer: **Often it can be, but it depends on where you are, how you collect and what you do with the data, so treat this as general information and ask a lawyer about your case. US courts have found that scraping public pages is unlikely to count as hacking, yet contract, copyright and privacy law still apply. A data API such as okdata returns public data only (X search is $0.006 a page), but it does not take the legal responsibility for your use off you.

This page is general information, not legal advice. Laws differ by country and change, and the answer for your project depends on facts only you and your lawyer can weigh. What follows is how the question usually breaks down, so you can ask a lawyer a sharper one.

## Four questions that decide most cases

1. **Is the data public?** Visible without logging in is a very different position from data behind a login, a paywall or a private account.
2. **How is it collected?** Getting around technical barriers, using fake accounts or putting heavy load on a site raises the risk, whatever the data is.
3. **Is it personal information?** Usernames, faces and anything that identifies a person stay personal data even when posted publicly.
4. **What happens next?** Aggregate analysis is treated very differently from republishing posts, selling profiles or targeting individuals.

## What courts and laws have said

- In the US, the Ninth Circuit held in [hiQ v. LinkedIn](https://en.wikipedia.org/wiki/HiQ_Labs_v._LinkedIn) (2022) that scraping publicly accessible profiles is unlikely to be access "without authorization" under the federal anti-hacking law. The same dispute still ended with hiQ agreeing to stop and delete the data, after rulings on LinkedIn's contract claims.
- In January 2024 a US federal court found that Meta's terms did not cover a web-data company's logged-out scraping of public Facebook and Instagram data, in a suit Meta had brought against it. Commentators stress how fact-specific that ruling is.
- Privacy laws do not exempt public posts. China's PIPL allows handling information people made public [only within a reasonable scope](https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm), and needs consent where the handling significantly affects them. The EU's GDPR likewise needs a lawful basis for personal data, public or not.
- Copyright in post text, images and video stays with the creator.

## Collect less, and say so

Data minimisation is the cheapest risk reduction there is. If you analyse what people say, you rarely need who said it:

```bash
curl -G "https://api.okdata.online/v1/youtube/list/video_comments" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode 'id=dQw4w9WgXcQ' \
  --data-urlencode 'fields=text,likes,published_at'
```

That returns comment text, likes and time, without authors.

## Where an API fits

okdata returns public data, and you never sign in or hand over a cookie or account, through endpoints such as [X post search](/apis/x/posts/search/), [TikTok video search](/apis/tiktok/videos/search/) and [YouTube video comments](/apis/youtube/videos/comments/list/). That settles the how-is-it-collected question for your side, but not the last two: what personal data you keep and what you do with it are still yours to decide, and to check with counsel. For an analysis-first workflow that keeps personal data out, see [word-of-mouth research](/solutions/word-of-mouth/).

## Endpoints used

- [X post search](https://okdata.online/apis/x/posts/search/) `x.posts.search`: $0.006 per call · about 20 posts per page
- [TikTok video search](https://okdata.online/apis/tiktok/videos/search/) `tiktok.videos.search`: $0.0025 per call · about 30 videos per page
- [YouTube video comments](https://okdata.online/apis/youtube/videos/comments/list/) `youtube.videos.comments.list`: $0.0025 per call · about 20 comments per page

## More about X (Twitter)

- [X (Twitter) API](https://okdata.online/apis/x/)
- [TikTok comments in Python for sentiment analysis (2026)](https://okdata.online/guides/tiktok-comments-python/)
- [How to search X (Twitter) posts by keyword and export them](https://okdata.online/guides/x-search-posts-by-keyword/)
- [How to record X (Twitter) trends for several countries every day](https://okdata.online/guides/x-trends-by-country/)
- [How to export YouTube comments for every video on a topic](https://okdata.online/guides/youtube-comments-export/)
- [Is there one API to track a brand across TikTok, YouTube and X?](https://okdata.online/answers/social-listening-api-tiktok-youtube-x/)
- [What does it cost to pull 1,000 posts from X, TikTok, Weibo or Xiaohongshu through an API?](https://okdata.online/answers/social-media-posts-cost-per-1000/)
- [Is there an MCP server that gives Claude TikTok, YouTube and X data?](https://okdata.online/answers/tiktok-youtube-x-mcp-server/)
- [What happens to a social data API when the platform changes or an endpoint breaks?](https://okdata.online/answers/social-data-api-reliability-failover/)
- [Which pay-per-call APIs give public TikTok and X (Twitter) data?](https://okdata.online/answers/tiktok-x-pay-per-call-api/)
- [TikTok data APIs: the Research API, scraping or a pay-per-call API (2026)](https://okdata.online/compare/tiktok-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [X (Twitter) data APIs: official pay-per-use, scraping or a third-party API (2026)](https://okdata.online/compare/x-twitter-data-apis/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)

## Sources

- [Personal Information Protection Law of the PRC](http://www.npc.gov.cn/npc/c2/c30834/202108/t20210820_313088.html) (read 2026-11-12)
- [hiQ Labs v. LinkedIn (Wikipedia)](https://en.wikipedia.org/wiki/HiQ_Labs_v._LinkedIn) (read 2026-11-12)

Where people asked this (read 2026-11-12): 

- https://www.v2ex.com/t/268607

Updated 2026-11-12
