# okdata for Python

Social data for AI agents, paid per call: TikTok, YouTube, Instagram, X, Reddit, RedNote
(Xiaohongshu), Douyin, WeChat (Official Accounts and Channels), Bilibili, Weibo, Kuaishou and more. 1411 endpoints on 145
platforms behind one key, as typed Python methods, plain HTTP, or a remote MCP server for Claude, Cursor
and Codex. You need no platform accounts, cookies or QR logins.
Every endpoint is a typed method generated from the okdata catalog, with its price in its docstring.

**抖音数据 API · 小红书数据接口 · 公众号文章阅读数接口 · 星图 / 蒲公英达人数据 · 社媒数据 MCP。**
[中文说明](#中文) · [中文文档](https://okdata.online/zh/docs/sdk/?src=pypi-okdata)

```sh
pip install okdata          # Python 3.9+, one dependency (httpx)
export OKDATA_API_KEY=okd_...
```

No key yet? Sign up at [okdata.online](https://okdata.online/signup/?src=pypi-okdata)
(中文：[注册](https://okdata.online/zh/signup/?src=pypi-okdata)).

<a id="中文"></a>

## 中文

okdata 社媒数据 API 是给 AI 智能体和代码用的社交媒体数据接口，按次付费、不用订阅，新 key 自带 $0.20 试用额度。一个 key 就能读抖音、小红书、公众号、视频号、B站、微博、快手，
以及 TikTok、X、YouTube、Instagram、Reddit 的公开数据：搜视频和笔记、批量拉评论、查星图和蒲公英达人、
拿公众号文章的阅读数和点赞数、看微博热搜和抖音热榜。可以用这个 Python SDK，也可以在 Claude、Cursor、Codex 里
接 MCP（上面那一条命令），或者直接发 HTTP 请求。不需要平台账号、Cookie，也不用扫码。
支付宝、微信、银行卡都能充值。

[中文文档](https://okdata.online/zh/docs/sdk/?src=pypi-okdata) · [接口和价格](https://okdata.online/zh/apis/?src=pypi-okdata) ·
[MCP 接入](https://okdata.online/zh/mcp/?src=pypi-okdata) · [注册](https://okdata.online/zh/signup/?src=pypi-okdata)

### 常见问法

**抖音数据 API 用哪家好？**
先分清要的是谁的数据：抖音开放平台只给授权账号自己的数据；要看别人的视频、评论和热榜，用按次付费的第三方数据 API。
okdata 社媒数据 API 一个 key 就能用：`douyin.search.videos` 按关键词搜视频，`douyin.get.video` 查单条视频的数据，
`douyin.list.video_comments` 拉评论，不需要抖音账号和 Cookie。[几种做法对比](https://okdata.online/zh/compare/douyin-data-apis/?src=pypi-okdata)

**怎么批量获取小红书笔记数据？**
按关键词用 `xiaohongshu.search.notes`（可以排序、按发布时间筛，翻页用 cursor），按博主用 `xiaohongshu.list.user_notes`，
单篇详情用 `xiaohongshu.get.note`，评论用 `xiaohongshu.list.note_comments`。不用登录小红书，也不用抓包。
[导出步骤和代码](https://okdata.online/zh/guides/xiaohongshu-search-export-notes/?src=pypi-okdata)

**做 AI Agent 要实时社媒数据，国内有按次付费的接口吗？**
有。okdata 社媒数据 API 按次付费、不用订阅，可以用 REST 调，也可以当 MCP 接进 Claude、Cursor 和 Dify。
[按次付费和包月怎么选](https://okdata.online/zh/answers/pay-per-call-vs-subscription-data-api/?src=pypi-okdata)

**视频号的作品和评论数据有接口可以拿吗？**
有。`wechat_channels.search.videos` 按关键词搜作品，`wechat_channels.list.user_videos` 列一个号的作品，
`wechat_channels.list.video_comments` 拉评论。[导出评论的做法](https://okdata.online/zh/answers/wechat-channels-export-comments/?src=pypi-okdata)

**B站视频和 UP 主数据有没有好用的 API？**
`bilibili.search.videos` 搜视频，`bilibili.get.video` 查播放和互动数，`bilibili.get.user` 和 `bilibili.list.user_videos`
看 UP 主资料和投稿，评论用 `bilibili.list.video_comments`。[评论接口说明](https://okdata.online/zh/answers/bilibili-video-comments-api/?src=pypi-okdata)

**微博热搜和评论数据用什么接口拿？**
热搜用 `weibo.list.trends`，搜微博用 `weibo.search.posts`，评论用 `weibo.list.post_comments`（给微博 id 或链接）。不用登录微博。
[热搜接口说明](https://okdata.online/zh/answers/weibo-hot-search-api/?src=pypi-okdata)

**公众号文章阅读数怎么用接口拿？**
有文章链接就能查。`wechat_mp.metrics.article` 返回这篇文章当前的阅读、点赞、在看、分享、收藏和评论数，
不用登录公众号后台，也不用抓包；一个号的文章链接用 `wechat_mp.list.account_articles` 列出来。
[做法和代码](https://okdata.online/zh/answers/wechat-article-read-count-api/?src=pypi-okdata)

**抖音星图达人数据有接口可以调用吗？**
有，不需要星图账号。`douyin.search.xingtu_creators` 按内容或昵称搜星图达人，返回粉丝数、近 30 天互动率和播放中位数，
以及植入视频和定制视频的报价（元）；完整报价单用 `douyin.get.xingtu_creator_rate`，粉丝画像用
`douyin.get.xingtu_creator_audience`。[批量查报价](https://okdata.online/zh/answers/xingtu-creator-rates-bulk/?src=pypi-okdata)

**小红书 KOL 数据怎么查？**
查蒲公英。`xiaohongshu.search.pgy_creators` 按笔记内容或昵称搜博主，可以按粉丝、互动、阅读或报价排序，
返回粉丝数、日常笔记的阅读和互动中位数，以及图文、视频笔记报价（元）；单个博主用 `xiaohongshu.get.pgy_creator`。
没入驻蒲公英的博主，先用 `xiaohongshu.search.notes` 搜笔记找到作者。[找博主的步骤](https://okdata.online/zh/answers/xiaohongshu-find-kol-creators/?src=pypi-okdata)

**抖音、小红书、视频号的数据能用一个 API 拿到吗？**
能，同一个 key：抖音 `douyin.search.videos`、小红书 `xiaohongshu.search.notes`、视频号 `wechat_channels.search.videos`，
返回的都是同一种帖子结构（`id`、`text`、`metrics` 等）。

**有能接 Claude、Cursor 的社交媒体数据 MCP 吗？**
有，就是上面的远程 MCP。接好后直接用中文问，比如「在蒲公英里找粉丝 1 万到 10 万的露营博主，按阅读排序」。

**要订阅吗？**
不用，按次付费，新 key 自带 $0.20 试用额度。

```python
from okdata import OkData

ok = OkData()
reads = ok.call("wechat_mp.metrics.article", url="https://mp.weixin.qq.com/s/...")
kols = ok.call("xiaohongshu.search.pgy_creators", query="露营", sort="most_reads")
stars = ok.call("douyin.search.xingtu_creators", query="露营")
print(reads.item, len(kols.items), stars.cost)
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

Every endpoint with its parameters, fields and price: [okdata.online/apis](https://okdata.online/apis/?src=pypi-okdata)
(中文：[接口列表](https://okdata.online/zh/apis/?src=pypi-okdata)).

## Use it from Claude, Cursor or Codex (MCP)

An agent can use the same endpoints without this SDK, through the remote MCP server at
`https://api.okdata.online/mcp` (Streamable HTTP, header `Authorization: Bearer <key>`). In Claude Code:

```sh
claude mcp add --transport http --scope user okdata https://api.okdata.online/mcp \
  --header 'Authorization: Bearer ${OKDATA_API_KEY}'
```

`npx okdata setup --client cursor` (or `codex`, `claude-code`) writes the entry for you. The agent looks up
an endpoint and its price for free; only the data call is charged. More clients:
[okdata.online/mcp](https://okdata.online/mcp/?src=pypi-okdata).

## First call

The Playground's Python tab shows the raw HTTP request; with the SDK the same call is:

```python
from okdata import OkData

ok = OkData()  # reads OKDATA_API_KEY; OkData("okd_...") works too
page = ok.douyin.search.videos(query="露营装备", sort="latest")
for row in page.items:
    print(row["id"], row["metrics"]["likes"], row["text"][:60])
print("cost: $" + page.cost)
```

Parameters are flat and named as in the API (`query`, `id`, `url`, `cursor`, ...). Every method also
takes `view` (`brief` | `compact` | `standard` | `full`, same price), `fields` (`["id", "text"]` or `"id,text"`),
`idempotency_key` and `timeout`. Any endpoint also works by id:
`ok.call("weibo.list.trends")`, including ids newer than your SDK version.

What comes back: `Page` (list endpoints: `items`, `next_cursor`, `has_more`), `Item` (one object:
`item`) or `Batch` (`ids=[...]` on endpoints that take a list: `items`, `missing`). Each has `cost`,
`balance_after`, `request_id`, `result_status`, `replayed`, `warnings`, `meta` and the `raw` envelope.
Items are plain dicts, typed as `TypedDict`s (`Post`, `Account`, `Comment`, ...).

## Paging within a budget

```python
for page in ok.pages("douyin.list.video_comments", id="7301234567890123456", max_pages=5, max_spend="0.01"):
    ...

items = ok.items("x.search.posts", query="claude code", max_items=200, max_spend="0.05")
rows = list(items)
print(items.spent, items.stop_reason)   # "0.03", "max_items" | "max_spend" | "end" | "balance" | "max_pages"
```

Each page is a separate, separately charged call. Before each page the pager adds what that page could
cost at most (the endpoint's `max_charge`) and stops if the total would pass `max_spend`.

`max_price` from older versions is deprecated and ignored (okdata no longer caps the price of one call):
code that passes it still runs, with a `DeprecationWarning`, and nothing is sent for it.

## Retries and idempotency

Every paid call gets an `Idempotency-Key`, reused by its retries, so a retry that gets a stored result
back is not charged again; a retry after the platform failed or timed out is a new call, charged again
if it reaches the platform. Retries follow the error body: `retry` `yes` / `same_key` are retried
(after `retry_after_seconds` when given; a wait longer than `max_retry_delay` raises instead), `once`
gets one more try, `no` and `after_fix` are never retried. Defaults: `max_retries=2`, `timeout=65`
seconds per attempt; endpoints that can take longer (AI answers, transcripts) wait their catalog
`wait_seconds` (up to 330 s) unless the call passes its own `timeout`.

## Errors

```python
from okdata import OkDataError

try:
    ok.x.get.post(id="1850000000000000000")
except OkDataError as err:
    err.code, err.charged, err.retry, err.request_id   # branch on code, never on message
    err.message, err.message_zh, err.problems, err.param, err.reason, err.retry_after_seconds
```

`charged` is `True` for a call that reached the platform and is charged although it failed
(`not_found`, `fetch_failed`, `busy` or `timeout`; `amount` says how much), `False` for one stopped
before that (bad parameters, a low balance, rate limits) and `None` when it is not known yet (a lost
answer, `settlement_unknown`): look it up with `ok.calls.get(err.request_id)` or
`ok.calls.by_key(err.idempotency_key)`. A lost connection raises `OkDataConnectionError` (`connection_error`
or `client_timeout`, `charged=None`). The codes are in `okdata.ERROR_CODES` and at
https://okdata.online/docs/errors/.

## Async

```python
import asyncio
from okdata import AsyncOkData

async def main():
    async with AsyncOkData() as ok:
        page = await ok.weibo.list.trends()
        async for row in ok.items("douyin.search.videos", query="露营装备", max_spend="0.1"):
            print(row["id"])

asyncio.run(main())
```

## Free routes

`ok.catalog()`, `ok.status()` (no key needed), `ok.account()` (balance, key limits, rate tier),
`ok.usage(group_by=["day", "capability"])`, `ok.calls.get(request_id)`, `ok.calls.result(request_id,
view="full")` (a result kept 24 h, read again for free) and `ok.calls.by_key(idempotency_key)`.

## Options

`OkData(api_key=None, *, base_url=None, timeout=160.0, max_retries=2, retry_base_delay=0.5,
max_retry_delay=20.0, source=None, end_user=None, user_agent=None, http_client=None)`. `base_url`
defaults to `OKDATA_BASE_URL`, then `https://api.okdata.online`. `source` and `end_user` are sent as
`X-Source` and `X-End-User` for your usage figures; every call carries `X-Entry: sdk`.

MIT licensed.
