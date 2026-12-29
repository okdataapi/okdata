# okdata：社媒数据 API + 远程 MCP / Social data API + remote MCP server for AI agents

Public data from TikTok, YouTube, Instagram, X, Reddit, Amazon, RedNote (Xiaohongshu), Douyin, WeChat and more for AI
agents and code: 1411 endpoints on 145 platforms, one key, pay per call, no platform accounts or cookies.

[Website](https://okdata.online/?src=gh-okdata) · [Get a key with free trial credit](https://okdata.online/signup/?src=gh-okdata) · [Remote MCP](https://okdata.online/mcp/?src=gh-okdata) · [Prices](https://okdata.online/pricing/?src=gh-okdata)

**小红书数据接口 · 抖音数据 API · 公众号文章接口 · 快手 / B站 / 微博 / 知乎数据采集 · 社媒数据 MCP。**一个 Key 调用抖音、小红书、微信（公众号、视频号、搜一搜）、快手、B站、微博、知乎、TikTok、X、YouTube、Instagram、Reddit 的公开数据：搜内容、读评论、查博主、看热榜、拿字幕和广告。按次计费，不用订阅，不用平台账号和 Cookie。[中文文档](https://okdata.online/zh/?src=gh-okdata) · [免费注册](https://okdata.online/zh/signup/?src=gh-okdata)

[English](#english) · [中文](#中文)

<a id="english"></a>

[okdata](https://okdata.online/?src=gh-okdata) reads public data from TikTok, YouTube, Instagram, X, Reddit, Amazon, Bluesky, Telegram,
the Meta and Google ad libraries, Xiaohongshu (RedNote), Douyin, WeChat (Official Accounts, Channels and Search), Kuaishou,
Bilibili, Weibo and Zhihu: posts, accounts, comments, hot lists, transcripts, creators and ads.
1411 endpoints on 145 platforms, one key, one response shape. You pay per call or per item returned, from $0.00033,
with no subscription. No platform accounts, cookies or QR logins on your side.

This repository holds the source of the two SDKs and the command line, and the documents agents read (one
Markdown page per endpoint in English and Chinese, `llms.txt`, OpenAPI 3.1, the price list). All of it is
generated from the same catalog the API runs on.

| | Install or connect | Source |
|---|---|---|
| TypeScript SDK | [`npm install @okdata/sdk`](https://www.npmjs.com/package/@okdata/sdk) | [`typescript/`](typescript/) |
| Python SDK | `pip install okdata` ([on PyPI](https://pypi.org/project/okdata/)) | [`python/`](python/) |
| Command line | [`npx okdata`](https://www.npmjs.com/package/okdata) | [`cli/`](cli/) |
| Remote MCP server | `https://api.okdata.online/mcp` (Streamable HTTP) | hosted |
| Local MCP server (stdio, for Claude Desktop) | [`npx -y @okdata/mcp`](https://www.npmjs.com/package/@okdata/mcp) | [`mcp-typescript/`](mcp-typescript/), Python: [`mcp-python/`](mcp-python/) |
| Agent Skills | `npx skills add okdataapi/skills` | [okdataapi/skills](https://github.com/okdataapi/skills) |
| Plain HTTP | `https://api.okdata.online/v1/...` | [`docs/openapi.json`](docs/openapi.json) |

Get a key at [okdata.online](https://okdata.online/signup/?src=gh-okdata), or let the command line make one
with `npx okdata login`. Keys start with `okd_`; keep yours in the `OKDATA_API_KEY` environment variable.

## Quick start

TypeScript (Node 20.3+, Bun, Deno; no dependencies):

```ts
import { OkData } from '@okdata/sdk';

const ok = new OkData(); // reads OKDATA_API_KEY
const page = await ok.douyin.search.videos({ query: '露营装备', sort: 'latest' });
for (const row of page.items) console.log(row.id, row.metrics.likes, row.text.slice(0, 60));
console.log('cost: $' + page.cost);
```

Python (3.9+, sync and async):

```python
from okdata import OkData

ok = OkData()  # reads OKDATA_API_KEY
page = ok.xiaohongshu.search.notes(query="防晒霜 推荐", sort="popular", fields=["id", "title", "metrics.likes", "url"])
for note in page.items:
    print(note["metrics"]["likes"], note["title"], note["url"])
print("cost: $" + page.cost)
```

Every endpoint is a typed method named after its id (`douyin.search.videos` is `ok.douyin.search.videos`; the id
it had before, `douyin.videos.search`, still works), with its price in the doc comment. Both SDKs page within a
spend limit (`ok.pages(...)`, `ok.items(...)`), send an `Idempotency-Key` that their retries reuse, so a retry that
gets the stored result back is not charged again, and raise one error type that says whether the call was charged
and whether to retry. Details: [typescript/README.md](typescript/README.md), [python/README.md](python/README.md).

Command line:

```bash
npx okdata find 小红书 评论                    # free, no key: which endpoint, what it costs
npx okdata show xiaohongshu.list.note_comments
npx okdata login                              # open the printed link and approve; saves a key for this terminal
npx okdata call douyin.search.videos 'query=露营装备' 'sort=latest'
npx okdata balance
```

`okdata call` prints a summary on stderr and the items on stdout, one JSON object per line, so
`okdata call … | jq .text` works. All commands: [cli/README.md](cli/README.md).

cURL (the path is the endpoint id with dots as slashes, under `/v1`):

```bash
curl -G https://api.okdata.online/v1/douyin/videos/search \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=露营装备" -d sort=latest
```

## Connect an AI agent

Tell the agent: *"Read https://okdata.online/agents.md and set up okdata. My key is in OKDATA_API_KEY."*

Or let the command line write the MCP entry for you (it keeps a backup of the file it changes):

```bash
npx okdata setup --client claude-code     # also: cursor, codex, or several: --client claude-code,cursor
```

Or add it by hand. Claude Code (the single quotes keep the variable's name, not the key, in the config):

```bash
claude mcp add --transport http --scope user okdata https://api.okdata.online/mcp \
  --header 'Authorization: Bearer ${OKDATA_API_KEY}'
```

Claude Desktop and other clients that only start local (stdio) servers: run [`@okdata/mcp`](https://www.npmjs.com/package/@okdata/mcp), which passes every request on to the remote server with your key (`claude_desktop_config.json`):

```json
{ "mcpServers": { "okdata": { "command": "npx", "args": ["-y", "@okdata/mcp"], "env": { "OKDATA_API_KEY": "okd_..." } } } }
```

Cursor (`~/.cursor/mcp.json`):

```json
{ "mcpServers": { "okdata": { "url": "https://api.okdata.online/mcp", "headers": { "Authorization": "Bearer ${env:OKDATA_API_KEY}" } } } }
```

Codex (`~/.codex/config.toml`):

```toml
[mcp_servers.okdata]
url = "https://api.okdata.online/mcp"
bearer_token_env_var = "OKDATA_API_KEY"
```

The server has five tools. `find` (the endpoint for a need, in plain English or Chinese), `describe` (parameters,
fields, price) and `account` (balance, receipts, usage; service status without a key) are free; `call` runs an
endpoint at its price; `read_more` returns the rest of a long answer for free. More clients:
[docs/agents.md](docs/agents.md).

## How calls behave

- **One shape.** Success is `{"code":"ok","data":{"items":[...]},"page":{...},"meta":{...}}` (or `data.item` for a
  single object). A Post has the same fields on Douyin and on YouTube; a field a platform lacks is `null` and
  `meta.unavailable` says why.
- **Billing.** `meta.billing.amount` is what the call cost, in USD. Most endpoints charge per call; some charge per
  item returned, up to a fixed amount per call. One call is one page; the next page (`page.next_cursor` sent back
  as `cursor`) is a new call. What is and is not charged: [billing](https://okdata.online/docs/billing/?src=gh-okdata).
- **No per-call price cap.** `maxPrice` / `max_price` / `--max-price` from older SDK and command line versions are
  deprecated and ignored: code that passes them still runs, and nothing is sent for them. `maxSpend` / `max_spend` /
  `--max-spend` caps a run of pages.
- **Safe retries.** Send an `Idempotency-Key`. The same key and request within 24 hours replays the stored result
  for free, so resending a call whose answer never arrived is charged once. The SDKs and the command line do this
  for you.
- **Smaller answers.** `view=compact|standard|full` and `fields=id,text,metrics.likes` cut what comes back, which
  saves tokens when an agent reads the result.
- **Errors** carry `code`, `charged`, `retry` and `retry_after_seconds`; see [docs/errors.md](docs/errors.md).
- **Paused endpoints.** An endpoint can be paused for a while; it answers `capability_paused` and charges nothing.
  [`GET /v1/catalog/status`](https://api.okdata.online/v1/catalog/status) says which are paused right now; the tables
  below and [docs/](docs/README.md) leave them out.

## Platforms

Each platform page lists its endpoints with parameters, fields and prices; [docs/README.md](docs/README.md) has
every endpoint on one page and [docs/prices.json](docs/prices.json) every price as data.

<!-- okdata:platforms:en:start -->
| Platform | Endpoints | Price per call or item | What you get |
|---|---|---|---|
| [TikTok](docs/apis/tiktok.md) | 56 | $0.0025–$0.12 | Videos, accounts, comments and LIVE worldwide, and where an account's followers are by country. |
| [YouTube](docs/apis/youtube.md) | 26 | $0.0025–$0.06 | Videos, comments and transcripts, trending Shorts, hashtag pages and the search inside a channel, the games most watched live and their streams, and YouTube Music charts and new releases. |
| [Instagram](docs/apis/instagram.md) | 29 | $0.0025–$0.022 | Profiles, posts and reels, comments, hashtags and what a reel says. |
| [X (Twitter)](docs/apis/x.md) | 22 | $0.00033–$0.06 | Posts, accounts, search and trends, and boards of the top accounts and the most viewed posts of the week. |
| [Reddit](docs/apis/reddit.md) | 19 | $0.0025–$0.005 | Posts, comments, communities, people and what is trending. |
| [Meta Ad Library](docs/apis/meta.md) | 5 | $0.005 | Ads running on Facebook and Instagram, by keyword or advertiser. |
| [Google](docs/apis/google.md) | 36 | $0.0025–$0.19 | Web search results, News, Images, Shopping and Maps places, and advertisers and their ads in the Ads Transparency Center. |
| [Telegram](docs/apis/telegram.md) | 7 | $0.0025 | Public channels and their messages. |
| [Douyin](docs/apis/douyin.md) | 108 | $0.0025–$0.075 | China’s TikTok: videos, accounts, comments, live rooms and the hot search board. |
| [Xiaohongshu (RedNote)](docs/apis/xiaohongshu.md) | 45 | $0.012–$0.19 | Lifestyle notes, creators and what people search for. |
| [WeChat Official Accounts](docs/apis/wechat_mp.md) | 15 | $0.009–$0.38 | Official Account articles and history, without a QR login. |
| [Bilibili](docs/apis/bilibili.md) | 65 | $0.0025–$0.095 | Videos, comments, live rooms and the popular board, and the anime and film library with its charts, every episode of a season and every review of a title. |
| [Weibo](docs/apis/weibo.md) | 43 | $0.0025–$0.06 | Posts, accounts, articles and audio posts, live rooms, the video site's channels, the hot search list and today's hot searches with each one's record, and the numbers over time of a topic or a keyword. |
| [Kuaishou](docs/apis/kuaishou.md) | 24 | $0.0025–$0.06 | Videos, accounts, comments, live rooms and the hot list, and shop products with their photo reviews and shops. |
| [Zhihu](docs/apis/zhihu.md) | 36 | $0.0025–$0.06 | Questions and answers, articles, columns, people and the hot list. |
| [WeChat Channels](docs/apis/wechat_channels.md) | 18 | $0.022–$0.19 | Channels videos, accounts, comments, live rooms and replays, without a QR login. |
| [WeChat Search](docs/apis/wechat.md) | 5 | $0.022–$0.19 | WeChat Search across Official Account articles, Channels videos and mini programs. |
| [Facebook](docs/apis/facebook.md) | 17 | $0.0025–$0.075 | Public posts by keyword, a page's posts, videos and reviews, the comments and replies under a post, and Facebook Answers pages. |
| [LinkedIn](docs/apis/linkedin.md) | 13 | $0.005–$0.12 | Job postings by keyword or company, company pages and their posts, and single public posts. |
| [Threads](docs/apis/threads.md) | 16 | $0.0025–$0.005 | Top posts by keyword and the searches it suggests, single posts and whole threads, an account's latest and media posts, and the replies under a post. |
| [Pinterest](docs/apis/pinterest.md) | 40 | $0.0025–$0.095 | Visual ideas people save: pin search, a pin with its saves and the link it points to, and the pins on a board. |
| [Flickr](docs/apis/flickr.md) | 6 | $0.005–$0.035 | The photo-sharing community of photographers worldwide: photo search, a photo with its views, faves, tags and license, an account's public photos, the newest photos with a tag, and a group's photo pool and discussions. |
| [Amazon](docs/apis/amazon.md) | 18 | $0.0025–$0.60 | Product search, details, reviews and Best Sellers lists in 22 Amazon stores, review summaries, Today's Deals in 18, and amazon.com sellers and search suggestions. |
| [AliExpress](docs/apis/aliexpress.md) | 5 | $0.0025–$0.022 | Product search and details, buyer reviews and their summary, and store ratings, priced in US dollars. |
| [Taobao & Tmall](docs/apis/taobao.md) | 10 | $0.007–$0.095 | Product search, details with SKUs, buyer reviews, a shop's products, a category page's products and the trending searches. |
| [1688](docs/apis/alibaba_1688.md) | 46 | $0.0035–$0.06 | China's wholesale marketplace: offers, tiered prices, suppliers, buyer reviews, trending searches and search suggestions. |
| [Xianyu (Goofish)](docs/apis/xianyu.md) | 7 | $0.0025–$0.06 | Second-hand listings: search, asking prices and sellers, trending searches and search suggestions. |
| [JD.com](docs/apis/jd.md) | 13 | $0.005–$0.48 | Product search, details with variants, description images, prices, buyer reviews, a shop's products and search suggestions. |
| [Douyin Shop](docs/apis/douyin_shop.md) | 4 | $0.06–$0.095 | Affiliate-marketplace products with commission rates, sales, reviews and shops. |
| [Toutiao](docs/apis/toutiao.md) | 12 | $0.0025–$0.06 | China’s news-feed app: full article text, videos, comments and creator accounts. |
| [Xigua Video](docs/apis/xigua.md) | 7 | $0.0025–$0.06 | Longer videos from China: search, video stats, comments, creators and their uploads. |
| [Baidu](docs/apis/baidu.md) | 6 | $0.0025–$0.075 | China's biggest search engine: the hot search list with heat, Baidu Index for a keyword, how many pages of a site Baidu has indexed, the Tieba hot list, and Baidu Maps place search and one place's details with recent reviews. |
| [Bluesky](docs/apis/bluesky.md) | 5 | $0.0025 | The open social network: profiles, what an account posts, the replies under a post, and account search. |
| [App Store](docs/apis/app_store.md) | 9 | $0.0025–$0.06 | Any iPhone, iPad or Mac app in any country's store: app search, price, ratings, version and developer, its latest written reviews, version history and privacy labels, the top charts, similar apps and a developer's apps, and the searches the store suggests. |
| [Twitch](docs/apis/twitch.md) | 6 | $0.0035–$0.005 | Live streaming: whether a streamer is live now, with viewers, stream title, game and start time, and single clips with views and a playable link. |
| [Douban Movie](docs/apis/douban.md) | 10 | $0.0025–$0.06 | Films and series as Chinese audiences rate them: titles, ratings, reviews, short comments and the hot lists. |
| [IMDb](docs/apis/imdb.md) | 17 | $0.022 | Film and TV titles: ratings, credits, plot, box office, awards, the Top 250 and entertainment news. |
| [Youku](docs/apis/youku.md) | 4 | $0.007–$0.035 | Video search, video details and creator accounts. |
| [Lemon8](docs/apis/lemon8.md) | 6 | $0.0025–$0.005 | The lifestyle app from TikTok's maker: post search, posts with views and saves, comments, accounts and hot searches. |
| [Xiaoyuzhou (小宇宙)](docs/apis/xiaoyuzhou.md) | 1 | $0.016 | China's podcast app: what is said in a free episode, transcribed with timestamps, with its title, show and length. |
| [Apple Podcasts](docs/apis/apple_podcasts.md) | 1 | $0.016 | Any show's recent episodes, by episode link: what is said, transcribed with timestamps, with its title, show and length. |
| [Pipixia (皮皮虾)](docs/apis/pipixia.md) | 10 | $0.0025 | ByteDance's meme and funny-video app: post search, posts, their famous comments and the hot boards. |
| [NetEase Cloud Music](docs/apis/netease_music.md) | 8 | $0.0025–$0.06 | China's music streaming app: the songs of any official chart and the chart directory, new songs, a song's details with lyrics and its facts card, the popular artists and the artist charts. |
| [iQiyi](docs/apis/iqiyi.md) | 8 | $0.0035–$0.095 | Chinese long-video platform: video search with heat, likes and comments, and the hot lists by category with each title's heat. |
| [Hongguo (Hongguo Short Drama)](docs/apis/hongguo.md) | 18 | $0.0035–$0.06 | ByteDance's short-drama app: every series it carries, series by genre with heat and ratings, upcoming releases by reservations, series reviews and episode likes and comments. |
| [Hupu (虎扑)](docs/apis/hupu.md) | 3 | $0.035–$0.06 | China's sports and men's lifestyle forum: a board's threads, thread details with views and recommendations, and the replies with their lights (亮). |
| [V2EX](docs/apis/v2ex.md) | 2 | $0.016–$0.075 | The Chinese developer and creator community: the newest topics site-wide and in one node, with the full text and reply counts. |
| [NodeSeek](docs/apis/nodeseek.md) | 4 | $0.0025 | The Chinese-language forum for servers and VPS deals: a category's posts, the newest posts across the forum, one post's full text with views and likes, and its replies in floor order. |
| [sspai (少数派)](docs/apis/sspai.md) | 2 | $0.016–$0.06 | Chinese tech and productivity magazine: the front-page picks and the articles under a tag, with likes and comments. |
| [Eastmoney Guba (东方财富股吧)](docs/apis/guba.md) | 1 | $0.06 | China's largest stock forum: the posts in a stock's forum with reads, comments, likes and forwards. |
| [Bangumi (番组计划)](docs/apis/bangumi.md) | 2 | $0.035–$0.06 | The anime, manga, game and music database: subject search and details with the 10-point rating, the site rank and how many people want, are on or finished each. |
| [Maoyan (猫眼)](docs/apis/maoyan.md) | 16 | $0.007–$0.48 | China's film ticketing app: the films showing and coming in each city, film details with ratings and want-to-see counts, cinemas with showtimes and prices, and the daily and real-time box office. |
| [Dianping (大众点评)](docs/apis/dianping.md) | 11 | $0.007–$0.06 | China's local reviews app: shop pages with ratings and average spend, each city's Must-Eat, Must-Play and Must-Stay lists, the hot rankings and review notes. |
| [Meituan (美团)](docs/apis/meituan.md) | 9 | $0.007–$0.06 | China's local services app: shop pages with ratings, deals and photo albums, the Must-Eat and Must-Play lists by city, and each city's districts, business areas and food shop counts. |
| [Pinduoduo (拼多多)](docs/apis/pinduoduo.md) | 16 | $0.007–$0.06 | China's discount marketplace: the Ten Billion Subsidy list and a subsidy check, flash sales, channel products, live rooms and categories. |
| [Juejin (稀土掘金)](docs/apis/juejin.md) | 3 | $0.035 | China's developer community: the recommended articles with views, likes and bookmarks, and an article's full text. |
| [Dewu (得物, POIZON)](docs/apis/dewu.md) | 3 | $0.0025–$0.022 | China's marketplace for authenticated sneakers, streetwear and luxury: a product's lowest price, price range across sizes, retail price, style number and sizes, and from its international site (POIZON) product search and every size's price in Korean won. |
| [Zhuanzhuan (转转)](docs/apis/zhuanzhuan.md) | 21 | $0.007–$0.06 | China's second-hand marketplace for phones and electronics, with official inspection and trade-in: inspected listings and their reports, sellers' pages, a model's resale prices, buyer reviews, latest purchases and inspection records, trade-in quotes, the trade-in market and price table, completed trade-ins, the most traded-in models, the faults that lower a price, the gold trade-in price, the best-selling models, new arrivals, other units of a listing's model and the category, brand and model directory. |
| [Baidu Tieba](docs/apis/tieba.md) | 3 | $0.035–$0.095 | China's long-running forum network, one forum (吧) per topic: a forum's threads by latest reply, newest or featured, with the start of each opening post, pictures, poster, replies and likes. |
| [Douyu](docs/apis/douyu.md) | 3 | $0.0025–$0.19 | China's game live-streaming site: its live categories, the rooms live now in a category with Douyu's heat, and one room: live or not, title, category, start time and streamer. |
| [Dongchedi (懂车帝)](docs/apis/dongchedi.md) | 6 | $0.028–$0.095 | ByteDance's car platform: article and video search, posts with plays and likes, creator search and a creator's posts, the new-car calendar, and a car model's dealer prices in a city with what owners paid. |
| [Autohome (汽车之家)](docs/apis/autohome.md) | 4 | $0.028 | Chinese car news and video site: article search, articles and videos with views and comments, and an author's posts. |
| [Yiche (易车)](docs/apis/yiche.md) | 5 | $0.028–$0.15 | Car news and video site: articles and videos, account search and an account's posts. |
| [Baijiahao (百家号)](docs/apis/baijiahao.md) | 4 | $0.028 | Baidu's publishing platform, whose posts show up across Baidu search: post search, videos, account search and account profiles. |
| [Chinese news](docs/apis/news.md) | 5 | $0.0025–$0.005 | Chinese news by category, keyword or region: headline, source, time, link and picture. |
| [Chinese companies](docs/apis/company.md) | 3 | $0.016–$0.028 | China's business registry and ICP filings: a company's registration by name or credit code, a website's ICP filing, and the apps a company has filed. |
| [AI search](docs/apis/ai_search.md) | 13 | $0.0025–$0.06 | What AI assistants answer to a question — in China Doubao, DeepSeek, Kimi, Yuanbao, Qwen and Baidu AI; abroad ChatGPT, Gemini, Perplexity, Microsoft Copilot and Google's AI Mode and AI Overviews — with the web pages they cite: for brand visibility in AI answers (GEO). |
| [Shopee](docs/apis/shopee.md) | 11 | $0.0025–$0.075 | The leading marketplace of Southeast Asia, Taiwan and Latin America: product search and details, buyer reviews, shops and the official-shop directory, flash sales, trending searches and search suggestions. |
| [eBay](docs/apis/ebay.md) | 7 | $0.0025–$0.007 | Live listings, listing details, what items actually sold for, sellers' listings and the feedback buyers left them, and search suggestions. |
| [Trustpilot](docs/apis/trustpilot.md) | 2 | $0.0035 | How customers rate a business by its website: TrustScore, star breakdown and the reviews themselves. |
| [G2](docs/apis/g2.md) | 5 | $0.0035 | Business software as its users rate it: search, product profiles, ratings and reviews with pros and cons. |
| [Yelp](docs/apis/yelp.md) | 2 | $0.0035 | Local businesses in the US and beyond: search by keyword and city, ratings, price level and customers' reviews. |
| [Tripadvisor](docs/apis/tripadvisor.md) | 3 | $0.0035 | Hotels, restaurants and attractions worldwide: ratings, city rankings, details and travellers' reviews. |
| [Google Play](docs/apis/google_play.md) | 13 | $0.0035–$0.035 | Android apps in any country's store: search and the searches it suggests, app details with installs and star breakdown, and users' reviews. |
| [Similarweb](docs/apis/similarweb.md) | 3 | $0.0035 | Website traffic estimates by domain: monthly visits, ranks, engagement, traffic sources, audience and similar sites. |
| [Walmart](docs/apis/walmart.md) | 10 | $0.0025–$0.12 | Walmart.com products: search with prices, ratings and stock, details and rating summaries, category best sellers, search suggestions, and third-party sellers with their products. |
| [Etsy](docs/apis/etsy.md) | 4 | $0.0035 | Handmade and vintage listings: search, listing details, shops and buyers' reviews of a shop. |
| [Temu](docs/apis/temu.md) | 2 | $0.0035–$0.007 | Temu products: search with prices, discounts and units sold, and product details with options and specifications. |
| [GitHub](docs/apis/github.md) | 12 | $0.0025–$0.06 | Public code repositories: repository details, an account's repositories, trending repositories, issues and pull requests, issue search and comments, and the MCP servers in GitHub's MCP registry. |
| [Dailymotion](docs/apis/dailymotion.md) | 4 | $0.0035 | The European video platform: video search and details, channels and their latest videos. |
| [SoundCloud](docs/apis/soundcloud.md) | 4 | $0.0035 | Music and audio from independent artists: track search and details with plays, likes and reposts, and artist profiles. |
| [Spotify](docs/apis/spotify.md) | 8 | $0.0025–$0.0035 | The world's largest music streaming service: song search, song details with total plays, and artist profiles with monthly listeners and top songs. |
| [Medium](docs/apis/medium.md) | 7 | $0.0035–$0.06 | The English-language blogging platform: the latest articles under a tag, of an author or of a publication. |
| [Substack](docs/apis/substack.md) | 5 | $0.0035–$0.005 | Paid and free newsletters: post search across all of them, newsletter search and profiles with subscribers, their latest posts, and post details with likes, comments and restacks. |
| [Naver](docs/apis/naver.md) | 10 | $0.0025–$0.095 | Korea's largest portal: blog search with full posts and the places they mention, post details and comments, visitors' reviews of places on Naver Map, and the searches it suggests. |
| [Booking.com](docs/apis/booking.md) | 4 | $0.0035 | Hotels and stays worldwide: search by city, property details with guest scores by category, and guests' reviews. |
| [Glassdoor](docs/apis/glassdoor.md) | 5 | $0.0035 | Employers as their staff rate them: company search and profiles, employee reviews, pay by job title and open jobs. Company data only, never people. |
| [Indeed](docs/apis/indeed.md) | 2 | $0.0035 | The largest job site: job search with pay, and employees' ratings of companies. Company data only, never people. |
| [Airbnb](docs/apis/airbnb.md) | 3 | $0.0035 | Short-term stays worldwide: listing details with rating, capacity and amenities, and guests' reviews. No host or guest details. |
| [Product Hunt](docs/apis/producthunt.md) | 5 | $0.0035–$0.06 | Where new tech products launch: the top launches of the day, week or month, and the weekly, monthly and yearly leaderboards. |
| [Hugging Face](docs/apis/huggingface.md) | 6 | $0.0025–$0.06 | The hub of open AI models: model, dataset and Spaces search with downloads and likes, model and dataset details, and the papers on Daily Papers. |
| [arXiv](docs/apis/arxiv.md) | 3 | $0.0025–$0.045 | The open preprint server for research papers: paper search, paper details with the abstract, authors and categories, and the newest papers in a subject category. |
| [Hacker News](docs/apis/hackernews.md) | 5 | $0.009–$0.035 | Y Combinator's tech news community: the front page, Ask HN and Show HN, story search with points and comment counts, and a story's comment thread. |
| [Discourse forums](docs/apis/discourse.md) | 3 | $0.007–$0.022 | Four AI and developer forums run on Discourse (Hugging Face, OpenAI, PyTorch and Cursor): the latest topics, full-text post search and a topic's posts. |
| [Discord](docs/apis/discord.md) | 3 | $0.0025–$0.007 | Public Discord servers: a server's profile by invite (members, online, boosts, features) and its public widget. |
| [Steam](docs/apis/steam.md) | 2 | $0.0025–$0.06 | Valve's PC game store: a game's store page with price, discount, user reviews and players online, and the game's news. |
| [DeviantArt](docs/apis/deviantart.md) | 3 | $0.005–$0.30 | The online art community: artwork search, artwork details with views, favourites and tags, and a creator's gallery. |
| [Alibaba.com](docs/apis/alibaba_intl.md) | 18 | $0.0025–$0.06 | The global B2B marketplace where importers buy from manufacturers: buyers' requests (RFQs) and their details, supplier search and each category's top suppliers, supplier reviews, related, customizable and image-matched products, and shipping estimates. |
| [Wikipedia](docs/apis/wikipedia.md) | 5 | $0.0025–$0.19 | The free encyclopedia in over 300 languages: article search with excerpts, the articles in a category, and the same article in other languages. |
| [Lobsters](docs/apis/lobsters.md) | 8 | $0.0025–$0.06 | The invitation-only tech link community: the stories with the newest comments, the stories linking to a site, and every tag, with votes, comment counts and tags. |
| [VK (VKontakte)](docs/apis/vk.md) | 3 | $0.0025–$0.035 | Russia's largest social network: a public community's profile with subscribers, and the latest posts on its wall. |
| [Upwork](docs/apis/upwork.md) | 2 | $0.0025–$0.0035 | The freelance work marketplace: a public job posting with its budget or hourly range, skills, proposals and the client's anonymous hiring record. |
| [Truth Social](docs/apis/truthsocial.md) | 5 | $0.0035 | The social network founded by Donald Trump: a post by link, prominent accounts' profiles, posts and replies, and the posts trending now. |
| [Snapchat](docs/apis/snapchat.md) | 5 | $0.0035–$0.005 | Public creator profiles with subscribers, the snaps in a creator's public story and highlights, and Spotlight videos with views and shares. |
| [Kick](docs/apis/kick.md) | 4 | $0.005 | The live streaming platform: whether a channel is live now with viewers, title and category, a channel's follower count, and replays and clips by link. |
| [Yahoo Finance](docs/apis/yahoo_finance.md) | 7 | $0.0035 | Market data by ticker: a quote, price history from minutes to decades, news, financial statements, analyst ratings and the option chain, and the gainers, losers, most active and fund boards. |
| [Stock Analysis](docs/apis/stockanalysis.md) | 1 | $0.016 | Key statistics of US-listed companies: valuation, ratios, margins, dividends, short interest, analyst forecasts and more, section by section. |
| [Nasdaq](docs/apis/nasdaq.md) | 2 | $0.016 | Earnings per share by quarter with estimates and surprises, and institutional ownership with the largest holders, for US-listed companies. |
| [Company data](docs/apis/company_data.md) | 4 | $0.0025–$0.045 | Companies worldwide: a company's profile by its domain, companies that fit a description, brands by name, and a company's peers and competitors. Company-level data only. |
| [Realtor.com](docs/apis/realtor.md) | 2 | $0.0035 | US homes for sale, sold and for rent by ZIP code or city, and one home's details: price, beds, baths, area, year built and sale dates. No agent contact details. |
| [Zillow](docs/apis/zillow.md) | 2 | $0.0035 | US homes by city, neighborhood or ZIP code, and one home's Zestimate, rent Zestimate, tax assessment and last sale. No agent contact details. |
| [Crypto](docs/apis/crypto.md) | 7 | $0.0035–$0.022 | Tokens: a token's price now and its recent price history, the top 20 tokens by market value, 24-hour traded value or change (all tokens or a category such as AI, DeFi, layer 1, layer 2 or meme), a token's supply today and day by day, the exchanges that list it, and crypto news from 13 outlets. |
| [Polymarket](docs/apis/polymarket.md) | 9 | $0.0025–$0.016 | The prediction market: events and markets with the price of each outcome (the chance the market gives it), traded value and liquidity, a market's latest trades, the series its events belong to, and every sport and league it has markets on. Who traded is never given. |
| [Tokopedia](docs/apis/tokopedia.md) | 16 | $0.0025–$0.022 | One of Indonesia's biggest marketplaces: product search with prices and units sold, a product's details, reviews and rating breakdown, a product's variants with their prices and stock, and its related products, a store's profile, ratings, shelves, products and reviews, the store search, the category tree and a category's products, today's deals and search suggestions. |
| [Trendyol](docs/apis/trendyol.md) | 17 | $0.0025–$0.035 | Turkey's biggest marketplace: product search, a product's details and every seller's offer for it, reviews, what buyers also bought, the search filters for a word, a store's profile, products and every review of them, a category's or brand's best sellers, a category's top 100, the category tree, a product's daily prices, its questions and similar products, how buyers rated a store's service, and the trending searches. |
| [PTT](docs/apis/ptt.md) | 6 | $0.0025–$0.028 | Taiwan's biggest forum: the busiest boards and the board directory, a board's latest posts, search within a board, a post's full text with its pushes and boos, and its comments. |
| [SEO data](docs/apis/seo.md) | 15 | $0.045–$0.38 | Search and link data for any website: Google keyword figures, ideas and monthly volume; a domain's Google rankings, search competitors and ranked keywords, and the keywords two domains share; a site's backlinks, linking domains, anchor texts, most-linked pages and link history. Domain and page level only. |
| [Craigslist](docs/apis/craigslist.md) | 5 | $0.0025–$0.0035 | The city classifieds site: its city sites and categories, search-box suggestions, listings in a city by keyword, section and price, and one listing's full text, price and details. Who posted, phone numbers, emails and map positions are never given; resumes, community posts, gigs, room shares and wanted ads are left out. |
| [Expedia](docs/apis/expedia.md) | 4 | $0.0035 | The travel booking site: hotel search with nightly prices, guest ratings and discounts, one hotel's address, scores and what guests liked, its guest reviews, and rental car prices for a place and dates. |
| [Nextdoor](docs/apis/nextdoor.md) | 2 | $0.0035 | The neighborhood network, at city level only: a city's neighborhoods, and its profile on Nextdoor with residents, average age and income, homeowners, Nextdoor's scores and how many local businesses, groups, listings and events it has. Nothing from residents' own posts or pages. |
| [XING](docs/apis/xing.md) | 3 | $0.0035 | The German-speaking professional network, jobs and companies only: job search by keyword and city with salary ranges, one job's full description, and a company's page with its size, industry, followers and kununu rating. No personal profiles. |
| [Lemmy](docs/apis/lemmy.md) | 4 | $0.0035 | The federated link aggregator, run on many servers: a community's posts, a server's front page, post search and the comments in a community, with upvotes, downvotes and net scores. |
| [Mastodon](docs/apis/mastodon.md) | 3 | $0.0035 | The federated microblog network: a server's public timeline, its trending posts and one account's posts, with likes, boosts, replies, language and hashtags. Follower and following lists are never given. |
| [LowEndTalk](docs/apis/lowendtalk.md) | 3 | $0.0025 | The forum for low-cost servers and hosting deals: a category's discussions and the most recently active across the forum, each with the start of its opening post, and a discussion's replies. |
| [Odysee](docs/apis/odysee.md) | 9 | $0.0025–$0.075 | The video platform on the LBRY network: a tag's or a category's videos, video search, what is trending, one channel's uploads, one video and the videos related to it, channel search and the channels live now, with views, length, languages and tags. |
| [Rumble](docs/apis/rumble.md) | 6 | $0.0035 | The video platform: one video with views, votes, comments and length, video search, the trending list for a period, a channel's videos and profile, and a video's comments. |
| [Tumblr](docs/apis/tumblr.md) | 3 | $0.028–$0.075 | The blogging platform: a tag's posts, post search and one blog's posts, each with its kind, notes (likes and reblogs together) and tags. |
| [Dribbble](docs/apis/dribbble.md) | 1 | $0.0035 | The designers' showcase: design shot search by keyword, with the designer or studio, views, likes, tags and the preview image. |
| [Gab](docs/apis/gab.md) | 1 | $0.0035 | The social network for short posts: one post by its link, with its text, author, time, likes, reposts, replies and pictures. |
| [Kalshi](docs/apis/kalshi.md) | 1 | $0.016 | The US-regulated prediction market: a market's price history in minute, hourly or daily bars, with the Yes bid and ask, the volume traded and open interest. Who traded is never given. |
| [Eventbrite](docs/apis/eventbrite.md) | 3 | $0.0035–$0.035 | The ticketing site for live events: the popular organizers in a city, an organizer's page with how many events it has hosted and its followers, and its events with dates, venues and ticket status. |
| [Bing](docs/apis/bing.md) | 1 | $0.0025 | Microsoft's search engine: the first page of results for a query in a chosen market, with rank, title, link, the address as Bing prints it, snippet and date where shown. |
| [DuckDuckGo](docs/apis/duckduckgo.md) | 1 | $0.0025 | The private search engine: results for a query by region, 20 a page, with rank, title, link, displayed address and snippet, optionally only pages from the last day, week, month or year. |
| [Web pages](docs/apis/web.md) | 4 | $0.005 | Any public web page by its link, read fresh: its text as clean Markdown for AI models and search indexes, or the HTML the site serves. |
| [Fanqie Novel (番茄小说)](docs/apis/fanqie.md) | 3 | $0.007–$0.06 | ByteDance's free web-novel app: its charts by category for male and female readers, the chart categories and a novel's details. |
| [Weidian (微店)](docs/apis/weidian.md) | 4 | $0.0025–$0.045 | China's storefront app for small sellers and brands, shared through WeChat: a product with every option's price and stock, its buyer reviews, a shop's profile and the shop's products. |
| [Coupang](docs/apis/coupang.md) | 6 | $0.0035–$0.06 | Korea's biggest online store, also selling in Taiwan: Coupang Korea's category products, popular and price-drop lists and one product with its price history; Coupang Taiwan's product search and the best sellers of a category. |
| [Wildberries](docs/apis/wildberries.md) | 3 | $0.0025–$0.012 | Russia's biggest online marketplace: a product's listing with its photos, specifications and size table, its buyer reviews with pros and cons, and the questions buyers asked with the seller's answers. |
| [Agoda](docs/apis/agoda.md) | 3 | $0.0025 | A leading travel booking site in Asia: Agoda's city IDs for a place name, hotels in a city for given dates with the price a night before and after tax, guest rating, star class and area, and a hotel's guest reviews with the stay, the kind of trip and the hotel's reply. Reviewers are not named. |
| [Behance](docs/apis/behance.md) | 3 | $0.0025–$0.022 | Adobe's network where designers and studios show their work: project search, the projects on a designer's or studio's profile, and one project with its views, appreciations, comments, tags, tools, colors and content. |
| [Roblox](docs/apis/roblox.md) | 3 | $0.0025–$0.022 | The game platform where players make and play each other's games and dress their avatars: game search with players online and total visits, one game's favorites, votes, server size and description, and the avatar shop's items with their prices in Robux, resale prices and favorites. |
| [Mercari](docs/apis/mercari.md) | 2 | $0.0025–$0.028 | Mercari US (mercari.com), the US second-hand marketplace: item search with prices, condition and status, sold items at the prices their pages show, and one item's description, photos, shipping, likes and the seller's rating and sales. |
| [Ozon](docs/apis/ozon.md) | 2 | $0.0035–$0.035 | One of Russia's biggest online marketplaces (ozon.ru): product search with prices in rubles, discounts, ratings and how many are left, and one product's prices with and without the Ozon Card, stock, specifications, variants, description, photos and the seller's rating and orders. |
| [Amap (高德地图)](docs/apis/amap.md) | 2 | $0.12 | One of China's main map apps: shops and places by keyword in a city or around a point, with the rating, reviews, spend per person, opening hours, how many people viewed and visited them, the dishes or services ordered most, what visitors mention and photos. |
| [All platforms](docs/apis/all.md) | 11 | $0.0025–$0.06 | Hot lists from several platforms in one call: Weibo, Zhihu, Baidu, Toutiao, Douyin, Bilibili, Xiaohongshu and Kuaishou. |
<!-- okdata:platforms:en:end -->

## What is in this repository

```
typescript/    @okdata/sdk on npm: TypeScript SDK (fetch, no runtime dependencies)
python/        okdata on PyPI: Python SDK (httpx), sync and async
cli/           okdata on npm: the command line (find, show, call, login, setup, ...)
docs/          endpoint, platform and object pages (en, zh), agents.md, llms.txt, openapi.json,
               prices.json, mcp-tools.json, catalog.json, errors.json
server.json    the entry for the official MCP Registry (online.okdata/mcp)
scripts/       sync.mjs: refreshes all of the above from the okdata monorepo (maintainers)
```

The catalog, the API and the release process live in a private monorepo; the packages are published from there
and exported here with their generated code (`typescript/src/generated/`, `python/src/okdata/_generated/`)
committed and the few monorepo-only build settings rewritten, so every directory builds and tests on its own.
`docs/` and the platform tables in this README are generated too. Please do not edit generated files by hand;
issues and pull requests on everything else are welcome.

Build and test locally (no key, no network; the tests use local mock servers), more in
[CONTRIBUTING.md](CONTRIBUTING.md):

```bash
npm ci && npm run typecheck && npm test && npm run build        # typescript/ and cli/
cd python && pip install -e '.[dev]' && pytest && mypy
```

Questions and bugs: open an issue. MIT licence. okdata is not affiliated with any of the platforms it reads.

---

<a id="中文"></a>

## 中文

[okdata](https://okdata.online/zh/?src=gh-okdata) 是给 AI 智能体和代码用的社媒数据接口：抖音、小红书、微信（公众号、视频号、搜一搜）、
快手、B站、微博、知乎、TikTok、X、YouTube、Instagram、Reddit、Telegram，以及 Meta 和 Google 的广告库，
能查公开的内容、账号、评论、热榜、字幕、达人和广告。145 个平台、1411 个接口，一个 key，同一种返回结构。
按次或按返回条数付费，最低 $0.00033，不用订阅。你这边不需要平台账号、Cookie，也不用扫码。

这个仓库放的是两个 SDK 和命令行工具的源码，以及给智能体读的文档（每个接口一页中英文 Markdown、`llms.txt`、
OpenAPI 3.1、价目表）。这些都由 API 自己用的同一份接口目录生成，不会和线上对不上。

| | 安装或接入 | 源码 |
|---|---|---|
| TypeScript SDK | [`npm install @okdata/sdk`](https://www.npmjs.com/package/@okdata/sdk) | [`typescript/`](typescript/) |
| Python SDK | `pip install okdata`（[已在 PyPI](https://pypi.org/project/okdata/)） | [`python/`](python/) |
| 命令行 | [`npx okdata`](https://www.npmjs.com/package/okdata) | [`cli/`](cli/) |
| 远程 MCP | `https://api.okdata.online/mcp`（Streamable HTTP） | 托管 |
| 本地 MCP（stdio，给 Claude Desktop 等） | [`npx -y @okdata/mcp`](https://www.npmjs.com/package/@okdata/mcp) | [`mcp-typescript/`](mcp-typescript/)，Python 版：[`mcp-python/`](mcp-python/) |
| Agent Skills | `npx skills add okdataapi/skills` | [okdataapi/skills](https://github.com/okdataapi/skills) |

在 [okdata.online](https://okdata.online/zh/signup/?src=gh-okdata) 注册拿 key，或者用命令行 `npx okdata login`
直接生成一个。key 以 `okd_` 开头，放进环境变量 `OKDATA_API_KEY`，不要写进代码。

### 几行代码

```python
from okdata import OkData

ok = OkData()  # 从 OKDATA_API_KEY 读取 key
page = ok.douyin.list.trends()
for row in page.items:
    print(row["rank"], row["name"], row["heat"])
print("花费: $" + page.cost)
```

```ts
import { OkData } from '@okdata/sdk';

const ok = new OkData(); // 从 OKDATA_API_KEY 读取 key
const page = await ok.weibo.list.trends({});
for (const row of page.items) console.log(row.rank, row.name, row.heat);
```

每个接口都是一个带类型的方法，名字就是接口 ID（`douyin.list.trends` 就是 `ok.douyin.list.trends`，以前的 ID `douyin.trends.list` 也还能用），注释里写着价格。
两个 SDK 都能在花费上限内自动翻页（`ok.pages(...)`、`ok.items(...)`），自动带 `Idempotency-Key`，重试拿回已存的结果时不再扣费。

命令行：

```bash
npx okdata find 小红书 评论                    # 免费、不需要 key：该用哪个接口、多少钱
npx okdata login                              # 打开打印出来的链接确认，key 保存在本机
npx okdata call douyin.search.videos 'query=露营装备' 'sort=latest'
```

### 接到智能体里

对智能体说：“读一下 https://okdata.online/zh/agents.md ，把 okdata 配好，key 在 OKDATA_API_KEY 里。”
或者用命令行写好 MCP 配置：`npx okdata setup --client claude-code`（也支持 `cursor`、`codex`）。
也可以自己加（Claude Code，单引号让配置里只存变量名、不存 key）：

```bash
claude mcp add --transport http --scope user okdata https://api.okdata.online/mcp \
  --header 'Authorization: Bearer ${OKDATA_API_KEY}'
```

MCP 有五个工具：`find`（用中文或英文找接口）、`describe`（看参数、字段和价格）、`account`（余额、扣费明细、用量；
不带 key 时看服务状态）免费；`call` 按接口价格扣费；`read_more` 免费读取被截断的长结果。

### 几个约定

- **扣费**：`meta.billing.amount` 就是这次花的钱（美元）。大多数接口按次计费，少数按返回条数计费、每次有封顶。
  一次调用一页，翻页是新的一次调用。哪些调用计费见[计费说明](https://okdata.online/zh/docs/billing/?src=gh-okdata)。
- **没有单次限价**：旧版 SDK 和命令行里的 `maxPrice` / `max_price` / `--max-price` 已弃用，传了也会被忽略，老代码照常能跑。
  翻多页时用 `maxSpend` / `max_spend` / `--max-spend` 控制总花费。
- **安全重试**：带上 `Idempotency-Key`，24 小时内同一个 key、同一个请求直接返回上次的结果，不再扣费；没收到结果时重发，只扣一次。SDK 和命令行都会自动带。
- **省 token**：`view=compact` 去掉空字段，`fields=id,text,metrics.likes` 只要需要的字段。
- **错误**：返回 `code`、`charged`（是否扣费）、`retry`（要不要重试），见 [docs/zh/errors.md](docs/zh/errors.md)。
- **暂停的接口**：个别接口会暂时停用，调用会返回 `capability_paused`，不扣费。[`GET /v1/catalog/status`](https://api.okdata.online/v1/catalog/status) 能看到现在哪些暂停了；下表和 [docs/](docs/README.md) 不列出它们。

### 平台

每个平台一页，写清各接口的参数、返回字段和价格；全部接口在 [docs/README.md](docs/README.md)，价格数据在
[docs/prices.json](docs/prices.json)。

<!-- okdata:platforms:zh:start -->
| 平台 | 接口数 | 单价 | 能查什么 |
|---|---|---|---|
| [抖音](docs/zh/apis/douyin.md) | 108 | $0.0025–$0.075 | 视频、账号、评论、直播和热搜榜。 |
| [小红书](docs/zh/apis/xiaohongshu.md) | 45 | $0.012–$0.19 | 笔记、博主和大家在搜什么。 |
| [微信公众号](docs/zh/apis/wechat_mp.md) | 15 | $0.009–$0.38 | 公众号文章和历史文章，不用扫码。 |
| [B站](docs/zh/apis/bilibili.md) | 65 | $0.0025–$0.095 | 视频、评论、直播和热门榜，以及番剧影视片库和排行榜、整季剧集和全部点评。 |
| [微博](docs/zh/apis/weibo.md) | 43 | $0.0025–$0.06 | 微博、账号、头条文章和音频、直播间、视频频道、热搜榜和今日热搜及每条热搜的记录，以及话题和关键词的数据走势。 |
| [TikTok](docs/zh/apis/tiktok.md) | 56 | $0.0025–$0.12 | 全球的视频、账号、评论和直播，以及账号粉丝的国家分布。 |
| [X（推特）](docs/zh/apis/x.md) | 22 | $0.00033–$0.06 | 帖子、账号、搜索和趋势，以及热门账号榜和一周浏览量最高的帖子榜。 |
| [YouTube](docs/zh/apis/youtube.md) | 26 | $0.0025–$0.06 | 视频、评论和字幕，热门 Shorts、话题标签页和频道内搜索，直播观看最多的游戏及其直播，以及 YouTube Music 排行榜和新发行。 |
| [Meta 广告库](docs/zh/apis/meta.md) | 5 | $0.005 | Facebook 和 Instagram 上在投的广告，按关键词或广告主查。 |
| [Google](docs/zh/apis/google.md) | 36 | $0.0025–$0.19 | 网页搜索结果、新闻、图片、购物和地图商户，以及广告透明中心里的广告主和广告。 |
| [Instagram](docs/zh/apis/instagram.md) | 29 | $0.0025–$0.022 | 账号、帖子和 Reels、评论、话题，以及 Reel 里说了什么。 |
| [Reddit](docs/zh/apis/reddit.md) | 19 | $0.0025–$0.005 | 帖子、评论、社区、用户和正在热的内容。 |
| [快手](docs/zh/apis/kuaishou.md) | 24 | $0.0025–$0.06 | 视频、账号、评论、直播和热榜，以及小店商品、带图评价和店铺。 |
| [知乎](docs/zh/apis/zhihu.md) | 36 | $0.0025–$0.06 | 问题和回答、文章、专栏、用户和热榜。 |
| [微信视频号](docs/zh/apis/wechat_channels.md) | 18 | $0.022–$0.19 | 视频号的视频、账号、评论、直播和回放，不用扫码。 |
| [微信搜一搜](docs/zh/apis/wechat.md) | 5 | $0.022–$0.19 | 微信搜一搜：公众号文章、视频号视频和小程序。 |
| [Facebook](docs/zh/apis/facebook.md) | 17 | $0.0025–$0.075 | 按关键词搜公开帖子，主页的帖子、视频和评价，帖子下的评论和回复，以及 Facebook Answers 问答页。 |
| [LinkedIn](docs/zh/apis/linkedin.md) | 13 | $0.005–$0.12 | 按关键词或公司查招聘职位，公司主页和公司动态，以及单条公开帖子。 |
| [Threads](docs/zh/apis/threads.md) | 16 | $0.0025–$0.005 | 按关键词搜热门帖子和搜索联想词、单条帖子和整串帖子、账号最新帖子和图片视频帖，以及帖子下的回复。 |
| [Telegram](docs/zh/apis/telegram.md) | 7 | $0.0025 | 公开频道和频道消息。 |
| [Pinterest](docs/zh/apis/pinterest.md) | 40 | $0.0025–$0.095 | 大家收藏灵感图片的平台：Pin 搜索、带收藏数和外链的 Pin 详情，以及画板里的 Pin。 |
| [Flickr](docs/zh/apis/flickr.md) | 6 | $0.005–$0.035 | 全球摄影爱好者的照片分享社区：照片搜索、带浏览数、收藏数、标签和版权协议的照片详情、账号公开发布的照片、标签下的最新照片，以及群组的照片池和讨论。 |
| [亚马逊](docs/zh/apis/amazon.md) | 18 | $0.0025–$0.60 | 22 个国家站点的商品搜索、详情、评论和畅销榜，评分汇总，18 个站点的今日特价，以及 amazon.com 的卖家资料和搜索联想词。 |
| [速卖通](docs/zh/apis/aliexpress.md) | 5 | $0.0025–$0.022 | 商品搜索和详情、买家评价和评分汇总，以及店铺评分，价格以美元计。 |
| [淘宝天猫](docs/zh/apis/taobao.md) | 10 | $0.007–$0.095 | 商品搜索、带 SKU 的详情、买家评价、店铺商品、类目商品和热搜词。 |
| [1688](docs/zh/apis/alibaba_1688.md) | 46 | $0.0035–$0.06 | 批发货源：商品、阶梯价、供应商、采购商评价、热搜词和搜索联想词。 |
| [闲鱼](docs/zh/apis/xianyu.md) | 7 | $0.0025–$0.06 | 二手商品：搜索、标价和卖家、热搜词和搜索联想词。 |
| [京东](docs/zh/apis/jd.md) | 13 | $0.005–$0.48 | 商品搜索、带规格的详情、详情图、查价、买家评价、店铺商品和搜索联想词。 |
| [抖音电商](docs/zh/apis/douyin_shop.md) | 4 | $0.06–$0.095 | 精选联盟商品和佣金比例、销量、评价和店铺。 |
| [今日头条](docs/zh/apis/toutiao.md) | 12 | $0.0025–$0.06 | 头条文章全文、视频、评论和头条号资料。 |
| [西瓜视频](docs/zh/apis/xigua.md) | 7 | $0.0025–$0.06 | 西瓜视频的搜索、视频数据、评论、创作者资料和作品列表。 |
| [百度](docs/zh/apis/baidu.md) | 6 | $0.0025–$0.075 | 国内最大的搜索引擎：百度热搜（带热度）、关键词的百度指数、网站收录量、贴吧热议榜，以及百度地图地点搜索和地点详情（含最近评价）。 |
| [Bluesky](docs/zh/apis/bluesky.md) | 5 | $0.0025 | Bluesky 上的公开账号、发帖和帖子下的回复，也能按关键词找人。 |
| [苹果应用商店](docs/zh/apis/app_store.md) | 9 | $0.0025–$0.06 | 各国家/地区 App Store 里的应用：应用搜索、价格、评分、版本、开发者，用户最新写下的评论、版本历史和隐私标签，排行榜、相似应用和开发者的全部应用，以及商店的搜索联想词。 |
| [Twitch](docs/zh/apis/twitch.md) | 6 | $0.0035–$0.005 | 直播平台：主播此刻是否在直播，以及在线人数、直播标题、游戏分类和开播时间；还有单个剪辑的播放量和可播放链接。 |
| [豆瓣电影](docs/zh/apis/douban.md) | 10 | $0.0025–$0.06 | 中国观众怎么评价影视：条目、评分、影评、短评和近期热门。 |
| [IMDb](docs/zh/apis/imdb.md) | 17 | $0.022 | 影视条目：评分、演职员、剧情、票房、奖项、Top 250 榜单和娱乐新闻。 |
| [优酷](docs/zh/apis/youku.md) | 4 | $0.007–$0.035 | 视频搜索、视频详情和创作者账号。 |
| [Lemon8](docs/zh/apis/lemon8.md) | 6 | $0.0025–$0.005 | TikTok 母公司的生活方式种草 App：帖子搜索、带浏览和收藏数的帖子、评论、账号信息和热搜。 |
| [小宇宙](docs/zh/apis/xiaoyuzhou.md) | 1 | $0.016 | 国内播客 App：免费单集的完整文字稿（带时间），以及单集标题、节目名和时长。 |
| [Apple 播客](docs/zh/apis/apple_podcasts.md) | 1 | $0.016 | 按单集链接取任一节目近期单集的完整文字稿（带时间），以及单集标题、节目名和时长。 |
| [皮皮虾](docs/zh/apis/pipixia.md) | 10 | $0.0025 | 字节跳动旗下的搞笑短视频社区：作品搜索、作品详情、神评论和热榜。 |
| [网易云音乐](docs/zh/apis/netease_music.md) | 8 | $0.0025–$0.06 | 国内音乐平台：任意官方榜单里的歌和榜单目录、新歌速递、歌曲详情（含歌词）和音乐百科、热门歌手和歌手榜。 |
| [爱奇艺](docs/zh/apis/iqiyi.md) | 8 | $0.0035–$0.095 | 国内长视频平台：视频搜索，带热度、点赞和评论；分类热榜，带每部作品的热度。 |
| [红果短剧](docs/zh/apis/hongguo.md) | 18 | $0.0035–$0.06 | 字节跳动旗下的短剧 App：全站剧目清单、按题材列剧（带热度和评分）、预约上线日历、剧评和单集点赞评论数。 |
| [虎扑](docs/zh/apis/hupu.md) | 3 | $0.035–$0.06 | 国内体育和男性生活社区：板块帖子、帖子详情（浏览和推荐数）和回复（亮数）。 |
| [V2EX](docs/zh/apis/v2ex.md) | 2 | $0.016–$0.075 | 国内程序员和创作者社区：全站最新主题和节点下的主题，带正文和回复数。 |
| [NodeSeek](docs/zh/apis/nodeseek.md) | 4 | $0.0025 | 中文服务器与 VPS 论坛：某个板块的帖子、全站最新帖子、单个帖子的全文（带浏览量和点赞数），以及按楼层排列的回复。 |
| [少数派](docs/zh/apis/sspai.md) | 2 | $0.016–$0.06 | 国内数字生活和效率媒体：首页推荐文章和标签下的文章，带点赞和评论数。 |
| [东方财富股吧](docs/zh/apis/guba.md) | 1 | $0.06 | 国内最大的股民社区：个股吧帖子，带阅读、评论、点赞和转发数。 |
| [Bangumi 番组计划](docs/zh/apis/bangumi.md) | 2 | $0.035–$0.06 | ACG 作品数据库：条目搜索和详情，带 10 分制评分、站内排名和想看、在看、看过人数。 |
| [猫眼](docs/zh/apis/maoyan.md) | 16 | $0.007–$0.48 | 国内电影票务平台：各城市正在热映和即将上映的影片、带评分和想看人数的影片详情、影院场次和票价，以及单日和实时票房。 |
| [大众点评](docs/zh/apis/dianping.md) | 11 | $0.007–$0.06 | 国内本地生活点评平台：店铺评分和人均消费，各城市必吃榜、必玩榜、必住榜，热门榜和探店笔记。 |
| [美团](docs/zh/apis/meituan.md) | 9 | $0.007–$0.06 | 国内本地生活服务平台：店铺评分、团购和相册，各城市必吃榜和必玩榜，以及城市的行政区、商圈和各区域美食店数。 |
| [拼多多](docs/zh/apis/pinduoduo.md) | 16 | $0.007–$0.06 | 国内低价电商平台：百亿补贴商品和补贴判定、限时秒杀、频道商品、直播间和选品分类。 |
| [稀土掘金](docs/zh/apis/juejin.md) | 3 | $0.035 | 国内开发者技术社区：推荐文章（带阅读、点赞和收藏数）和文章全文。 |
| [得物](docs/zh/apis/dewu.md) | 3 | $0.0025–$0.022 | 国内潮流和球鞋鉴定交易平台：商品当前最低价、各尺码价格区间、发售价、货号和尺码，以及国际站（POIZON）的商品搜索和每个尺码的韩元价格。 |
| [转转](docs/zh/apis/zhuanzhuan.md) | 21 | $0.007–$0.06 | 国内二手手机数码交易和回收平台：官方验机商品和验机报告、卖家主页、机型二手行情、买家评价、成交记录和验机记录、回收估价、回收行情和价目表、回收成交记录、回收热门机型、压价瑕疵、黄金回收价、热销机型榜、新上架商品、同款在售和品类品牌机型目录。 |
| [百度贴吧](docs/zh/apis/tieba.md) | 3 | $0.035–$0.095 | 国内老牌兴趣社区，一个话题一个吧：某个吧的帖子，可按最新回复、最新发帖或只看精品帖，带首楼开头文字、图片、发帖人、回复数和点赞数。 |
| [斗鱼](docs/zh/apis/douyu.md) | 3 | $0.0025–$0.19 | 国内游戏直播平台：直播分区、某个分区正在直播的房间（带斗鱼热度），以及单个直播间：是否在播、标题、分区、开播时间和主播。 |
| [懂车帝](docs/zh/apis/dongchedi.md) | 6 | $0.028–$0.095 | 字节跳动旗下汽车平台：作品搜索和详情、创作者搜索和作品、新车上市日历，以及车型在某个城市的经销商报价和车主成交价。 |
| [汽车之家](docs/zh/apis/autohome.md) | 4 | $0.028 | 汽车资讯网站：文章搜索、文章和视频详情（带浏览和评论数），以及作者的作品列表。 |
| [易车](docs/zh/apis/yiche.md) | 5 | $0.028–$0.15 | 汽车资讯和视频平台：文章和视频详情、账号搜索和账号的作品列表。 |
| [百家号](docs/zh/apis/baijiahao.md) | 4 | $0.028 | 百度的内容平台：作品搜索、视频详情、账号搜索和账号资料。 |
| [国内新闻](docs/zh/apis/news.md) | 5 | $0.0025–$0.005 | 国内新闻：按分类、关键词或地区取，标题、来源、时间、链接和配图。 |
| [企业工商](docs/zh/apis/company.md) | 3 | $0.016–$0.028 | 企业工商登记（按名称或统一社会信用代码查）、网站 ICP 备案和企业名下 App 的备案。 |
| [AI 搜索](docs/zh/apis/ai_search.md) | 13 | $0.0025–$0.06 | 豆包、DeepSeek、Kimi、元宝、千问、百度 AI，以及海外的 ChatGPT、Gemini、Perplexity、Microsoft Copilot 和 Google AI 模式、AI 概览的回答及引用网页，看品牌在 AI 回答里的露出（GEO）。 |
| [Shopee 虾皮](docs/zh/apis/shopee.md) | 11 | $0.0025–$0.075 | 东南亚、台湾和拉美的主流电商平台：商品搜索和详情、买家评价、店铺和官方店目录、限时抢购、热门搜索和搜索联想词。 |
| [eBay](docs/zh/apis/ebay.md) | 7 | $0.0025–$0.007 | 在售商品、商品详情、商品的真实成交价、卖家的在售商品和买家给卖家的评价，以及搜索联想词。 |
| [Trustpilot](docs/zh/apis/trustpilot.md) | 2 | $0.0035 | 客户如何评价一家企业（按网站域名）：TrustScore、各星级分布和评论正文。 |
| [G2](docs/zh/apis/g2.md) | 5 | $0.0035 | 企业软件的用户评分：软件搜索、产品详情、评分，以及带优缺点的用户评论。 |
| [Yelp](docs/zh/apis/yelp.md) | 2 | $0.0035 | 美国等地的本地商家：按关键词和城市搜索，评分、价位和顾客评论。 |
| [Tripadvisor 猫途鹰](docs/zh/apis/tripadvisor.md) | 3 | $0.0035 | 全球的酒店、餐厅和景点：评分、城市排名、详情和旅客评论。 |
| [Google Play](docs/zh/apis/google_play.md) | 13 | $0.0035–$0.035 | 各国家/地区 Google Play 里的安卓应用：应用搜索和搜索联想词、带安装量和各星级分布的应用详情，以及用户评论。 |
| [Similarweb](docs/zh/apis/similarweb.md) | 3 | $0.0035 | 按域名查网站流量估算：月访问量、排名、访问质量、流量来源、访客画像和相似网站。 |
| [Walmart 沃尔玛](docs/zh/apis/walmart.md) | 10 | $0.0025–$0.12 | Walmart.com 商品：带价格、评分和库存的搜索，商品详情和评分汇总，类目畅销榜、搜索联想词，以及第三方卖家和它们的商品。 |
| [Etsy](docs/zh/apis/etsy.md) | 4 | $0.0035 | 手工和复古商品：商品搜索、商品详情、店铺资料和店铺的买家评价。 |
| [Temu](docs/zh/apis/temu.md) | 2 | $0.0035–$0.007 | Temu 商品：带价格、折扣和销量的搜索，以及带款式和规格参数的商品详情。 |
| [GitHub](docs/zh/apis/github.md) | 12 | $0.0025–$0.06 | 公开代码仓库：仓库详情、账号的仓库、热门仓库、Issue 和 Pull Request、Issue 搜索和评论，以及 GitHub MCP 注册表里的 MCP 服务。 |
| [Dailymotion](docs/zh/apis/dailymotion.md) | 4 | $0.0035 | 欧洲视频平台：视频搜索和详情、频道资料及其最新视频。 |
| [SoundCloud](docs/zh/apis/soundcloud.md) | 4 | $0.0035 | 独立音乐人的音乐和音频平台：音轨搜索和详情（含播放、点赞、转发），以及创作者资料。 |
| [Spotify](docs/zh/apis/spotify.md) | 8 | $0.0025–$0.0035 | 全球最大的音乐流媒体平台：歌曲搜索、带总播放量的歌曲详情，以及带月听众和热门歌曲的歌手资料。 |
| [Medium](docs/zh/apis/medium.md) | 7 | $0.0035–$0.06 | 英文博客写作平台：某个标签、某位作者或某个专栏下的最新文章。 |
| [Substack](docs/zh/apis/substack.md) | 5 | $0.0035–$0.005 | 付费和免费通讯（newsletter）平台：全站文章搜索、通讯搜索和资料（含订阅人数）、最新文章，以及带点赞、评论和转发的文章详情。 |
| [Naver](docs/zh/apis/naver.md) | 10 | $0.0025–$0.095 | 韩国最大的门户网站：博客搜索（含全文和文中提到的店铺地点）、文章详情和评论、Naver 地图上的地点评价，以及搜索联想词。 |
| [Booking.com 缤客](docs/zh/apis/booking.md) | 4 | $0.0035 | 全球酒店和住宿：按城市搜索、带各分项住客评分的住宿详情，以及住客点评。 |
| [Glassdoor](docs/zh/apis/glassdoor.md) | 5 | $0.0035 | 员工眼中的雇主：企业搜索和资料、员工评价、各职位薪资汇总和在招职位。只有企业数据，不含个人信息。 |
| [Indeed](docs/zh/apis/indeed.md) | 2 | $0.0035 | 全球最大的招聘网站：带薪资的职位搜索，以及员工对企业的评分。只有企业数据，不含个人信息。 |
| [Airbnb 爱彼迎](docs/zh/apis/airbnb.md) | 3 | $0.0035 | 全球短租住宿：带评分、可住人数和设施的房源详情，以及房客评价。不含房东和房客个人信息。 |
| [Product Hunt](docs/zh/apis/producthunt.md) | 5 | $0.0035–$0.06 | 科技新品的发布平台：当日、本周或本月的热门新品榜，以及周榜、月榜和年榜。 |
| [Hugging Face](docs/zh/apis/huggingface.md) | 6 | $0.0025–$0.06 | AI 开源模型社区：模型、数据集和 Spaces 应用搜索（带下载量和点赞数）、模型和数据集详情，以及每日论文榜。 |
| [arXiv](docs/zh/apis/arxiv.md) | 3 | $0.0025–$0.045 | 学术论文预印本平台：论文搜索、论文详情（摘要、作者和学科分类）和学科分类下的最新论文。 |
| [Hacker News](docs/zh/apis/hackernews.md) | 5 | $0.009–$0.035 | Y Combinator 旗下的科技资讯社区：首页热门、Ask HN、Show HN、帖子搜索（带得分和评论数）和帖子的评论串。 |
| [Discourse 论坛](docs/zh/apis/discourse.md) | 3 | $0.007–$0.022 | 四个基于 Discourse 的 AI 开发者论坛（Hugging Face、OpenAI、PyTorch 和 Cursor）：最新主题、全文搜帖和主题下的楼层。 |
| [Discord](docs/zh/apis/discord.md) | 3 | $0.0025–$0.007 | Discord 公开服务器：按邀请码取服务器资料（成员数、在线数、助力和功能）和公开挂件。 |
| [Steam](docs/zh/apis/steam.md) | 2 | $0.0025–$0.06 | Valve 的 PC 游戏商店：游戏商店页（价格、折扣、评测数和在线人数）和游戏公告资讯。 |
| [DeviantArt](docs/zh/apis/deviantart.md) | 3 | $0.005–$0.30 | 海外艺术创作社区：作品搜索、作品详情（浏览、收藏和标签）和创作者画廊。 |
| [阿里巴巴国际站](docs/zh/apis/alibaba_intl.md) | 18 | $0.0025–$0.06 | 全球 B2B 外贸批发平台：海外买家的采购需求（RFQ）和详情、供应商搜索和类目供应商排行、供应商评价、相关商品、可定制商品、以图搜货，以及运费估算。 |
| [维基百科](docs/zh/apis/wikipedia.md) | 5 | $0.0025–$0.19 | 300 多种语言的免费百科全书：词条搜索（带摘要）、分类下的词条，以及同一词条的其他语言版本。 |
| [Lobsters](docs/zh/apis/lobsters.md) | 8 | $0.0025–$0.06 | 邀请制的技术链接分享社区：最近有新评论的帖子、链接到某个网站的帖子和全部标签，带得票、评论数和标签。 |
| [VK](docs/zh/apis/vk.md) | 3 | $0.0025–$0.035 | 俄罗斯最大的社交网络：公开社区的资料（订阅数）和社区墙上的最新帖子。 |
| [Upwork](docs/zh/apis/upwork.md) | 2 | $0.0025–$0.0035 | 海外自由职业外包平台：公开项目需求，带预算或时薪范围、技能、投标数和雇主的匿名雇佣记录。 |
| [Truth Social](docs/zh/apis/truthsocial.md) | 5 | $0.0035 | 特朗普创办的社交平台：按链接取帖子，知名账号的资料、帖子和回复，以及此刻的热门帖子。 |
| [Snapchat](docs/zh/apis/snapchat.md) | 5 | $0.0035–$0.005 | 公开创作者资料（含订阅数）、创作者公开快拍和精选里的快拍，以及带播放和分享数的 Spotlight 视频。 |
| [Kick](docs/zh/apis/kick.md) | 4 | $0.005 | 直播平台：频道此刻是否在直播（含观看人数、标题和分类）、频道粉丝数，以及按链接取直播回放和剪辑。 |
| [Yahoo Finance 雅虎财经](docs/zh/apis/yahoo_finance.md) | 7 | $0.0035 | 按代码取行情数据：报价、从分钟到数十年的历史价格、新闻、财务报表、分析师评级和期权链，以及涨跌幅、成交活跃和基金等榜单。 |
| [Stock Analysis](docs/zh/apis/stockanalysis.md) | 1 | $0.016 | 美股上市公司的关键指标：估值、各项比率、利润率、股息、做空、分析师预测等，按分组返回。 |
| [Nasdaq 纳斯达克](docs/zh/apis/nasdaq.md) | 2 | $0.016 | 美股上市公司的季度每股收益（含预期和超预期幅度），以及机构持股汇总和前 20 大持股机构。 |
| [全球企业数据](docs/zh/apis/company_data.md) | 4 | $0.0025–$0.045 | 全球公司：按域名查企业概况、按一句描述找公司、按名称查品牌，以及一家公司的同行和竞争对手。只有公司层面的数据。 |
| [Realtor.com](docs/zh/apis/realtor.md) | 2 | $0.0035 | 美国房源：按邮编或城市找在售、已售和出租的房子，以及单套房子的详情：价格、卧室和卫生间、面积、建成年份和成交日期。不含经纪人联系方式。 |
| [Zillow](docs/zh/apis/zillow.md) | 2 | $0.0035 | 美国房源：按城市、街区或邮编找房子，以及单套房子的 Zestimate 估价、租金估价、税务评估和上次成交。不含经纪人联系方式。 |
| [加密货币](docs/zh/apis/crypto.md) | 7 | $0.0035–$0.022 | 加密货币：代币的现价和近期价格走势，按市值、24 小时成交额或涨跌排的前 20 名代币（可看全部或 AI、DeFi、公链、二层网络、Meme 等分类），代币今天和每天的流通量、上线的交易所，以及 13 家加密媒体的新闻。 |
| [Polymarket](docs/zh/apis/polymarket.md) | 9 | $0.0025–$0.016 | 预测市场：事件和市场及每个结果的价格（市场给出的概率）、成交额和流动性、某个市场的最新成交、事件所属的系列，以及有市场的全部体育项目和联赛。不提供交易者信息。 |
| [Tokopedia](docs/zh/apis/tokopedia.md) | 16 | $0.0025–$0.022 | 印尼头部电商平台之一：商品搜索（含价格和销量）、商品详情、评价和评分分布、各规格的价格和库存、相关商品，店铺资料、评分、货架、在售商品和全店评价，店铺搜索、类目树和类目商品、今日促销和搜索联想词。 |
| [Trendyol](docs/zh/apis/trendyol.md) | 17 | $0.0025–$0.035 | 土耳其最大的电商平台：商品搜索、商品详情及各卖家报价、评价、买了又买、搜索词的筛选项、店铺资料、在售商品及全店评价、类目或品牌的畅销商品、类目榜前 100、类目树、商品每日价格、商品问答和相似商品、店铺服务评分，以及热搜词。 |
| [PTT 批踢踢](docs/zh/apis/ptt.md) | 6 | $0.0025–$0.028 | 台湾最大的论坛：热门看板和看板目录、看板最新帖子、看板内搜索、帖子全文及推嘘数，以及帖子的推文。 |
| [SEO 数据](docs/zh/apis/seo.md) | 15 | $0.045–$0.38 | 任意网站的搜索和外链数据：Google 关键词指标、相关词和逐月搜索量；域名的 Google 排名、搜索竞品、排名关键词以及两个域名的共同关键词；网站的外链、引用域名、锚文本、外链最多的页面和外链历史。只到域名和页面层面。 |
| [Craigslist](docs/zh/apis/craigslist.md) | 5 | $0.0025–$0.0035 | 美国等地的城市分类信息网站：城市站点和类目、搜索联想词，按关键词、版块和价格搜某个城市的帖子，以及单个帖子的全文、价格和详情。不提供发帖人、电话、邮箱和地图位置；简历、社区帖、零工、合租和求购帖不在范围内。 |
| [Expedia 亿客行](docs/zh/apis/expedia.md) | 4 | $0.0035 | 旅行预订平台：酒店搜索（每晚价格、住客评分和折扣）、单个酒店的地址、分项评分和住客好评要点、住客评价，以及某地某日期的租车报价。 |
| [Nextdoor](docs/zh/apis/nextdoor.md) | 2 | $0.0035 | 邻里社区网络，只到城市一级：某个城市的社区列表，以及它在 Nextdoor 上的概况（居民数、平均年龄和收入、自有住房比例、Nextdoor 的评分，本地商家、小组、二手帖和活动数量）。不提供居民个人的帖子和主页。 |
| [XING](docs/zh/apis/xing.md) | 3 | $0.0035 | 德语区职业社交网络，只含职位和公司：按关键词和城市搜职位（含薪资范围）、单个职位的完整描述，以及公司主页（规模、行业、关注人数和 kununu 评分）。不提供个人资料。 |
| [Lemmy](docs/zh/apis/lemmy.md) | 4 | $0.0035 | 分布在多个服务器上的联邦式链接聚合社区：某个社区的帖子、某个服务器的首页、帖子搜索和社区里的评论，带赞、踩和净分。 |
| [Mastodon](docs/zh/apis/mastodon.md) | 3 | $0.0035 | 联邦式微博网络（长毛象）：某个服务器的公开时间线、热门嘟文和某个账号的嘟文，带点赞、转嘟、回复数、语言和话题标签。不提供关注和粉丝列表。 |
| [LowEndTalk](docs/zh/apis/lowendtalk.md) | 3 | $0.0025 | 低价服务器和主机优惠论坛：某个分类的讨论和全站最近活跃的讨论（带主楼开头约 300 字），以及单个讨论的回复。 |
| [Odysee](docs/zh/apis/odysee.md) | 9 | $0.0025–$0.075 | 基于 LBRY 网络的视频平台：标签或分类下的视频、视频搜索、热门视频、某个频道的上传、单个视频及其相关视频、频道搜索和正在直播的频道，带播放量、时长、语言和标签。 |
| [Rumble](docs/zh/apis/rumble.md) | 6 | $0.0035 | 视频平台：单个视频（播放量、投票、评论数和时长）、视频搜索、某个时间段的热门榜、频道的视频和主页，以及视频评论。 |
| [Tumblr](docs/zh/apis/tumblr.md) | 3 | $0.028–$0.075 | 博客平台（汤博乐）：标签下的帖子、帖子搜索和某个博客的帖子，带帖子类型、热度（点赞加转发）和标签。 |
| [Dribbble](docs/zh/apis/dribbble.md) | 1 | $0.0035 | 设计师作品社区：按关键词搜设计作品，带设计师或工作室、浏览量、点赞数、标签和预览图。 |
| [Gab](docs/zh/apis/gab.md) | 1 | $0.0035 | 以短帖为主的社交网络：按链接取单条帖子，带内容、作者、时间、点赞数、转发数、回复数和图片。 |
| [Kalshi](docs/zh/apis/kalshi.md) | 1 | $0.016 | 美国受监管的预测市场：某个市场按分钟、小时或天的价格走势，带 Yes 买卖价、成交量和未平仓量。不提供交易者信息。 |
| [Eventbrite](docs/zh/apis/eventbrite.md) | 3 | $0.0035–$0.035 | 活动票务平台：某个城市的热门主办方、主办方主页（办过多少场活动、粉丝数），以及它的活动（日期、场地和售票状态）。 |
| [Bing 必应](docs/zh/apis/bing.md) | 1 | $0.0025 | 微软的搜索引擎：按关键词取某个市场的 Bing 搜索结果第一页，带排名、标题、链接、显示网址、摘要，有的带日期。 |
| [DuckDuckGo](docs/zh/apis/duckduckgo.md) | 1 | $0.0025 | 注重隐私的搜索引擎：按关键词和地区取搜索结果，每页 20 条，带排名、标题、链接、显示网址和摘要，可只看最近一天、一周、一月或一年的网页。 |
| [网页](docs/zh/apis/web.md) | 4 | $0.005 | 任意公开网页，按链接现读：正文转成干净的 Markdown（适合 AI 模型和检索索引），或网站返回的 HTML。 |
| [番茄小说](docs/zh/apis/fanqie.md) | 3 | $0.007–$0.06 | 字节跳动的免费网文平台：男频女频分类榜单、榜单分类和小说详情。 |
| [微店](docs/zh/apis/weidian.md) | 4 | $0.0025–$0.045 | 国内小商家和品牌在微信里开店的平台：商品详情（各规格价格和库存）、买家评价、店铺资料和店铺在售商品。 |
| [Coupang 酷澎](docs/zh/apis/coupang.md) | 6 | $0.0035–$0.06 | 韩国最大的电商平台，也在台湾经营：酷澎韩国站的类目商品、热销和降价榜，以及单个商品和它的价格走势；酷澎台湾站的商品搜索和类目畅销榜。 |
| [Wildberries](docs/zh/apis/wildberries.md) | 3 | $0.0025–$0.012 | 俄罗斯最大的电商平台：商品页面信息（图片、参数和尺码表）、买家评价（含优缺点），以及买家提问和卖家的回答。 |
| [Agoda 安可达](docs/zh/apis/agoda.md) | 3 | $0.0025 | 亚洲主流的旅行预订平台：按地名查 Agoda 城市 ID，按城市和日期搜酒店（每晚税前和含税价、住客评分、星级和片区），以及酒店的住客评价（含入住日期、出行类型和酒店回复）。不含评价人。 |
| [Behance](docs/zh/apis/behance.md) | 3 | $0.0025–$0.022 | Adobe 旗下的设计作品展示平台，设计师和工作室在这里发布作品：作品搜索、某个设计师或工作室主页上的作品，以及单个作品的浏览量、赞赏数、评论数、标签、所用工具、配色和作品内容。 |
| [Roblox 罗布乐思](docs/zh/apis/roblox.md) | 3 | $0.0025–$0.022 | 玩家自己做游戏、玩别人做的游戏的游戏平台：按关键词搜游戏（含此刻在线人数和总访问量），单个游戏的收藏、点赞点踩、单服人数和简介，以及虚拟形象商店的道具（Robux 价格、转售价和收藏数）。 |
| [Mercari 美国站](docs/zh/apis/mercari.md) | 2 | $0.0025–$0.028 | Mercari 美国站（mercari.com），美国的二手交易平台：按关键词搜商品（价格、成色、在售或已售），查已售出商品页面上的价格，以及单件商品的描述、图片、运费、点赞数和卖家的评分与卖出件数。 |
| [Ozon](docs/zh/apis/ozon.md) | 2 | $0.0035–$0.035 | 俄罗斯最大的电商平台之一（ozon.ru）：按关键词搜商品（卢布价格、折扣、评分和剩余库存），以及单个商品的用卡价和不用卡价、是否有货、规格参数、可选款式、描述、图片，以及卖家的评分和订单数。 |
| [高德地图](docs/zh/apis/amap.md) | 2 | $0.12 | 国内主流地图 App 之一：按城市或坐标周边、按关键词搜商户和地点，带评分、点评数、人均消费、营业时间、看过和去过的人数、点得最多的菜或服务、来过的人提得最多的特点和图片。 |
| [全网](docs/zh/apis/all.md) | 11 | $0.0025–$0.06 | 一次拿到多个平台的热榜：微博、知乎、百度、头条、抖音、B站、小红书、快手。 |
<!-- okdata:platforms:zh:end -->

`typescript/`、`python/`、`cli/` 和 `docs/` 都从私有的 okdata 主仓库导出，npm 和 PyPI 的包也从那里发布；
生成的代码一并提交在这里，所以每个目录都能单独构建和测试。生成的文件请不要手改，其余部分欢迎提 issue 和 PR。

有问题或建议请提 issue。MIT 许可证。okdata 与上述各平台没有关联。
