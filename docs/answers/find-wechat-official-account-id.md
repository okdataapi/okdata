Canonical page: https://okdata.online/answers/find-wechat-official-account-id/

# How do I find a WeChat Official Account's biz or original ID (gh_)?

> Look up a WeChat Official Account's original ID (gh_…), WeChat ID and __biz from its name, by API or by hand, and which ID each tool expects.

**Short answer: **Search the account name with okdata's Official Account search: each result carries the original ID (gh_…), the WeChat ID, and with view=full the __biz value. It is charged per account returned, $0.064 each and never more than $0.64 a call. For one or two accounts you can also read both IDs from an article page's source for free.

You have a list of 60 Official Account names from a media plan and every tool you want to feed them into asks for an ID instead. [Official Account search](/apis/wechat_mp/accounts/search/) turns a name into the IDs: send the name, get back matching accounts, each with its original ID (gh_…), its WeChat ID when it has one, its display name, avatar and a profile link that contains the `__biz` value.

## Which ID is which

| ID | Looks like | Where it shows up | Who asks for it |
|---|---|---|---|
| Original ID | `gh_363b924965e9` | `id` in search results | [Article history](/apis/wechat_mp/accounts/articles/list/) on okdata, many monitoring tools |
| WeChat ID | a short handle, e.g. `brand_news` | `username` | Article history also accepts it; people share it |
| biz | `MzA5NTI3MjIwMA==` | in the profile `url`, and `ext.biz` with `view=full` | Profile links, older scrapers, some data exports |

The original ID never changes for an account. The display name can change, and two accounts can look alike, so store the gh_ ID, not the name.

## Look up a batch

```bash
curl -G "https://api.okdata.online/v1/wechat_mp/search/accounts" \
  -H "Authorization: Bearer $OKDATA_API_KEY" \
  --data-urlencode "query=36氪" \
  --data-urlencode "view=full" \
  --data-urlencode "fields=id,name,username,url,ext.biz,ext.last_published_at"
```

Check the `name` of each match before you keep its ID. A search for a common word returns several accounts, and the right one is not always first; `ext.last_published_at` helps you skip abandoned lookalikes.

## Cost

Search is the one WeChat endpoint priced per result: $0.064 for each account returned, at most $0.64 per call. The full name of an account usually returns one or a few matches, so it costs little; a vague keyword can return a full page of 10.

| Batch | Searches | Cost, worst case |
|---|---|---|
| 1 account | 1 | $0.64 |
| 60 accounts from a media plan | 60 | $38.40 |

The worst case assumes every search fills a page. Exact names land well below it.

## Doing it by hand

For one account, open any of its articles in a desktop browser, view the page source and search for `__biz` and `gh_`. Both IDs are in there. The account's profile page in WeChat also shows its WeChat ID. That is free and fine for a handful of accounts; it gets tedious past ten.

## Good to know

- Search finds accounts, not articles. To go from an ID to its articles, use [article history](/apis/wechat_mp/accounts/articles/list/), which takes the gh_ ID or WeChat ID (not the biz).
- An account that went through WeChat's account migration has a new original ID; search again.
- While a search runs, its maximum cost ($0.64) is held from your balance and the unused part is released right after. On a smaller balance, the first page is cut to as many accounts as the balance covers instead of failing; later pages (with a `cursor`) need the full amount.
- The follower number in results is an estimate from a third-party database, labelled as such in `ext.followers_note`. More on that in the [competitor monitoring](/solutions/competitor-monitoring/) guide.

## Endpoints used

- [Official Account search](https://okdata.online/apis/wechat_mp/accounts/search/) `wechat_mp.accounts.search`: $0.064 per account · at most $0.64 per call
- [Official Account article history](https://okdata.online/apis/wechat_mp/accounts/articles/list/) `wechat_mp.accounts.articles.list`: $0.028 per call · about 10 articles per page

## More about WeChat Official Accounts

- [WeChat Official Accounts API](https://okdata.online/apis/wechat_mp/)
- [WeChat Official Account API in Python for RAG (2026)](https://okdata.online/guides/wechat-official-account-api-python/)
- [How to get a WeChat Official Account's articles and full text](https://okdata.online/guides/wechat-official-account-articles/)
- [Is there an API for WeChat article read counts and likes?](https://okdata.online/answers/wechat-article-read-count-api/)
- [How much does a WeChat Official Account article API cost?](https://okdata.online/answers/wechat-official-account-api-price/)
- [Why can't ChatGPT or Claude read a WeChat article link, and how do I fix it?](https://okdata.online/answers/ai-read-wechat-article-link/)
- [How do I subscribe to a WeChat Official Account via RSS?](https://okdata.online/answers/wechat-official-account-rss-feed/)
- [How do I export all articles of a WeChat Official Account without logging in?](https://okdata.online/answers/export-wechat-official-account-articles/)
- [Chinese social media data APIs: how to choose the best one (2026)](https://okdata.online/compare/chinese-social-media-data-apis/)
- [Official platform APIs vs third-party data APIs (2026)](https://okdata.online/compare/official-apis-vs-data-apis/)
- [MCP servers for social media data: self-hosted vs hosted](https://okdata.online/compare/social-media-data-mcp-servers/)
- [Xiaohongshu, Douyin and WeChat MCP servers: self-hosted vs hosted](https://okdata.online/compare/xiaohongshu-douyin-wechat-mcp-servers/)
- [WeChat article APIs: official vs third-party vs open-source (2026)](https://okdata.online/compare/wechat-article-data-apis/)
- [Ways to get WeChat Official Account data: the official API, RSS bridges and data APIs](https://okdata.online/compare/wechat-official-account-data-apis/)

## Sources

Where people asked this (read 2026-11-12): 

- https://github.com/wnma3mz/wechat_articles_spider/issues/5

Updated 2026-11-12
