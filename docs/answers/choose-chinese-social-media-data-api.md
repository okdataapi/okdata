Canonical page: https://okdata.online/answers/choose-chinese-social-media-data-api/

# How do I choose a Chinese social media data API?

> For brands, agencies, researchers and AI builders outside China: six things to check before you pick a source of RedNote, Douyin and WeChat data, and a one-afternoon test.

**Short answer: **Check six things: which Chinese platforms and data types it covers, whether it works from outside China without a Chinese phone number or account, how fresh the data is, whether the fields and docs are in English, whether an AI agent can call it, and how you pay. Then run one afternoon of your own real jobs before you commit. On okdata, for reference, a RedNote keyword search costs $0.045 and a Douyin video search $0.022.

A skincare brand in Europe wants to know what Chinese shoppers say about its category on RedNote and Douyin before a launch. An agency in Singapore needs a weekly read on a client's WeChat Official Account rivals. A research team wants a corpus of Weibo posts. An AI team wants its agent to answer questions about Chinese consumers. All of them need the same thing first: a reliable way to get Chinese social media data from outside China. These are the questions that separate a source that will work from one that will not.

## 1. Does it cover the platforms and data you actually need?

Chinese consumer conversation is spread over more apps than in the West, and each has its own kind of data:

- **RedNote (Xiaohongshu)**: product reviews and how-to notes, with likes, saves and comments. Saves matter here: people bookmark notes they plan to buy from.
- **Douyin**: short video, comments, hot search, live rooms and the official creator marketplace (Xingtu) with creators' rates.
- **WeChat**: Official Account articles (where brands and media publish), Channels (video) and WeChat Search.
- **Weibo, Bilibili, Kuaishou, Zhihu**: news and public debate, long-form video, lower-tier cities, Q&A.
- **E-commerce**: Taobao and Tmall, 1688, Xianyu and Douyin Shop listings and reviews.

Write down the five or six calls your job needs (for example "search RedNote notes for a keyword, then read the comments of the top 20") and check each one is offered, not just the platform's name on a logo strip. On okdata these are [RedNote note search](/apis/xiaohongshu/notes/search/), [Douyin video search](/apis/douyin/videos/search/), [WeChat Official Account articles](/apis/wechat_mp/accounts/articles/list/) and [Xingtu creator search](/apis/douyin/xingtu/creators/search/), among 1408 endpoints on 146 platforms.

## 2. Does it work from outside China, with no Chinese account?

This is where most do-it-yourself routes fail for foreign teams:

- Since November 2026, xiaohongshu.com sends visitors on overseas IPs from note and profile pages to rednote.com ([#906](https://github.com/xpzouying/xiaohongshu-mcp/pull/906)).
- An account registered with a non-Chinese phone number is a RedNote account, and tools that log in to xiaohongshu.com cannot use it ([#609](https://github.com/xpzouying/xiaohongshu-mcp/issues/609)).
- The official open platforms ([Douyin's](https://developer.open-douyin.com/), RedNote's, WeChat's) serve merchants and partners working with their own accounts, not searching public posts.

So ask: does the source need your login, a cookie, a Chinese phone number or a mainland IP? A source you can call with one key from any server avoids all four, and your own accounts are never at risk.

## 3. How fresh is the data?

Some sources answer from a database collected weeks ago; others read the public page when you call. For trend and launch work, freshness decides whether the answer is useful. Look for a timestamp on every response that says when the data was read (on okdata, `meta.fetched_at`), and test with a post published today.

## 4. Are the fields and docs in English?

Chinese platforms name the same thing differently: a "like" is 点赞 on one and 赞 on another, a save is 收藏, a share is 分享 or 转发. A source that maps them onto one English schema saves you a translation layer, and one with English documentation saves your engineers a week. The content itself stays in Chinese, which is what you want: let a language model translate and summarise it.

## 5. Can your AI agent call it directly?

If the data is going to an AI assistant or agent, check for a hosted MCP server (Claude, Cursor and most agent frameworks connect to one with a URL), clear tool descriptions, and a way to cap spend per key. Without that you will be writing and maintaining the glue yourself. okdata's is at [/mcp/](/mcp/).

## 6. Can you pay the way your company pays?

Foreign teams need an international card or bank transfer, prices in US dollars, an invoice, and no minimum contract. Check also whether you can start small: a source that sells only annual plans makes a one-week test expensive.

## A one-afternoon test before you commit

1. Take two or three jobs you will really run, with real keywords in Chinese (护肤 finds far more than "skincare").
2. Run them on each source you are considering and record, per job: how many usable items came back, how many fields were empty, how fresh the newest item was, how long it took and what it cost.
3. Divide cost by usable items. Compare cost per 1,000 usable items, not the price list.
4. Repeat one job the next day. A source that works once and fails the second time will fail in production.

## Limits that apply to every source

- Only public data is available. Private messages, follower lists that platforms hide and anything behind a login are out of scope, and should be.
- View counts are not public on RedNote; likes, saves and comments are the signals to rank by.
- Use the data to study products, content and markets, not to build profiles of individuals.

To see the six checks against a real job, the [RedNote data guide for agents outside China](/answers/xiaohongshu-data-for-agents-outside-china/) and the [Douyin and RedNote influencer rates](/answers/douyin-xiaohongshu-influencer-rates-2026/) page both show calls, costs and results.

## Endpoints used

- [Xiaohongshu note search](https://okdata.online/apis/xiaohongshu/notes/search/) `xiaohongshu.notes.search`: $0.045 per call · about 20 notes per page
- [Douyin video search](https://okdata.online/apis/douyin/videos/search/) `douyin.videos.search`: $0.022 per call · about 7 videos per page
- [Official Account article history](https://okdata.online/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`: $0.028 per call · about 10 articles per page
- [Douyin Xingtu creator search](https://okdata.online/apis/douyin/xingtu/creators/search/) `douyin.xingtu.creators.search`: $0.005 per call · about 20 creators per page

## More about Xiaohongshu (RedNote)

- [Xiaohongshu (RedNote) API](https://okdata.online/apis/xiaohongshu/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [WeChat Official Account API in Python for RAG (2026)](https://okdata.online/guides/wechat-official-account-api-python/)
- [How to get a WeChat Official Account's articles and full text](https://okdata.online/guides/wechat-official-account-articles/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How to export Xiaohongshu comments for a keyword](https://okdata.online/guides/xiaohongshu-note-comments/)
- [How to shortlist Xiaohongshu PGY creators by rate and reads](https://okdata.online/guides/xiaohongshu-pgy-creator-rates/)
- [How to search Xiaohongshu notes and export them to CSV](https://okdata.online/guides/xiaohongshu-search-export-notes/)
- [What does it cost to pull 1,000 posts from X, TikTok, Weibo or Xiaohongshu through an API?](https://okdata.online/answers/social-media-posts-cost-per-1000/)
- [How do I install Xiaohongshu, Douyin and WeChat data skills in OpenClaw?](https://okdata.online/answers/openclaw-xiaohongshu-douyin-skill/)
- [How do I get Douyin, Xiaohongshu and WeChat data into Qwen?](https://okdata.online/answers/qwen-douyin-xiaohongshu-data/)
- [Which pay-per-call APIs give an AI agent live data from Chinese social media?](https://okdata.online/answers/china-pay-per-call-social-data-ai-agents/)

## Sources

- [xiaohongshu-mcp #906: xiaohongshu.com redirects overseas visitors to rednote.com](https://github.com/xpzouying/xiaohongshu-mcp/pull/906) (read 2026-11-12)
- [xiaohongshu-mcp #609: accounts registered with a non-Chinese number are RedNote accounts](https://github.com/xpzouying/xiaohongshu-mcp/issues/609) (read 2026-11-12)
- [Douyin Open Platform (official)](https://developer.open-douyin.com/) (read 2026-11-12)

Updated 2026-11-21
