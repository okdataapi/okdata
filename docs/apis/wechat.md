# WeChat Search API

> WeChat Search across Official Account articles, Channels videos and mini programs.

Canonical page: https://okdata.online/apis/wechat/

5 endpoints, $0.022 to $0.19 per call. Region: Mainland China. No WeChat Search login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [WeChat Search articles and videos](https://okdata.online/apis/wechat/posts/search/) | `wechat.search.posts` | Post[] | $0.022 per call · about 20 posts per page |
| [WeChat Official Account live search](https://okdata.online/apis/wechat/accounts/search/) | `wechat.search.accounts` | Account[] | $0.022 per call · about 12 accounts per page |
| [WeChat Index](https://okdata.online/apis/wechat/index/keywords/history/) | `wechat.history.index_keyword` | KeywordHistory[] | $0.19 per call · about 1 results per page |
| [WeChat Search suggestions](https://okdata.online/apis/wechat/keywords/related/) | `wechat.related.keywords` | KeywordRelated[] | $0.19 per call · about 9 results per page |
| [WeChat mini program search](https://okdata.online/apis/wechat/miniprograms/search/) | `wechat.search.miniprograms` | Miniprogram[] | $0.19 per call · about 25 results per page |

## Good for

- Content research: `wechat.search.posts`, `wechat.related.keywords`
- Trend research: `wechat.search.posts`, `wechat.history.index_keyword`, `wechat.related.keywords`
- Word of mouth: `wechat.search.posts`
- Competitor monitoring: `wechat.search.accounts`, `wechat.search.miniprograms`
- Creator discovery: `wechat.search.accounts`
- Product research: `wechat.search.miniprograms`
