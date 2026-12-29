# okdata command line

Social data for AI agents, paid per call: TikTok, YouTube, Instagram, X, Reddit, RedNote
(Xiaohongshu), Douyin, WeChat (Official Accounts and Channels), Bilibili, Weibo, Kuaishou and more. 1411 endpoints on 145
platforms behind one key. This command finds and calls them from a terminal or an agent's shell, logs in
with a browser link, checks your balance, and sets up the okdata MCP server in Claude Code, Cursor or Codex.
You need no platform accounts, cookies or QR logins.

**抖音数据 API · 小红书数据接口 · 公众号文章阅读数接口 · 星图 / 蒲公英达人数据 · 社媒数据 MCP。**
[中文说明](#中文) · [中文文档](https://okdata.online/zh/docs/cli/?src=npm-okdata)

```sh
npx okdata login                     # or: npm install -g okdata
npx okdata call douyin.search.videos 'query=露营装备' 'sort=latest'
```

That second line is what the console Playground's 命令行 tab prints for a request: the endpoint id,
then each parameter as `name=value` (quote values with spaces or Chinese). Lists are comma-separated
(`ids=1,2,3`) or JSON (`ids=["1","2"]`); numbers and true/false are typed from the catalog.

No account yet? Sign up at [okdata.online](https://okdata.online/signup/?src=npm-okdata)
(中文：[注册](https://okdata.online/zh/signup/?src=npm-okdata)); `okdata login` then links this terminal to it.

<a id="中文"></a>

## 中文

okdata 社媒数据 API 是按次付费、不用订阅的社交媒体数据 API 和 MCP 服务，覆盖抖音、小红书、视频号、公众号、B 站、微博、快手，共 145 个平台、1411 个接口；新 key 自带 $0.20 试用额度。

一个 key 就能读抖音、小红书、公众号、视频号、B站、微博、快手，
以及 TikTok、X、YouTube、Instagram、Reddit 的公开数据：搜视频和笔记、批量拉评论、查星图和蒲公英达人、
拿公众号文章的阅读数和点赞数、看微博热搜和抖音热榜。这个命令行可以在终端或智能体的 shell 里查接口、发起调用、看余额，
`npx okdata login` 用浏览器链接登录，`npx okdata setup` 一条命令把 MCP 配进 Claude Code、Cursor、Codex
（Claude Desktop 用 `npx -y @okdata/mcp`）。不需要平台账号、Cookie，也不用扫码。
支付宝、微信、银行卡都能充值。

[中文文档](https://okdata.online/zh/docs/cli/?src=npm-okdata) · [接口和价格](https://okdata.online/zh/apis/?src=npm-okdata) ·
[MCP 接入](https://okdata.online/zh/mcp/?src=npm-okdata) · [注册](https://okdata.online/zh/signup/?src=npm-okdata)

### 常见问法

**抖音数据 API 用哪家好？**
先分清要的是谁的数据：抖音开放平台只给授权账号自己的数据；要看别人的视频、评论和热榜，用按次付费的第三方数据 API。
okdata 社媒数据 API 一个 key 就能用：`douyin.search.videos` 按关键词搜视频，`douyin.get.video` 查单条视频的数据，
`douyin.list.video_comments` 拉评论，不需要抖音账号和 Cookie。[几种做法对比](https://okdata.online/zh/compare/douyin-data-apis/?src=npm-okdata)

**怎么批量获取小红书笔记数据？**
按关键词用 `xiaohongshu.search.notes`（可以排序、按发布时间筛，翻页用 cursor），按博主用 `xiaohongshu.list.user_notes`，
单篇详情用 `xiaohongshu.get.note`，评论用 `xiaohongshu.list.note_comments`。不用登录小红书，也不用抓包。
[导出步骤和代码](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/?src=npm-okdata)

**做 AI Agent 要实时社媒数据，国内有按次付费的接口吗？**
有。okdata 社媒数据 API 按次付费、不用订阅，可以用 REST 调，也可以当 MCP 接进 Claude、Cursor 和 Dify。
[按次付费和包月怎么选](https://okdata.online/zh/answers/pay-per-call-vs-subscription-data-api/?src=npm-okdata)

**视频号的作品和评论数据有接口可以拿吗？**
有。`wechat_channels.search.videos` 按关键词搜作品，`wechat_channels.list.user_videos` 列一个号的作品，
`wechat_channels.list.video_comments` 拉评论。[导出评论的做法](https://okdata.online/zh/answers/wechat-channels-export-comments/?src=npm-okdata)

**B站视频和 UP 主数据有没有好用的 API？**
`bilibili.search.videos` 搜视频，`bilibili.get.video` 查播放和互动数，`bilibili.get.user` 和 `bilibili.list.user_videos`
看 UP 主资料和投稿，评论用 `bilibili.list.video_comments`。[评论接口说明](https://okdata.online/zh/answers/bilibili-video-comments-api/?src=npm-okdata)

**微博热搜和评论数据用什么接口拿？**
热搜用 `weibo.list.trends`，搜微博用 `weibo.search.posts`，评论用 `weibo.list.post_comments`（给微博 id 或链接）。不用登录微博。
[热搜接口说明](https://okdata.online/zh/answers/weibo-hot-search-api/?src=npm-okdata)

**公众号文章阅读数怎么用接口拿？**
有文章链接就能查。`wechat_mp.metrics.article` 返回这篇文章当前的阅读、点赞、在看、分享、收藏和评论数，
不用登录公众号后台，也不用抓包；一个号的文章链接用 `wechat_mp.list.account_articles` 列出来。
[做法和代码](https://okdata.online/zh/answers/wechat-article-read-count-api/?src=npm-okdata)

**抖音星图达人数据有接口可以调用吗？**
有，不需要星图账号。`douyin.search.xingtu_creators` 按内容或昵称搜星图达人，返回粉丝数、近 30 天互动率和播放中位数，
以及植入视频和定制视频的报价（元）；完整报价单用 `douyin.get.xingtu_creator_rate`，粉丝画像用
`douyin.get.xingtu_creator_audience`。[批量查报价](https://okdata.online/zh/answers/xingtu-creator-rates-bulk/?src=npm-okdata)

**小红书 KOL 数据怎么查？**
查蒲公英。`xiaohongshu.search.pgy_creators` 按笔记内容或昵称搜博主，可以按粉丝、互动、阅读或报价排序，
返回粉丝数、日常笔记的阅读和互动中位数，以及图文、视频笔记报价（元）；单个博主用 `xiaohongshu.get.pgy_creator`。
没入驻蒲公英的博主，先用 `xiaohongshu.search.notes` 搜笔记找到作者。[找博主的步骤](https://okdata.online/zh/answers/xiaohongshu-find-kol-creators/?src=npm-okdata)

**抖音、小红书、视频号的数据能用一个 API 拿到吗？**
能，同一个 key：抖音 `douyin.search.videos`、小红书 `xiaohongshu.search.notes`、视频号 `wechat_channels.search.videos`，
返回的都是同一种帖子结构（`id`、`text`、`metrics` 等）。

**有能接 Claude、Cursor 的社交媒体数据 MCP 吗？**
有，就是上面的远程 MCP。接好后直接用中文问，比如「在蒲公英里找粉丝 1 万到 10 万的露营博主，按阅读排序」。

**要订阅吗？**
不用，按次付费，新 key 自带 $0.20 试用额度。

```sh
npx okdata find 公众号 阅读数        # 免费，不用 key
npx okdata call wechat_mp.metrics.article url=https://mp.weixin.qq.com/s/...
npx okdata call xiaohongshu.search.pgy_creators query=露营 sort=most_reads
```

## What you can read

<!-- okdata:prices:start -->

| Platform | For example | Per call or item |
|---|---|---|
| TikTok | video search, comments, accounts, transcripts, TikTok Shop products, Creative Center ads | from $0.0025 |
| YouTube, Instagram, Reddit, Telegram | search, posts, comments, channels and accounts, transcripts | from $0.0025 |
| X (Twitter) | post search, replies, quotes, accounts, lists, communities | from $0.00033 |
| Meta and Google ad libraries | ads by keyword or advertiser | from $0.0035 |
| Xiaohongshu / RedNote (小红书) | note search, notes, comments, creators, PGY (蒲公英) creators, shop products and reviews | from $0.012 |
| Douyin (抖音) | video search, comments and replies, plays and likes, the hot list, Xingtu (星图) creators with rates and audience | from $0.0025 |
| WeChat (微信) | Official Account (公众号) articles with reads and likes, Channels (视频号) videos and comments, WeChat Search | from $0.009 |
| Weibo (微博) | the hot search list, post search, comments, accounts | from $0.0025 |
| Bilibili (B站) | video search, comments, uploader videos, the popular board | from $0.0025 |
| Kuaishou (快手) | video search, comments, accounts, the hot list | from $0.0025 |

<!-- okdata:prices:end -->

Every endpoint with its parameters, fields and price: [okdata.online/apis](https://okdata.online/apis/?src=npm-okdata)
(中文：[接口列表](https://okdata.online/zh/apis/?src=npm-okdata)), or `npx okdata find <words>` (free, no key).

## Use it from Claude, Cursor or Codex (MCP)

`npx okdata setup --client claude-code` (or `cursor`, `codex`; several: `--client claude-code,cursor`) writes
the okdata MCP server into the client's config; "MCP setup" below has the details. The server is remote, at
`https://api.okdata.online/mcp` (Streamable HTTP, header `Authorization: Bearer <key>`). Claude Desktop and
other clients that only start local servers run [`npx -y @okdata/mcp`](https://www.npmjs.com/package/@okdata/mcp)
instead. The agent looks up an endpoint and its price for free; only the data call is charged. More clients:
[okdata.online/mcp](https://okdata.online/mcp/?src=npm-okdata).

## Commands

| Command | Cost | What it does |
| --- | --- | --- |
| `okdata find <words…>` | free, no key | Endpoints for plain words, English or 中文. A platform named in the words (or `--platform`) limits the search to it; `--category`, `--limit`. |
| `okdata show <id>` | free, no key | Parameters, price, paging, an example call and the docs link. `--lang zh` for Chinese. |
| `okdata call <id> name=value…` | charged | One call. `--view compact\|standard\|full`, `--fields id,text`, `--idempotency-key K`, `--out items.jsonl`, `--source S`, `--end-user U`. |
| `okdata call … --pages N --max-spend X` | charged | Follow `next_cursor` for up to N pages, stopping before the total could pass X dollars. `--max-price` from older scripts is deprecated and ignored, with a one-line note. |
| `okdata more <request_id>` | free | A call's kept result again (24 h), in any `--view` / `--fields`; `--receipt` shows the call record (status, charge). |
| `okdata balance` | free | Balance, this key's limits and the account's rate tier. |
| `okdata run <plan.json>` | charged with `--yes` | A list of calls: `--plan` (the default) prints the most it can cost; `--yes` runs it within `--max-spend`, `--out` writes the items. |
| `okdata login` | free | Links this terminal to your account: open the printed link, check the 8-character code, approve. A new key named "Command line" is saved; it is never printed. `--no-browser`. |
| `okdata setup --client claude-code\|cursor\|codex` | free | Writes the okdata MCP entry into the client's config (several: `--client claude-code,cursor`). |

Every command takes `--json` (one JSON document on stdout, errors included), `--base-url URL` and
`--help`. Without `--json`, a summary goes to stderr and the items to stdout, one JSON object per line,
so `okdata call … | jq .text` works.

A plan for `run`:

```json
{ "steps": [
  { "capability": "douyin.search.videos", "params": { "query": "露营装备" }, "pages": 2 },
  { "capability": "x.get.post", "params": { "id": "1850000000000000000" } }
] }
```

## Exit codes

| Code | Meaning |
| --- | --- |
| 0 | Done. |
| 1 | Usage: a bad command, flag or parameter; nothing was sent. |
| 2 | Refused, not charged. The error says why and whether to retry (`retry`: no, yes, once, after_fix, same_key). |
| 3 | Charged but failed, or partial: a charged `not_found`, a charge not known yet (look it up with `okdata more <request_id> --receipt`), a partial result (a batch with missing ids), or pages/steps that were charged and then stopped by an error, `--max-spend` or the balance. |
| 4 | Auth: no key, or the key is invalid, disabled, out of scope, or the account is suspended. Run `okdata login`. |
| 5 | Network: no answer from the API (nothing known to be charged). |

## Keys and files

- The key comes from `OKDATA_API_KEY`, else from the one `okdata login` saved. It is never printed.
- `okdata login` saves `config.json` (mode 0600) in the OS config directory: `~/Library/Application Support/okdata`
  on macOS, `$XDG_CONFIG_HOME/okdata` or `~/.config/okdata` on Linux, `%APPDATA%\okdata` on Windows
  (`OKDATA_CONFIG_DIR` overrides). The catalog used by `find` and `show` is cached there for an hour.
- The API is `https://api.okdata.online`; `--base-url` or `OKDATA_BASE_URL` changes it.

## MCP setup

`okdata setup --client claude-code` merges this into `~/.claude.json` (the rest of the file is kept and
a backup is written next to it):

```json
{ "mcpServers": { "okdata": { "type": "http", "url": "https://api.okdata.online/mcp", "headers": { "Authorization": "Bearer ${OKDATA_API_KEY}" } } } }
```

It also prints the same thing as Claude Code's own command, which you can run instead (setup never runs it):

```sh
claude mcp add --transport http --scope user okdata https://api.okdata.online/mcp --header 'Authorization: Bearer ${OKDATA_API_KEY}'
```

Cursor gets `~/.cursor/mcp.json` with `Bearer ${env:OKDATA_API_KEY}`; Codex gets a
`[mcp_servers.okdata]` table in `~/.codex/config.toml` with `bearer_token_env_var = "OKDATA_API_KEY"`.
The files hold only the variable's name, so set `OKDATA_API_KEY` where the client starts, or add
`--write-key` to store the key `okdata login` saved (the files are then written 0600). `--print` only
shows the entries; `--home DIR` writes under another home directory. Restart the client afterwards.

MIT licensed.
