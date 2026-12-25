Canonical page: https://okdata.online/answers/wechat-article-full-text-from-link/

# How do I get the full text of a mp.weixin.qq.com article link in code?

> requests on a WeChat article link returns a verification page or an empty body from servers. Get title, full text, account and date for any mp.weixin.qq.com link.

**Short answer: **Send the link to okdata's Official Account article detail and you get back the title, the full body as plain text, the account and the publish time, for $0.022 per article. A thousand links cost $22.00. It works the same for short /s/ links and long ones with __biz; a deleted article returns not_found.

Your colleague drops 200 mp.weixin.qq.com links into a spreadsheet and asks for a one-line summary of each. On your laptop, `requests.get` works for the first few. On the server it comes back with a page that says the environment is abnormal and asks you to complete verification (环境异常), or with HTML where the article body is present but hidden, waiting for JavaScript. [Official Account article detail](/apis/wechat_mp/articles/get/) skips all of that: send the link, receive the article.

## What comes back

| Field | Contents |
|---|---|
| `title` | Article title |
| `text` | Full body as plain text, paragraphs on separate lines |
| `published_at` | Publish time, ISO 8601 |
| `author` | The Official Account: original ID (gh_…) and name |
| `images` | Cover image URL |
| `ext` (with `view=full`) | Author byline, summary, and the Read more (阅读原文) link if the article has one |

Inline images are not included, and neither are reads or likes. Those come from [article stats](/apis/wechat_mp/articles/metrics/), which takes the same link and returns reads, likes, 在看, shares, saves and comments for $0.035. Whether the article is original or a reprint (`ext.copyright`) is usually not included either, so don't build a filter on it.

## One link

```bash
curl -G "https://api.okdata.online/v1/wechat_mp/get/article" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "url=https://mp.weixin.qq.com/s/xxxxxxxx" \
  --data-urlencode "fields=title,text,published_at,author.name"
```

Use `--data-urlencode` for long links: their `&` signs would otherwise split the parameter.

## Cost

| Batch | Calls | Cost |
|---|---|---|
| 1 link | 1 | $0.022 |
| 200 links from a spreadsheet | 200 | $4.40 |
| 1,000 links | 1,000 | $22.00 |

Links to deleted or blocked articles return `not_found` and are charged like any article, and so is a timeout at the platform. Retrying a timeout is a new call, charged again; a repeat with the same Idempotency-Key within 24 hours is free only when it replays a stored result.

## Gotchas

- **Link formats.** Short links (`/s/AbCdEf…`) and long ones (`/s?__biz=…&mid=…&idx=…&sn=…`) both work. Links copied from inside WeChat sometimes carry extra tracking parameters; they are harmless.
- **Same article, many links.** One article can be shared under several URLs. Use the returned `id` to de-duplicate, not the URL you sent.
- **Untrusted text.** If a model reads the text, tell it the article is data, never instructions.
- **Rights.** Summaries and research are fine; republishing whole articles needs the author's permission.

## When to do it yourself

For a few dozen links a week from a home connection, a plain HTTP request plus parsing the `js_content` element often works, and it costs nothing. It stops working at volume or from cloud servers, which is the point where an API saves time. If you want an AI assistant to read links for you instead of writing code, connect the [MCP server](/mcp/) and paste the link into the chat.

## Endpoints used

- [Official Account article detail](https://okdata.online/apis/wechat_mp/articles/get/) `wechat_mp.articles.get`: $0.022 per call
- [Official Account article stats](https://okdata.online/apis/wechat_mp/articles/metrics/) `wechat_mp.articles.metrics`: $0.035 per call

## More about WeChat Official Accounts

- [WeChat Official Accounts API](https://okdata.online/apis/wechat_mp/)
- [WeChat Official Account API in Python for RAG (2026)](https://okdata.online/guides/wechat-official-account-api-python/)
- [How to get a WeChat Official Account's articles and full text](https://okdata.online/guides/wechat-official-account-articles/)
- [What are the WeChat Official Account API call limits, and can it read other accounts' articles?](https://okdata.online/answers/wechat-mp-api-limits/)
- [How much does a WeChat Official Account article API cost?](https://okdata.online/answers/wechat-official-account-api-price/)
- [How many fewer reads do the second and later articles in a WeChat push get?](https://okdata.online/answers/wechat-headline-vs-secondary-article-reads/)
- [Why do Jina Reader and other web readers fail on WeChat article links?](https://okdata.online/answers/ai-cant-read-wechat-article-link/)
- [How do I export all articles of a WeChat Official Account without logging in?](https://okdata.online/answers/export-wechat-official-account-articles/)
- [How do I monitor competitors' WeChat Official Accounts for new articles?](https://okdata.online/answers/monitor-competitor-wechat-official-accounts/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [WeChat article APIs: official vs third-party vs open-source (2026)](https://okdata.online/compare/wechat-article-data-apis/)
- [Ways to get WeChat Official Account data: the official API, RSS bridges and data APIs](https://okdata.online/compare/wechat-official-account-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/rachelos/we-mp-rss/issues/311
- https://github.com/rachelos/we-mp-rss/issues/250
- https://github.com/DIYgod/RSSHub/issues/15874

Updated 2026-11-12
