Canonical page: https://okdata.online/answers/coze-dify-douyin-xiaohongshu-data/

# How do I get Douyin and Xiaohongshu data into a Coze or Dify workflow without cookies?

> Coze and Dify templates often scrape Douyin and Xiaohongshu with a pasted cookie that expires. Use a custom tool with one API key instead: endpoints, costs, a test call.

**Short answer: **In Dify, install the okdata plugin from the Marketplace and paste your key to get ready-made RedNote and Douyin search tools, or import its OpenAPI schema as a custom tool; Coze can create a plugin from the same HTTP endpoints with the key in a header, and both can add the MCP server directly so the tools sync themselves. No cookie is involved; a Douyin account's latest videos cost $0.0025 a page and a Xiaohongshu account's notes $0.035 a page.

The popular Coze workflow goes like this: paste the links of ten benchmark accounts (对标账号), collect their latest Douyin videos and Xiaohongshu notes into a Feishu table, then let the model rewrite the best ones. Step one of most tutorials says "copy your cookie from the browser and paste it here". It works for a few days. Then the cookie expires, the collection node returns nothing, and the workflow keeps "succeeding" with an empty table. Swapping that one node for an API call with a key fixes it for good.

## The endpoints the workflow needs

- [Douyin account profile](/apis/douyin/users/get/): takes a profile URL or a `v.douyin.com` share link and returns the account, including its sec_uid (starts with `MS4wLjABAAAA`). The list endpoint needs this ID, not the 抖音号 shown in the app.
- [Douyin account videos](/apis/douyin/users/videos/list/): newest videos with likes, comments and shares, about 20 a page.
- [Xiaohongshu account notes](/apis/xiaohongshu/users/notes/list/): newest notes, about 20 a page, by the ID in the profile URL.

Look up each Douyin sec_uid once and store it in the table; after that the daily run only calls the list endpoints.

## Registering the tool

- **Dify:** the quickest way is the [okdata plugin](https://marketplace.dify.ai/plugin/okdata/okdata) in the Marketplace: install it, authorize it with your key, and drop tools such as RedNote Note Search, Douyin Video Search or Douyin Hot Search into a workflow. To hand-pick endpoints instead: Tools → Custom → Create, import the schema from `https://okdata.online/openapi.json`, and set auth to API Key, header `Authorization`, type Bearer. Keep only the three or four operations you use, so the model does not pick the wrong one.
- **Coze:** create a plugin based on an existing service, base URL `https://api.okdata.online`, auth type Service with location Header, name `Authorization`, value `Bearer okd_...`. Add one tool per endpoint with `id`, `fields` and `cursor` as inputs, and test-run it before you publish. In China, Coze (扣子, coze.cn) moved to lite.trae.cn on December 11 under the name TRAE 轻量版; the plugin screens are where they were.
- **MCP, in either one:** add the server `https://api.okdata.online/mcp` and the tools sync on their own. In Coze, pick MCP as the plugin type, with the same auth as above. In Dify, add it on the MCP tab under Tools (HTTP transport only) and put `Authorization: Bearer` plus your key in the custom headers under advanced options. Do not change the server identifier in Dify later: apps find their tools by it, so the tools stop working in apps that used the old one.

Screen-by-screen steps for both are on the [integrations page](/integrations/).

## Cost of the benchmark-account workflow

| Run | Calls | Cost |
|---|---|---|
| One-time sec_uid lookup, 10 Douyin accounts | 10 | $0.025 |
| Daily: 10 Douyin + 10 Xiaohongshu accounts, first page | 20 | $0.375 |
| 30 days | 600 | $11.25 |

## Test the call first

```bash
curl -G "https://api.okdata.online/v1/douyin/list/user_videos" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  -d id=MS4wLjABAAAA... \
  -d fields=id,url,text,published_at,metrics.likes,metrics.comments
```

When this returns videos, the plugin or custom tool will too.

## Gotchas

- Errors come back as JSON with `code` and `message`; one that reached the platform, such as `not_found`, is charged like any call. Add a branch for anything other than `ok`, so an empty table never looks like a quiet day.
- Douyin can pin older videos to the top of a profile; sort by `published_at` in a code node.
- Xiaohongshu hides view counts, so `metrics.views` is null.
- When an MCP server's tool list is updated, an app that uses a tool that was removed or changed breaks, as the Dify docs warn. Run the tools a workflow needs once before it goes live.
- The data is public posts only. Rewriting other people's content for your account is your call; copying it word for word is not a good one.

## Other ways

The Coze plugin store has Douyin and Xiaohongshu plugins; some are free and some ask for your cookie, which brings back the original problem. Feishu's own automation can pull from an HTTP endpoint too. For ten accounts checked once a week, a person with a spreadsheet is still a fine answer. All workflow tools are covered under [integrations](/integrations/).

## Endpoints used

- [Douyin account profile](https://okdata.online/apis/douyin/users/get/) `douyin.users.get`: $0.0025 per call
- [Douyin account videos](https://okdata.online/apis/douyin/users/videos/list/) `douyin.users.videos.list`: $0.0025 per call · about 20 videos per page
- [Xiaohongshu account notes](https://okdata.online/apis/xiaohongshu/users/notes/list/) `xiaohongshu.users.notes.list`: $0.035 per call · about 20 notes per page

## More about Douyin

- [Douyin API](https://okdata.online/apis/douyin/)
- [Douyin API in Python: videos, profiles and comments (2026)](https://okdata.online/guides/douyin-api-python/)
- [How to export Douyin video comments in bulk](https://okdata.online/guides/douyin-video-comments/)
- [How to find Douyin Xingtu creators and get their rate cards](https://okdata.online/guides/douyin-xingtu-creator-rates/)
- [Xiaohongshu API in Python: notes, profiles and comments (2026)](https://okdata.online/guides/xiaohongshu-api-python/)
- [How do I get an AI daily report of what competitors posted on Xiaohongshu and Douyin?](https://okdata.online/answers/ai-competitor-daily-report/)
- [How much does it cost to track 50 competitor accounts every day?](https://okdata.online/answers/competitor-accounts-tracking-cost/)
- [Is there one API to monitor competitors on Douyin, RedNote and Bilibili?](https://okdata.online/answers/competitor-monitoring-douyin-xiaohongshu-bilibili/)
- [Can Douyin's official open platform API get other people's videos and comments?](https://okdata.online/answers/douyin-open-platform-api/)
- [How do you get Douyin Open Platform API access, what are the quotas, and is it free?](https://okdata.online/answers/douyin-open-platform-api-access/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [Scraping it yourself vs a per-call data API: cost, upkeep and risk](https://okdata.online/compare/scraping-vs-data-api/)
- [How to choose a social media data API (2026)](https://okdata.online/compare/social-media-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://juejin.cn/post/7511893796084498459
- https://github.com/xpzouying/xiaohongshu-mcp/issues/315

Updated 2026-12-22
