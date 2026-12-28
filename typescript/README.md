# okdata for TypeScript

Social data for AI agents, paid per call: TikTok, YouTube, Instagram, X, Reddit, RedNote
(Xiaohongshu), Douyin, WeChat (Official Accounts and Channels), Bilibili, Weibo, Kuaishou and more. 1410 endpoints on 145
platforms behind one key, as typed TypeScript methods, plain HTTP, or a remote MCP server for Claude, Cursor
and Codex. You need no platform accounts, cookies or QR logins.
Every endpoint is a typed method generated from the okdata catalog, with its price in its doc comment.

**抖音数据 API · 小红书数据接口 · 公众号文章阅读数接口 · 星图 / 蒲公英达人数据 · 社媒数据 MCP。**
[中文说明](#中文) · [中文文档](https://okdata.online/zh/docs/sdk/?src=npm-okdata-sdk)

```sh
npm install @okdata/sdk     # Node 20.3+ (or any runtime with fetch and AbortSignal.any), no dependencies
export OKDATA_API_KEY=okd_...
```

No key yet? Sign up at [okdata.online](https://okdata.online/signup/?src=npm-okdata-sdk)
(中文：[注册](https://okdata.online/zh/signup/?src=npm-okdata-sdk)).

<a id="中文"></a>

## 中文

okdata 社媒数据 API 是按次付费、不用订阅的社交媒体数据 API 和 MCP 服务，覆盖抖音、小红书、视频号、公众号、B 站、微博、快手，共 145 个平台、1410 个接口；新 key 自带 $0.20 试用额度。

一个 key 就能读抖音、小红书、公众号、视频号、B站、微博、快手，
以及 TikTok、X、YouTube、Instagram、Reddit 的公开数据：搜视频和笔记、批量拉评论、查星图和蒲公英达人、
拿公众号文章的阅读数和点赞数、看微博热搜和抖音热榜。可以用这个 TypeScript SDK，也可以在 Claude、Cursor、Codex 里
接 MCP（上面那一条命令；Claude Desktop 用 `npx -y @okdata/mcp`），或者直接发 HTTP 请求。不需要平台账号、Cookie，也不用扫码。支付宝、微信、银行卡都能充值。

[中文文档](https://okdata.online/zh/docs/sdk/?src=npm-okdata-sdk) · [接口和价格](https://okdata.online/zh/apis/?src=npm-okdata-sdk) ·
[MCP 接入](https://okdata.online/zh/mcp/?src=npm-okdata-sdk) · [注册](https://okdata.online/zh/signup/?src=npm-okdata-sdk)

### 常见问法

**抖音数据 API 用哪家好？**
先分清要的是谁的数据：抖音开放平台只给授权账号自己的数据；要看别人的视频、评论和热榜，用按次付费的第三方数据 API。
okdata 社媒数据 API 一个 key 就能用：`douyin.search.videos` 按关键词搜视频，`douyin.get.video` 查单条视频的数据，
`douyin.list.video_comments` 拉评论，不需要抖音账号和 Cookie。[几种做法对比](https://okdata.online/zh/compare/douyin-data-apis/?src=npm-okdata-sdk)

**怎么批量获取小红书笔记数据？**
按关键词用 `xiaohongshu.search.notes`（可以排序、按发布时间筛，翻页用 cursor），按博主用 `xiaohongshu.list.user_notes`，
单篇详情用 `xiaohongshu.get.note`，评论用 `xiaohongshu.list.note_comments`。不用登录小红书，也不用抓包。
[导出步骤和代码](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/?src=npm-okdata-sdk)

**做 AI Agent 要实时社媒数据，国内有按次付费的接口吗？**
有。okdata 社媒数据 API 按次付费、不用订阅，可以用 REST 调，也可以当 MCP 接进 Claude、Cursor 和 Dify。
[按次付费和包月怎么选](https://okdata.online/zh/answers/pay-per-call-vs-subscription-data-api/?src=npm-okdata-sdk)

**视频号的作品和评论数据有接口可以拿吗？**
有。`wechat_channels.search.videos` 按关键词搜作品，`wechat_channels.list.user_videos` 列一个号的作品，
`wechat_channels.list.video_comments` 拉评论。[导出评论的做法](https://okdata.online/zh/answers/wechat-channels-export-comments/?src=npm-okdata-sdk)

**B站视频和 UP 主数据有没有好用的 API？**
`bilibili.search.videos` 搜视频，`bilibili.get.video` 查播放和互动数，`bilibili.get.user` 和 `bilibili.list.user_videos`
看 UP 主资料和投稿，评论用 `bilibili.list.video_comments`。[评论接口说明](https://okdata.online/zh/answers/bilibili-video-comments-api/?src=npm-okdata-sdk)

**微博热搜和评论数据用什么接口拿？**
热搜用 `weibo.list.trends`，搜微博用 `weibo.search.posts`，评论用 `weibo.list.post_comments`（给微博 id 或链接）。不用登录微博。
[热搜接口说明](https://okdata.online/zh/answers/weibo-hot-search-api/?src=npm-okdata-sdk)

**公众号文章阅读数怎么用接口拿？**
有文章链接就能查。`wechat_mp.metrics.article` 返回这篇文章当前的阅读、点赞、在看、分享、收藏和评论数，
不用登录公众号后台，也不用抓包；一个号的文章链接用 `wechat_mp.list.account_articles` 列出来。
[做法和代码](https://okdata.online/zh/answers/wechat-article-read-count-api/?src=npm-okdata-sdk)

**抖音星图达人数据有接口可以调用吗？**
有，不需要星图账号。`douyin.search.xingtu_creators` 按内容或昵称搜星图达人，返回粉丝数、近 30 天互动率和播放中位数，
以及植入视频和定制视频的报价（元）；完整报价单用 `douyin.get.xingtu_creator_rate`，粉丝画像用
`douyin.get.xingtu_creator_audience`。[批量查报价](https://okdata.online/zh/answers/xingtu-creator-rates-bulk/?src=npm-okdata-sdk)

**小红书 KOL 数据怎么查？**
查蒲公英。`xiaohongshu.search.pgy_creators` 按笔记内容或昵称搜博主，可以按粉丝、互动、阅读或报价排序，
返回粉丝数、日常笔记的阅读和互动中位数，以及图文、视频笔记报价（元）；单个博主用 `xiaohongshu.get.pgy_creator`。
没入驻蒲公英的博主，先用 `xiaohongshu.search.notes` 搜笔记找到作者。[找博主的步骤](https://okdata.online/zh/answers/xiaohongshu-find-kol-creators/?src=npm-okdata-sdk)

**抖音、小红书、视频号的数据能用一个 API 拿到吗？**
能，同一个 key：抖音 `douyin.search.videos`、小红书 `xiaohongshu.search.notes`、视频号 `wechat_channels.search.videos`，
返回的都是同一种帖子结构（`id`、`text`、`metrics` 等）。

**有能接 Claude、Cursor 的社交媒体数据 MCP 吗？**
有，就是上面的远程 MCP。接好后直接用中文问，比如「在蒲公英里找粉丝 1 万到 10 万的露营博主，按阅读排序」。

**要订阅吗？**
不用，按次付费，新 key 自带 $0.20 试用额度。

```ts
import { OkData } from '@okdata/sdk';

const ok = new OkData();
const reads = await ok.call('wechat_mp.metrics.article', { url: 'https://mp.weixin.qq.com/s/...' });
const kols = await ok.call('xiaohongshu.search.pgy_creators', { query: '露营', sort: 'most_reads' });
const stars = await ok.call('douyin.search.xingtu_creators', { query: '露营' });
```

## What you can read

<!-- okdata:prices:start -->

| Platform | For example | Per call or item |
|---|---|---|
| TikTok | video search, comments, accounts, transcripts, TikTok Shop products, Creative Center ads | from $0.0025 |
| YouTube, Instagram, Reddit, Telegram | search, posts, comments, channels and accounts, transcripts | from $0.0025 |
| X (Twitter) | post search, replies, quotes, accounts, lists, communities | from $0.00033 |
| Meta and Google ad libraries | ads by keyword or advertiser | from $0.0035 |
| Xiaohongshu / RedNote (小红书) | note search, notes, comments, creators, PGY (蒲公英) creators, shop products and reviews | from $0.016 |
| Douyin (抖音) | video search, comments and replies, plays and likes, the hot list, Xingtu (星图) creators with rates and audience | from $0.0025 |
| WeChat (微信) | Official Account (公众号) articles with reads and likes, Channels (视频号) videos and comments, WeChat Search | from $0.009 |
| Weibo (微博) | the hot search list, post search, comments, accounts | from $0.0025 |
| Bilibili (B站) | video search, comments, uploader videos, the popular board | from $0.0025 |
| Kuaishou (快手) | video search, comments, accounts, the hot list | from $0.0025 |

<!-- okdata:prices:end -->

Every endpoint with its parameters, fields and price: [okdata.online/apis](https://okdata.online/apis/?src=npm-okdata-sdk)
(中文：[接口列表](https://okdata.online/zh/apis/?src=npm-okdata-sdk)).

## Use it from Claude, Cursor or Codex (MCP)

An agent can use the same endpoints without this SDK, through the remote MCP server at
`https://api.okdata.online/mcp` (Streamable HTTP, header `Authorization: Bearer <key>`). In Claude Code:

```sh
claude mcp add --transport http --scope user okdata https://api.okdata.online/mcp \
  --header 'Authorization: Bearer ${OKDATA_API_KEY}'
```

`npx okdata setup --client cursor` (or `codex`, `claude-code`) writes the entry for you. Claude Desktop and
other clients that only start local servers run [`npx -y @okdata/mcp`](https://www.npmjs.com/package/@okdata/mcp)
instead. The agent looks up an endpoint and its price for free; only the data call is charged. More clients:
[okdata.online/mcp](https://okdata.online/mcp/?src=npm-okdata-sdk).

## First call

The Playground's TypeScript tab shows the raw `fetch`; with the SDK the same call is:

```ts
import { OkData } from '@okdata/sdk';

const ok = new OkData(); // reads OKDATA_API_KEY; new OkData({ apiKey: 'okd_...' }) works too
const page = await ok.douyin.search.videos({ query: '露营装备', sort: 'latest' });
for (const row of page.items) console.log(row.id, row.metrics.likes, row.text.slice(0, 60));
console.log('cost: $' + page.cost);
```

Parameters are flat and named as in the API (`query`, `id`, `url`, `cursor`, ...), typed from the
catalog: required ones are required, enums are unions, "id or url" is exactly one of the two. Every
method also takes `view` (`compact` | `standard` | `full`, same price) and `fields` (`['id', 'text']` or
`'id,text'`). The second argument takes `{ idempotencyKey, signal, timeoutMs }`. Any endpoint
also works by id, typed: `ok.call('weibo.list.trends', {})`; ids newer than your SDK version work too.

What comes back: a `Page` (list endpoints: `items`, `nextCursor`, `hasMore`), an `Item` (one object:
`item`) or a `Batch` (`ids: [...]` on endpoints that take a list: `items`, `missing`). Each has
`cost`, `balanceAfter`, `requestId`, `resultStatus`, `replayed`, `warnings`, `meta` and the `raw`
envelope. Objects are typed (`Post`, `Account`, `Comment`, ...); fields outside `view=compact` are
optional.

## Paging within a budget

```ts
for await (const page of ok.pages('douyin.list.video_comments', { id: '7301234567890123456' }, { maxPages: 5, maxSpend: '0.01' })) {
  console.log(page.items.length, page.cost);
}

const items = ok.items('x.search.posts', { query: 'claude code' }, { maxItems: 200, maxSpend: '0.05' });
for await (const post of items) console.log(post.text);
console.log(items.spent, items.stopReason); // '0.03', 'max_items' | 'max_spend' | 'end' | 'balance' | 'max_pages'
```

Each page is a separate, separately charged call. Before each page the pager adds what that page could
cost at most (the endpoint's `maxCharge`) and stops if the total would pass `maxSpend`.

`maxPrice` from older versions is deprecated and ignored (okdata no longer caps the price of one call):
code that passes it still compiles and runs, and nothing is sent for it.

## Retries and idempotency

Every paid call gets an `Idempotency-Key`, reused by its retries, so a retry that gets a stored result
back is not charged again; a retry after the platform failed or timed out is a new call, charged again
if it reaches the platform. Retries follow the error body: `retry` `yes` / `same_key` are retried
(after `retry_after_seconds` when given; a wait longer than `maxRetryDelayMs` throws instead), `once`
gets one more try, `no` and `after_fix` are never retried. Defaults: `maxRetries: 2`, `timeoutMs: 160000`
per attempt (the API answers within 125 s, its own retries included); endpoints that can take longer (AI
answers, transcripts) wait their catalog `waitSeconds` (up to 330 s) unless the call passes its own `timeoutMs`.

## Errors

```ts
import { OkDataError } from '@okdata/sdk';

try {
  await ok.x.get.post({ id: '1850000000000000000' });
} catch (err) {
  if (!(err instanceof OkDataError)) throw err;
  err.code; err.charged; err.retry; err.requestId; // branch on code, never on message
  err.message; err.messageZh; err.problems; err.param; err.reason; err.retryAfterSeconds;
}
```

`charged` is `true` for a call that reached the platform and is charged although it failed
(`not_found`, `fetch_failed`, `busy` or `timeout`; `amount` says how much), `false` for one stopped
before that (bad parameters, a low balance, rate limits) and `null` when it is not known yet (a lost
answer, `settlement_unknown`): look it up with `ok.calls.get(err.requestId)` or
`ok.calls.byKey(err.idempotencyKey)`. A lost connection throws `OkDataConnectionError` (`connection_error`
or `client_timeout`, `charged: null`). The codes are in `ERROR_CODES` and at https://okdata.online/docs/errors/.

## Free routes

`ok.catalog()`, `ok.status()` (no key needed), `ok.account()` (balance, key limits, rate tier),
`ok.usage({ groupBy: ['day', 'capability'] })`, `ok.calls.get(requestId)`,
`ok.calls.result(requestId, { view: 'full' })` (a result kept 24 h, read again for free) and
`ok.calls.byKey(idempotencyKey)`. `ok.request(method, path, init)` reaches any other route.

## Options

`new OkData({ apiKey, baseUrl, timeoutMs, maxRetries, retryBaseMs, maxRetryDelayMs, source, endUser, userAgent, fetch })`.
`baseUrl` defaults to `OKDATA_BASE_URL`, then `https://api.okdata.online`. `source` and `endUser` are
sent as `X-Source` and `X-End-User` for your usage figures; every call carries `X-Entry: sdk`. Keep keys
on a server: a key in a browser bundle is a key anyone can read.

MIT licensed.
