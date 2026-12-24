# WeChat Official Accounts API

> Official Account articles and history, without a QR login.

Canonical page: https://okdata.online/apis/wechat_mp/

19 endpoints, $0.009 to $0.38 per call. Region: Mainland China. No WeChat Official Accounts login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Official Account search](https://okdata.online/apis/wechat_mp/accounts/search/) | `wechat_mp.search.accounts` | Account[] | $0.064 per account · at most $0.64 per call |
| [Official Account article history](https://okdata.online/apis/wechat_mp/accounts/articles/list/) | `wechat_mp.list.account_articles` | Post[] | $0.022 per call · about 10 articles per page |
| [Official Account article detail](https://okdata.online/apis/wechat_mp/articles/get/) | `wechat_mp.get.article` | Post | $0.022 per call |
| [Official Account profile](https://okdata.online/apis/wechat_mp/accounts/get/) | `wechat_mp.get.account` | Account | $0.022 per call |
| [Official Account article comments](https://okdata.online/apis/wechat_mp/articles/comments/list/) | `wechat_mp.list.article_comments` | Comment[] | $0.035 per call · about 20 comments per page |
| [Official Account article stats](https://okdata.online/apis/wechat_mp/articles/metrics/) | `wechat_mp.metrics.article` | Post | $0.035 per call |
| [Official Account comment replies](https://okdata.online/apis/wechat_mp/comments/replies/list/) | `wechat_mp.list.comment_replies` | Comment[] | $0.035 per call · about 3 comments per page |
| [Official Account owner](https://okdata.online/apis/wechat_mp/accounts/owner/get/) | `wechat_mp.get.account_owner` | AccountOwner | $0.19 per call |
| [Huxuan Official Account search](https://okdata.online/apis/wechat_mp/huxuan/creators/search/) | `wechat_mp.huxuan.creators.search` | Creator[] | $0.19 per call · about 30 creators per page |
| [Huxuan Official Account profile](https://okdata.online/apis/wechat_mp/huxuan/creators/get/) | `wechat_mp.huxuan.creators.get` | Creator | $0.095 per call |
| [Huxuan Official Account articles](https://okdata.online/apis/wechat_mp/huxuan/creators/articles/list/) | `wechat_mp.huxuan.creators.articles.list` | Post[] | $0.19 per call · about 20 articles per page |
| [Huxuan Official Account article](https://okdata.online/apis/wechat_mp/huxuan/articles/get/) | `wechat_mp.huxuan.articles.get` | Post | $0.095 per call |
| [Official Account article with stats](https://okdata.online/apis/wechat_mp/articles/full/get/) | `wechat_mp.get.article_full` | Post | $0.075 per call |
| [WeChat popular articles](https://okdata.online/apis/wechat_mp/articles/trending/) | `wechat_mp.trending.articles` | Post[] | $0.075 per call · about 50 articles per page |
| [WeChat Official Account: its Channels account](https://okdata.online/apis/wechat_mp/accounts/channel/get/) | `wechat_mp.get.account_channel` | Account | $0.38 per call |
| [WeChat breakout articles from small accounts](https://okdata.online/apis/wechat_mp/articles/breakouts/list/) | `wechat_mp.list.breakout_articles` | Post[] | $0.075 per call · about 50 posts per page |
| [WeChat 100k+ and original hit articles](https://okdata.online/apis/wechat_mp/articles/top/list/) | `wechat_mp.list.top_articles` | Post[] | $0.012 per call · about 50 posts per page |
| [WeChat accounts by headline read growth](https://okdata.online/apis/wechat_mp/accounts/trending/) | `wechat_mp.trending.accounts` | Account[] | $0.012 per call · about 20 accounts per page |
| [Official Account article archive search](https://okdata.online/apis/wechat_mp/articles/search/) | `wechat_mp.search.articles` | Post[] | $0.009 per call · about 20 articles per page |

## Good for

- Competitor monitoring: `wechat_mp.search.accounts`, `wechat_mp.list.account_articles`, `wechat_mp.get.account`, `wechat_mp.metrics.article`, `wechat_mp.get.account_owner`, `wechat_mp.get.article_full`, `wechat_mp.get.account_channel`
- Content research: `wechat_mp.list.account_articles`, `wechat_mp.get.article`, `wechat_mp.metrics.article`, `wechat_mp.huxuan.creators.articles.list`, `wechat_mp.huxuan.articles.get`, `wechat_mp.get.article_full`, `wechat_mp.trending.articles`, `wechat_mp.list.breakout_articles`, `wechat_mp.list.top_articles`, `wechat_mp.search.articles`
- Word of mouth: `wechat_mp.list.article_comments`, `wechat_mp.list.comment_replies`
- Creator discovery: `wechat_mp.huxuan.creators.search`, `wechat_mp.huxuan.creators.get`, `wechat_mp.huxuan.creators.articles.list`, `wechat_mp.get.account_channel`, `wechat_mp.trending.accounts`
- Trend research: `wechat_mp.trending.articles`, `wechat_mp.list.breakout_articles`, `wechat_mp.list.top_articles`, `wechat_mp.trending.accounts`, `wechat_mp.search.articles`
