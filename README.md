# okdata: social data API for AI agents and code

Public data from TikTok, YouTube, Instagram, X, Reddit, Amazon, RedNote (Xiaohongshu), Douyin, WeChat and more for AI
agents and code: 500+ endpoints on 69 platforms, one key, pay per call, no platform accounts or cookies.

[Website](https://okdata.online/?src=gh-okdata) · [Get a key with free trial credit](https://okdata.online/signup/?src=gh-okdata) · [Remote MCP](https://okdata.online/mcp/?src=gh-okdata) · [Prices](https://okdata.online/pricing/?src=gh-okdata)

**小红书数据接口 · 抖音数据 API · 公众号文章接口 · 快手 / B站 / 微博 / 知乎数据采集 · 社媒数据 MCP。**一个 Key 调用抖音、小红书、微信（公众号、视频号、搜一搜）、快手、B站、微博、知乎、TikTok、X、YouTube、Instagram、Reddit 的公开数据：搜内容、读评论、查博主、看热榜、拿字幕和广告。按次计费，不用订阅，不用平台账号和 Cookie。[中文文档](https://okdata.online/zh/?src=gh-okdata) · [免费注册](https://okdata.online/zh/signup/?src=gh-okdata)

[English](#english) · [中文](#中文)

<a id="english"></a>

[okdata](https://okdata.online/?src=gh-okdata) reads public data from TikTok, YouTube, Instagram, X, Reddit, Amazon, Bluesky, Telegram,
the Meta and Google ad libraries, Xiaohongshu (RedNote), Douyin, WeChat (Official Accounts, Channels and Search), Kuaishou,
Bilibili, Weibo and Zhihu: posts, accounts, comments, hot lists, transcripts, creators and ads.
500+ endpoints on 69 platforms, one key, one response shape. You pay per call or per item returned, from $0.0001,
with no subscription; the balance never expires. No platform accounts, cookies or QR logins on your side.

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
const page = await ok.douyin.videos.search({ query: '露营装备', sort: 'latest', maxPrice: '0.05' });
for (const row of page.items) console.log(row.id, row.metrics.likes, row.text.slice(0, 60));
console.log('cost: $' + page.cost);
```

Python (3.9+, sync and async):

```python
from okdata import OkData

ok = OkData()  # reads OKDATA_API_KEY
page = ok.xiaohongshu.notes.search(query="防晒霜 推荐", sort="popular", fields=["id", "title", "metrics.likes", "url"])
for note in page.items:
    print(note["metrics"]["likes"], note["title"], note["url"])
print("cost: $" + page.cost)
```

Every endpoint is a typed method named after its id (`douyin.videos.search` is `ok.douyin.videos.search`), with
its price in the doc comment. Both SDKs page within a spend limit (`ok.pages(...)`, `ok.items(...)`), send an
`Idempotency-Key` so a retry is never charged twice, and raise one error type that says whether the call was
charged and whether to retry. Details: [typescript/README.md](typescript/README.md),
[python/README.md](python/README.md).

Command line:

```bash
npx okdata find 小红书 评论                    # free, no key: which endpoint, what it costs
npx okdata show xiaohongshu.notes.comments.list
npx okdata login                              # open the printed link and approve; saves a key for this terminal
npx okdata call douyin.videos.search 'query=露营装备' 'sort=latest' --max-price 0.05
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
- **Price cap.** `X-Max-Price` (`maxPrice` in TypeScript, `max_price` in Python and MCP) refuses a call that could
  cost more, before it runs and without charge.
- **Safe retries.** Send an `Idempotency-Key`. The same key and request within 24 hours replays the stored result
  for free, so a retry after a timeout cannot bill twice. The SDKs and the command line do this for you.
- **Smaller answers.** `view=compact|standard|full` and `fields=id,text,metrics.likes` cut what comes back, which
  saves tokens when an agent reads the result.
- **Errors** carry `code`, `charged`, `retry` and `retry_after_seconds`; see [docs/errors.md](docs/errors.md).
- **Coming soon.** A few endpoints are listed before they can be called; they answer `capability_paused` and charge
  nothing. The tables below and in [docs/](docs/README.md) mark them.

## Platforms

Each platform page lists its endpoints with parameters, fields and prices; [docs/README.md](docs/README.md) has
every endpoint on one page and [docs/prices.json](docs/prices.json) every price as data.

<!-- okdata:platforms:en:start -->
| Platform | Endpoints | Price per call or item | What you get |
|---|---|---|---|
| [TikTok](docs/apis/tiktok.md) | 32 | $0.0013–$0.044 | Videos, accounts, comments and LIVE worldwide. |
| [YouTube](docs/apis/youtube.md) | 15 | $0.0013–$0.004 | Videos, comments and transcripts. |
| [Instagram](docs/apis/instagram.md) | 12 | $0.0013–$0.016 | Profiles, posts and reels, comments, hashtags and what a reel says. |
| [X (Twitter)](docs/apis/x.md) | 23 | $0.0001–$0.042 | Posts, accounts, search and trends. |
| [Reddit](docs/apis/reddit.md) | 11 | $0.002–$0.004 | Posts, comments, communities, people and what is trending. |
| [Meta Ad Library](docs/apis/meta.md) | 3 | $0.004 | Ads running on Facebook and Instagram, by keyword or advertiser. |
| [Google](docs/apis/google.md) | 15 | $0.003–$0.01 | Web search results, News, Images, Shopping and Maps places, and advertisers and their ads in the Ads Transparency Center. |
| [Telegram](docs/apis/telegram.md) | 4 | $0.0013–$0.002 | Public channels and their messages. |
| [Douyin](docs/apis/douyin.md) | 58 (1 coming soon) | $0.002–$0.058 | China’s TikTok: videos, accounts, comments, live rooms and the hot search board. |
| [Xiaohongshu (RedNote)](docs/apis/xiaohongshu.md) | 35 | $0.02–$0.084 | Lifestyle notes, creators and what people search for. |
| [WeChat Official Accounts](docs/apis/wechat_mp.md) | 14 | $0.02–$0.15 | Official Account articles and history, without a QR login. |
| [Bilibili](docs/apis/bilibili.md) | 20 | $0.002–$0.058 | Videos, comments, live rooms and the popular board. |
| [Weibo](docs/apis/weibo.md) | 18 | $0.002–$0.044 | Posts, accounts and the hot search list. |
| [Kuaishou](docs/apis/kuaishou.md) | 16 | $0.002–$0.044 | Videos, accounts, comments, live rooms and the hot list. |
| [Zhihu](docs/apis/zhihu.md) | 18 (4 coming soon) | $0.002–$0.02 | Questions and answers, articles, columns, people and the hot list. |
| [WeChat Channels](docs/apis/wechat_channels.md) | 19 (1 coming soon) | $0.015–$0.143 | Channels videos, accounts, comments, live rooms and replays, without a QR login. |
| [WeChat Search](docs/apis/wechat.md) | 5 | $0.02–$0.15 | WeChat Search across Official Account articles, Channels videos and mini programs. |
| [Facebook](docs/apis/facebook.md) | 6 (2 coming soon) | $0.004–$0.058 | Public posts by keyword, a page's posts, and the comments and replies under a post. |
| [LinkedIn](docs/apis/linkedin.md) | 8 | $0.004–$0.10 | Job postings by keyword or company, company pages and their posts, and single public posts. |
| [Threads](docs/apis/threads.md) | 8 | $0.0013–$0.004 | Top posts by keyword, single posts, an account's latest posts and the replies under a post. |
| [Pinterest](docs/apis/pinterest.md) | 3 | $0.004 | Visual ideas people save: pin search, a pin with its saves and the link it points to, and the pins on a board. |
| [Amazon](docs/apis/amazon.md) | 9 | $0.012–$0.029 | Product search, details, reviews and Best Sellers lists, in 22 Amazon stores. |
| [AliExpress](docs/apis/aliexpress.md) | 3 (1 coming soon) | $0.002 | Product search and buyer reviews, priced in US dollars. |
| [Taobao & Tmall](docs/apis/taobao.md) | 7 | $0.029–$0.086 | Product search, details with SKUs, buyer reviews and a shop's products. |
| [1688](docs/apis/alibaba_1688.md) | 14 | $0.029 | China's wholesale marketplace: offers, tiered prices, suppliers and buyer reviews. |
| [Xianyu (Goofish)](docs/apis/xianyu.md) | 2 | $0.029 | Second-hand listings: search, asking prices and sellers. |
| [JD.com](docs/apis/jd.md) | 5 | $0.043–$0.429 | Product search, details with variants, description images, prices and a shop's products. |
| [Douyin Shop](docs/apis/douyin_shop.md) | 5 | $0.052–$0.072 | Affiliate-marketplace products with commission rates, sales, reviews and shops. |
| [Toutiao](docs/apis/toutiao.md) | 6 | $0.002–$0.044 | China’s news-feed app: full article text, videos, comments and creator accounts. |
| [Xigua Video](docs/apis/xigua.md) | 6 | $0.002–$0.044 | Longer videos from China: search, video stats, comments, creators and their uploads. |
| [Baidu](docs/apis/baidu.md) | 3 | $0.002–$0.06 | Baidu’s hot search: what China is searching for right now, with heat. |
| [Bluesky](docs/apis/bluesky.md) | 5 | $0.001 | The open social network: profiles, what an account posts, the replies under a post, and account search. |
| [App Store](docs/apis/app_store.md) | 2 | $0.001 | Any iPhone, iPad or Mac app in any country's store: price, ratings, version and developer, and its latest written reviews. |
| [Twitch](docs/apis/twitch.md) | 2 | $0.004 | Live streaming: whether a streamer is live now, with viewers, stream title, game and start time, and single clips with views and a playable link. |
| [Douban Movie](docs/apis/douban.md) | 6 | $0.029 | Films and series as Chinese audiences rate them: titles, ratings, reviews, short comments and the hot lists. |
| [IMDb](docs/apis/imdb.md) | 18 (1 coming soon) | $0.015 | Film and TV titles: ratings, credits, plot, box office, awards, the Top 250 and entertainment news. |
| [Youku](docs/apis/youku.md) | 3 | $0.029 | Video search, video details and creator accounts. |
| [Lemon8](docs/apis/lemon8.md) | 5 | $0.002–$0.004 | The lifestyle app from TikTok's maker: post search, posts with views and saves, comments and hot searches. |
| [Xiaoyuzhou (小宇宙)](docs/apis/xiaoyuzhou.md) | 1 | $0.014 | China's podcast app: what is said in a free episode, transcribed with timestamps, with its title, show and length. |
| [Apple Podcasts](docs/apis/apple_podcasts.md) | 1 | $0.014 | Any show's recent episodes, by episode link: what is said, transcribed with timestamps, with its title, show and length. |
| [Pipixia (皮皮虾)](docs/apis/pipixia.md) | 4 | $0.002 | ByteDance's meme and funny-video app: post search, posts, their famous comments and the hot boards. |
| [NetEase Cloud Music](docs/apis/netease_music.md) | 1 | $0.0012 | China's music streaming app: the rising chart, with song, artists and album. |
| [iQiyi](docs/apis/iqiyi.md) | 1 | $0.003 | Chinese long-video platform: video search with heat, likes and comments. |
| [Shopee](docs/apis/shopee.md) | 6 (5 coming soon) | $0.0012–$0.027 | The leading marketplace of Southeast Asia, Taiwan and Latin America: product search and details, buyer reviews, shops and trending searches. |
| [eBay](docs/apis/ebay.md) | 4 (1 coming soon) | $0.002–$0.003 | Live listings, listing details, what items actually sold for, and sellers' listings. |
| [Trustpilot](docs/apis/trustpilot.md) | 2 | $0.003 | How customers rate a business by its website: TrustScore, star breakdown and the reviews themselves. |
| [G2](docs/apis/g2.md) | 3 | $0.003 | Business software as its users rate it: search, product profiles, ratings and reviews with pros and cons. |
| [Capterra](docs/apis/capterra.md) | 1 (1 coming soon) | $0.003 | User reviews of business software. |
| [Yelp](docs/apis/yelp.md) | 3 (1 coming soon) | $0.003 | Local businesses in the US and beyond: search by keyword and city, ratings, price level and customers' reviews. |
| [Tripadvisor](docs/apis/tripadvisor.md) | 3 | $0.003 | Hotels, restaurants and attractions worldwide: ratings, city rankings, details and travellers' reviews. |
| [Google Play](docs/apis/google_play.md) | 3 | $0.003 | Android apps in any country's store: search, app details with installs and star breakdown, and users' reviews. |
| [Similarweb](docs/apis/similarweb.md) | 3 | $0.003 | Website traffic estimates by domain: monthly visits, ranks, engagement, traffic sources, audience and similar sites. |
| [Walmart](docs/apis/walmart.md) | 3 (1 coming soon) | $0.003 | Walmart.com products: search with prices, ratings and stock, and product details. |
| [Etsy](docs/apis/etsy.md) | 4 | $0.003 | Handmade and vintage listings: search, listing details, shops and buyers' reviews of a shop. |
| [Temu](docs/apis/temu.md) | 2 | $0.003–$0.005 | Temu products: search with prices, discounts and units sold, and product details with options and specifications. |
| [GitHub](docs/apis/github.md) | 6 | $0.002–$0.004 | Public code repositories: repository details, an account's repositories, trending repositories, issues and pull requests, issue search and comments. |
| [Dailymotion](docs/apis/dailymotion.md) | 5 (1 coming soon) | $0.003 | The European video platform: video search and details, channels and their latest videos. |
| [SoundCloud](docs/apis/soundcloud.md) | 3 | $0.003 | Music and audio from independent artists: track search and details with plays, likes and reposts, and artist profiles. |
| [Spotify](docs/apis/spotify.md) | 3 | $0.003 | The world's largest music streaming service: song search, song details with total plays, and artist profiles with monthly listeners and top songs. |
| [Medium](docs/apis/medium.md) | 3 | $0.003 | The English-language blogging platform: the latest articles under a tag, of an author or of a publication. |
| [Substack](docs/apis/substack.md) | 5 (1 coming soon) | $0.003 | Paid and free newsletters: newsletter search and profiles with subscribers, their latest posts, and post details with likes, comments and restacks. |
| [Naver](docs/apis/naver.md) | 3 | $0.003–$0.042 | Korea's largest portal: blog search with full posts and the places they mention, post details and comments. |
| [Booking.com](docs/apis/booking.md) | 3 | $0.003 | Hotels and stays worldwide: search by city, property details with guest scores by category, and guests' reviews. |
| [Glassdoor](docs/apis/glassdoor.md) | 5 | $0.003 | Employers as their staff rate them: company search and profiles, employee reviews, pay by job title and open jobs. Company data only, never people. |
| [Indeed](docs/apis/indeed.md) | 3 (1 coming soon) | $0.003 | The largest job site: job search with pay, and employees' ratings of companies. Company data only, never people. |
| [Airbnb](docs/apis/airbnb.md) | 3 (1 coming soon) | $0.003 | Short-term stays worldwide: listing details with rating, capacity and amenities, and guests' reviews. No host or guest details. |
| [Product Hunt](docs/apis/producthunt.md) | 3 (2 coming soon) | $0.003–$0.006 | Where new tech products launch: the top launches of the day, week or month. |
| [Quora](docs/apis/quora.md) | 2 (2 coming soon) | $0.003 | The English-language Q&A site: question and answer search. |
| [All platforms](docs/apis/all.md) | 1 | $0.03 | Hot lists from several platforms in one call: Weibo, Zhihu, Baidu, Toutiao, Douyin, Bilibili, Xiaohongshu and Kuaishou. |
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
能查公开的内容、账号、评论、热榜、字幕、达人和广告。69 个平台、500 多个接口，一个 key，同一种返回结构。
按次或按返回条数付费，最低 $0.0001，不用订阅，余额不过期。你这边不需要平台账号、Cookie，也不用扫码。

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
page = ok.douyin.trends.list()
for row in page.items:
    print(row["rank"], row["name"], row["heat"])
print("花费: $" + page.cost)
```

```ts
import { OkData } from '@okdata/sdk';

const ok = new OkData(); // 从 OKDATA_API_KEY 读取 key
const page = await ok.weibo.trends.list({});
for (const row of page.items) console.log(row.rank, row.name, row.heat);
```

每个接口都是一个带类型的方法，名字就是接口 ID（`douyin.trends.list` 就是 `ok.douyin.trends.list`），注释里写着价格。
两个 SDK 都能在花费上限内自动翻页（`ok.pages(...)`、`ok.items(...)`），自动带 `Idempotency-Key`，重试不会重复扣费。

命令行：

```bash
npx okdata find 小红书 评论                    # 免费、不需要 key：该用哪个接口、多少钱
npx okdata login                              # 打开打印出来的链接确认，key 保存在本机
npx okdata call douyin.videos.search 'query=露营装备' 'sort=latest' --max-price 0.05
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
- **价格上限**：`X-Max-Price`（TypeScript 里是 `maxPrice`，Python 和 MCP 里是 `max_price`）：可能超价的调用直接拒绝，不扣费。
- **重试不重复扣费**：带上 `Idempotency-Key`，24 小时内同一个 key、同一个请求直接返回上次的结果，不再扣费。SDK 和命令行都会自动带。
- **省 token**：`view=compact` 去掉空字段，`fields=id,text,metrics.likes` 只要需要的字段。
- **错误**：返回 `code`、`charged`（是否扣费）、`retry`（要不要重试），见 [docs/zh/errors.md](docs/zh/errors.md)。
- **即将上线**：少数接口已经列出但暂时不能调用，调用会返回 `capability_paused`，不扣费。下表和 [docs/](docs/README.md) 里有标注。

### 平台

每个平台一页，写清各接口的参数、返回字段和价格；全部接口在 [docs/README.md](docs/README.md)，价格数据在
[docs/prices.json](docs/prices.json)。

<!-- okdata:platforms:zh:start -->
| 平台 | 接口数 | 单价 | 能查什么 |
|---|---|---|---|
| [抖音](docs/zh/apis/douyin.md) | 58 (1 个即将上线) | $0.002–$0.058 | 视频、账号、评论、直播和热搜榜。 |
| [小红书](docs/zh/apis/xiaohongshu.md) | 35 | $0.02–$0.084 | 笔记、博主和大家在搜什么。 |
| [微信公众号](docs/zh/apis/wechat_mp.md) | 14 | $0.02–$0.15 | 公众号文章和历史文章，不用扫码。 |
| [B站](docs/zh/apis/bilibili.md) | 20 | $0.002–$0.058 | 视频、评论、直播和热门榜。 |
| [微博](docs/zh/apis/weibo.md) | 18 | $0.002–$0.044 | 微博、账号和热搜。 |
| [TikTok](docs/zh/apis/tiktok.md) | 32 | $0.0013–$0.044 | 全球的视频、账号、评论和直播。 |
| [X（推特）](docs/zh/apis/x.md) | 23 | $0.0001–$0.042 | 帖子、账号、搜索和趋势。 |
| [YouTube](docs/zh/apis/youtube.md) | 15 | $0.0013–$0.004 | 视频、评论和字幕。 |
| [Meta 广告库](docs/zh/apis/meta.md) | 3 | $0.004 | Facebook 和 Instagram 上在投的广告，按关键词或广告主查。 |
| [Google](docs/zh/apis/google.md) | 15 | $0.003–$0.01 | 网页搜索结果、新闻、图片、购物和地图商户，以及广告透明中心里的广告主和广告。 |
| [Instagram](docs/zh/apis/instagram.md) | 12 | $0.0013–$0.016 | 账号、帖子和 Reels、评论、话题，以及 Reel 里说了什么。 |
| [Reddit](docs/zh/apis/reddit.md) | 11 | $0.002–$0.004 | 帖子、评论、社区、用户和正在热的内容。 |
| [快手](docs/zh/apis/kuaishou.md) | 16 | $0.002–$0.044 | 视频、账号、评论、直播和热榜。 |
| [知乎](docs/zh/apis/zhihu.md) | 18 (4 个即将上线) | $0.002–$0.02 | 问题和回答、文章、专栏、用户和热榜。 |
| [微信视频号](docs/zh/apis/wechat_channels.md) | 19 (1 个即将上线) | $0.015–$0.143 | 视频号的视频、账号、评论、直播和回放，不用扫码。 |
| [微信搜一搜](docs/zh/apis/wechat.md) | 5 | $0.02–$0.15 | 微信搜一搜：公众号文章、视频号视频和小程序。 |
| [Facebook](docs/zh/apis/facebook.md) | 6 (2 个即将上线) | $0.004–$0.058 | 按关键词搜公开帖子、主页帖子，以及帖子下的评论和回复。 |
| [LinkedIn](docs/zh/apis/linkedin.md) | 8 | $0.004–$0.10 | 按关键词或公司查招聘职位，公司主页和公司动态，以及单条公开帖子。 |
| [Threads](docs/zh/apis/threads.md) | 8 | $0.0013–$0.004 | 按关键词搜热门帖子、单条帖子、账号最新帖子和帖子下的回复。 |
| [Telegram](docs/zh/apis/telegram.md) | 4 | $0.0013–$0.002 | 公开频道和频道消息。 |
| [Pinterest](docs/zh/apis/pinterest.md) | 3 | $0.004 | 大家收藏灵感图片的平台：Pin 搜索、带收藏数和外链的 Pin 详情，以及画板里的 Pin。 |
| [亚马逊](docs/zh/apis/amazon.md) | 9 | $0.012–$0.029 | 22 个国家站点的商品搜索、详情、评论和畅销榜。 |
| [速卖通](docs/zh/apis/aliexpress.md) | 3 (1 个即将上线) | $0.002 | 商品搜索和买家评价，价格以美元计。 |
| [淘宝天猫](docs/zh/apis/taobao.md) | 7 | $0.029–$0.086 | 商品搜索、带 SKU 的详情、买家评价和店铺商品。 |
| [1688](docs/zh/apis/alibaba_1688.md) | 14 | $0.029 | 批发货源：商品、阶梯价、供应商和采购商评价。 |
| [闲鱼](docs/zh/apis/xianyu.md) | 2 | $0.029 | 二手商品：搜索、标价和卖家。 |
| [京东](docs/zh/apis/jd.md) | 5 | $0.043–$0.429 | 商品搜索、带规格的详情、详情图、查价和店铺商品。 |
| [抖音电商](docs/zh/apis/douyin_shop.md) | 5 | $0.052–$0.072 | 精选联盟商品和佣金比例、销量、评价和店铺。 |
| [今日头条](docs/zh/apis/toutiao.md) | 6 | $0.002–$0.044 | 头条文章全文、视频、评论和头条号资料。 |
| [西瓜视频](docs/zh/apis/xigua.md) | 6 | $0.002–$0.044 | 西瓜视频的搜索、视频数据、评论、创作者资料和作品列表。 |
| [百度](docs/zh/apis/baidu.md) | 3 | $0.002–$0.06 | 百度热搜：全国网民当下在搜什么，带热度。 |
| [Bluesky](docs/zh/apis/bluesky.md) | 5 | $0.001 | Bluesky 上的公开账号、发帖和帖子下的回复，也能按关键词找人。 |
| [苹果应用商店](docs/zh/apis/app_store.md) | 2 | $0.001 | 各国家/地区 App Store 里的应用：价格、评分、版本、开发者，还有用户最新写下的评论。 |
| [Twitch](docs/zh/apis/twitch.md) | 2 | $0.004 | 直播平台：主播此刻是否在直播，以及在线人数、直播标题、游戏分类和开播时间；还有单个剪辑的播放量和可播放链接。 |
| [豆瓣电影](docs/zh/apis/douban.md) | 6 | $0.029 | 中国观众怎么评价影视：条目、评分、影评、短评和近期热门。 |
| [IMDb](docs/zh/apis/imdb.md) | 18 (1 个即将上线) | $0.015 | 影视条目：评分、演职员、剧情、票房、奖项、Top 250 榜单和娱乐新闻。 |
| [优酷](docs/zh/apis/youku.md) | 3 | $0.029 | 视频搜索、视频详情和创作者账号。 |
| [Lemon8](docs/zh/apis/lemon8.md) | 5 | $0.002–$0.004 | TikTok 母公司的生活方式种草 App：帖子搜索、带浏览和收藏数的帖子、评论和热搜。 |
| [小宇宙](docs/zh/apis/xiaoyuzhou.md) | 1 | $0.014 | 国内播客 App：免费单集的完整文字稿（带时间），以及单集标题、节目名和时长。 |
| [Apple 播客](docs/zh/apis/apple_podcasts.md) | 1 | $0.014 | 按单集链接取任一节目近期单集的完整文字稿（带时间），以及单集标题、节目名和时长。 |
| [皮皮虾](docs/zh/apis/pipixia.md) | 4 | $0.002 | 字节跳动旗下的搞笑短视频社区：作品搜索、作品详情、神评论和热榜。 |
| [网易云音乐](docs/zh/apis/netease_music.md) | 1 | $0.0012 | 国内音乐平台：飙升榜，带歌名、歌手和专辑。 |
| [爱奇艺](docs/zh/apis/iqiyi.md) | 1 | $0.003 | 国内长视频平台：视频搜索，带热度、点赞和评论。 |
| [Shopee 虾皮](docs/zh/apis/shopee.md) | 6 (5 个即将上线) | $0.0012–$0.027 | 东南亚、台湾和拉美的主流电商平台：商品搜索和详情、买家评价、店铺和热门搜索。 |
| [eBay](docs/zh/apis/ebay.md) | 4 (1 个即将上线) | $0.002–$0.003 | 在售商品、商品详情、商品的真实成交价，以及卖家的在售商品。 |
| [Trustpilot](docs/zh/apis/trustpilot.md) | 2 | $0.003 | 客户如何评价一家企业（按网站域名）：TrustScore、各星级分布和评论正文。 |
| [G2](docs/zh/apis/g2.md) | 3 | $0.003 | 企业软件的用户评分：软件搜索、产品详情、评分，以及带优缺点的用户评论。 |
| [Capterra](docs/zh/apis/capterra.md) | 1 (1 个即将上线) | $0.003 | 企业软件的用户评论。 |
| [Yelp](docs/zh/apis/yelp.md) | 3 (1 个即将上线) | $0.003 | 美国等地的本地商家：按关键词和城市搜索，评分、价位和顾客评论。 |
| [Tripadvisor 猫途鹰](docs/zh/apis/tripadvisor.md) | 3 | $0.003 | 全球的酒店、餐厅和景点：评分、城市排名、详情和旅客评论。 |
| [Google Play](docs/zh/apis/google_play.md) | 3 | $0.003 | 各国家/地区 Google Play 里的安卓应用：应用搜索、带安装量和各星级分布的应用详情，以及用户评论。 |
| [Similarweb](docs/zh/apis/similarweb.md) | 3 | $0.003 | 按域名查网站流量估算：月访问量、排名、访问质量、流量来源、访客画像和相似网站。 |
| [Walmart 沃尔玛](docs/zh/apis/walmart.md) | 3 (1 个即将上线) | $0.003 | Walmart.com 商品：带价格、评分和库存的搜索，以及商品详情。 |
| [Etsy](docs/zh/apis/etsy.md) | 4 | $0.003 | 手工和复古商品：商品搜索、商品详情、店铺资料和店铺的买家评价。 |
| [Temu](docs/zh/apis/temu.md) | 2 | $0.003–$0.005 | Temu 商品：带价格、折扣和销量的搜索，以及带款式和规格参数的商品详情。 |
| [GitHub](docs/zh/apis/github.md) | 6 | $0.002–$0.004 | 公开代码仓库：仓库详情、账号的仓库、热门仓库、Issue 和 Pull Request、Issue 搜索和评论。 |
| [Dailymotion](docs/zh/apis/dailymotion.md) | 5 (1 个即将上线) | $0.003 | 欧洲视频平台：视频搜索和详情、频道资料及其最新视频。 |
| [SoundCloud](docs/zh/apis/soundcloud.md) | 3 | $0.003 | 独立音乐人的音乐和音频平台：音轨搜索和详情（含播放、点赞、转发），以及创作者资料。 |
| [Spotify](docs/zh/apis/spotify.md) | 3 | $0.003 | 全球最大的音乐流媒体平台：歌曲搜索、带总播放量的歌曲详情，以及带月听众和热门歌曲的歌手资料。 |
| [Medium](docs/zh/apis/medium.md) | 3 | $0.003 | 英文博客写作平台：某个标签、某位作者或某个专栏下的最新文章。 |
| [Substack](docs/zh/apis/substack.md) | 5 (1 个即将上线) | $0.003 | 付费和免费通讯（newsletter）平台：通讯搜索和资料（含订阅人数）、最新文章，以及带点赞、评论和转发的文章详情。 |
| [Naver](docs/zh/apis/naver.md) | 3 | $0.003–$0.042 | 韩国最大的门户网站：博客搜索（含全文和文中提到的店铺地点）、文章详情和评论。 |
| [Booking.com 缤客](docs/zh/apis/booking.md) | 3 | $0.003 | 全球酒店和住宿：按城市搜索、带各分项住客评分的住宿详情，以及住客点评。 |
| [Glassdoor](docs/zh/apis/glassdoor.md) | 5 | $0.003 | 员工眼中的雇主：企业搜索和资料、员工评价、各职位薪资汇总和在招职位。只有企业数据，不含个人信息。 |
| [Indeed](docs/zh/apis/indeed.md) | 3 (1 个即将上线) | $0.003 | 全球最大的招聘网站：带薪资的职位搜索，以及员工对企业的评分。只有企业数据，不含个人信息。 |
| [Airbnb 爱彼迎](docs/zh/apis/airbnb.md) | 3 (1 个即将上线) | $0.003 | 全球短租住宿：带评分、可住人数和设施的房源详情，以及房客评价。不含房东和房客个人信息。 |
| [Product Hunt](docs/zh/apis/producthunt.md) | 3 (2 个即将上线) | $0.003–$0.006 | 科技新品的发布平台：当日、本周或本月的热门新品榜。 |
| [Quora](docs/zh/apis/quora.md) | 2 (2 个即将上线) | $0.003 | 英文问答社区：问题和回答搜索。 |
| [全网](docs/zh/apis/all.md) | 1 | $0.03 | 一次拿到多个平台的热榜：微博、知乎、百度、头条、抖音、B站、小红书、快手。 |
<!-- okdata:platforms:zh:end -->

`typescript/`、`python/`、`cli/` 和 `docs/` 都从私有的 okdata 主仓库导出，npm 和 PyPI 的包也从那里发布；
生成的代码一并提交在这里，所以每个目录都能单独构建和测试。生成的文件请不要手改，其余部分欢迎提 issue 和 PR。

有问题或建议请提 issue。MIT 许可证。okdata 与上述各平台没有关联。
