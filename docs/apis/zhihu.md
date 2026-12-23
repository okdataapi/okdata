# Zhihu API

> Questions and answers, articles, columns, people and the hot list.

Canonical page: https://okdata.online/apis/zhihu/

36 endpoints, $0.0025 to $0.06 per call. Region: Mainland China. No Zhihu login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Zhihu search](https://okdata.online/apis/zhihu/posts/search/) | `zhihu.search.posts` | Post[] | $0.0025 per call · about 20 posts per page |
| [Zhihu question answers](https://okdata.online/apis/zhihu/questions/answers/list/) | `zhihu.list.question_answers` | Post[] | $0.0025 per call · about 20 posts per page |
| [Zhihu question detail](https://okdata.online/apis/zhihu/questions/get/) | `zhihu.get.question` | Post | $0.0025 per call |
| [Zhihu related questions](https://okdata.online/apis/zhihu/questions/related/list/) | `zhihu.questions.related.list` | Post[] | $0.0025 per call · about 5 posts per page |
| [Zhihu answer detail](https://okdata.online/apis/zhihu/answers/get/) | `zhihu.get.answer` | Post | $0.0025 per call |
| [Zhihu answer comments](https://okdata.online/apis/zhihu/answers/comments/list/) | `zhihu.list.answer_comments` | Comment[] | $0.0025 per call · about 10 comments per page |
| [Zhihu comment replies](https://okdata.online/apis/zhihu/comments/replies/list/) | `zhihu.list.comment_replies` | Comment[] | $0.0025 per call · about 20 comments per page |
| [Zhihu article detail](https://okdata.online/apis/zhihu/articles/get/) | `zhihu.get.article` | Post | $0.0025 per call |
| [Zhihu column articles](https://okdata.online/apis/zhihu/columns/articles/list/) | `zhihu.list.column_articles` | Post[] | $0.0025 per call · about 20 articles per page |
| [Zhihu pin detail](https://okdata.online/apis/zhihu/pins/get/) | `zhihu.get.pin` | Post | $0.0025 per call |
| [Zhihu hot list](https://okdata.online/apis/zhihu/trends/list/) | `zhihu.list.trends` | Trend[] | $0.0025 per call · about 30 board entries per page |
| [Zhihu user profile](https://okdata.online/apis/zhihu/users/get/) | `zhihu.get.user` | Account | $0.0025 per call |
| [Zhihu user search](https://okdata.online/apis/zhihu/users/search/) | `zhihu.search.users` | Account[] | $0.0025 per call · about 20 accounts per page |
| [Zhihu user answers](https://okdata.online/apis/zhihu/users/answers/list/) | `zhihu.list.user_answers` | Post[] | $0.0025 per call · about 20 posts per page |
| [Zhihu user articles](https://okdata.online/apis/zhihu/users/articles/list/) | `zhihu.list.user_articles` | Post[] | $0.0025 per call · about 20 articles per page |
| [Zhihu user pins](https://okdata.online/apis/zhihu/users/pins/list/) | `zhihu.list.user_pins` | Post[] | $0.0025 per call · about 20 posts per page |
| [Zhihu topic search](https://okdata.online/apis/zhihu/topics/search/) | `zhihu.search.topics` | Topic[] | $0.0025 per call · about 20 results per page |
| [Zhihu search suggestions](https://okdata.online/apis/zhihu/keywords/related/) | `zhihu.related.keywords` | KeywordRelated[] | $0.022 per call · about 10 results per page |
| [Zhihu user questions](https://okdata.online/apis/zhihu/users/questions/list/) | `zhihu.list.user_questions` | Post[] | $0.06 per call · about 20 posts per page |
| [Zhihu user columns](https://okdata.online/apis/zhihu/users/columns/list/) | `zhihu.list.user_columns` | ChannelsCollection[] | $0.06 per call · about 20 results per page |
| [Zhihu user collections](https://okdata.online/apis/zhihu/users/collections/list/) | `zhihu.list.user_collections` | ChannelsCollection[] | $0.06 per call · about 20 results per page |
| [Zhihu collection items](https://okdata.online/apis/zhihu/collections/items/list/) | `zhihu.list.collection_items` | Post[] | $0.06 per call · about 20 posts per page |
| [Zhihu column search](https://okdata.online/apis/zhihu/columns/search/) | `zhihu.search.columns` | ChannelsCollection[] | $0.0025 per call · about 20 results per page |
| [Zhihu pin comments](https://okdata.online/apis/zhihu/pins/comments/list/) | `zhihu.list.pin_comments` | Comment[] | $0.0025 per call · about 20 comments per page |
| [Zhihu question comments](https://okdata.online/apis/zhihu/questions/comments/list/) | `zhihu.list.question_comments` | Comment[] | $0.0025 per call · about 10 comments per page |
| [Zhihu article comments](https://okdata.online/apis/zhihu/articles/comments/list/) | `zhihu.list.article_comments` | Comment[] | $0.0025 per call · about 20 comments per page |
| [Zhihu AI answer](https://okdata.online/apis/zhihu/ai_answers/get/) | `zhihu.get.ai_answer` | Serp | $0.012 per call |
| [Zhihu video search](https://okdata.online/apis/zhihu/videos/search/) | `zhihu.search.videos` | Post[] | $0.0025 per call · about 20 videos per page |
| [Zhihu paper search](https://okdata.online/apis/zhihu/papers/search/) | `zhihu.search.papers` | Post[] | $0.0025 per call · about 20 posts per page |
| [Zhihu e-book search](https://okdata.online/apis/zhihu/ebooks/search/) | `zhihu.search.ebooks` | Post[] | $0.0025 per call · about 20 posts per page |
| [Zhihu paid story search (盐选)](https://okdata.online/apis/zhihu/paid_stories/search/) | `zhihu.search.paid_stories` | Post[] | $0.0025 per call · about 20 posts per page |
| [Articles Zhihu recommends next to an article](https://okdata.online/apis/zhihu/articles/related/) | `zhihu.related.articles` | Post[] | $0.0025 per call · about 12 articles per page |
| [Zhihu search discoveries](https://okdata.online/apis/zhihu/search_discoveries/list/) | `zhihu.list.search_discoveries` | Trend[] | $0.0025 per call · about 12 board entries per page |
| [A Zhihu account's included articles](https://okdata.online/apis/zhihu/users/included_articles/list/) | `zhihu.list.user_included_articles` | Post[] | $0.0025 per call · about 20 posts per page |
| [Zhihu home feed](https://okdata.online/apis/zhihu/home/posts/list/) | `zhihu.list.home_posts` | Post[] | $0.0025 per call · about 6 posts per page |
| [Zhihu hot searches with heat](https://okdata.online/apis/zhihu/hot_searches/list/) | `zhihu.list.hot_searches` | Trend[] | $0.022 per call · about 30 board entries per page |

## Good for

- Word of mouth: `zhihu.search.posts`, `zhihu.list.question_answers`, `zhihu.get.question`, `zhihu.questions.related.list`, `zhihu.get.answer`, `zhihu.list.answer_comments`, `zhihu.list.comment_replies`, `zhihu.list.pin_comments`, `zhihu.list.question_comments`, `zhihu.list.article_comments`
- Content research: `zhihu.search.posts`, `zhihu.list.question_answers`, `zhihu.get.question`, `zhihu.questions.related.list`, `zhihu.get.answer`, `zhihu.get.article`, `zhihu.list.column_articles`, `zhihu.get.pin`, `zhihu.list.user_answers`, `zhihu.list.user_articles`, `zhihu.list.user_pins`, `zhihu.search.topics`, `zhihu.related.keywords`, `zhihu.list.user_questions`, `zhihu.list.user_columns`, `zhihu.list.user_collections`, `zhihu.list.collection_items`, `zhihu.search.columns`, `zhihu.list.question_comments`, `zhihu.list.article_comments`, `zhihu.get.ai_answer`, `zhihu.search.videos`, `zhihu.search.papers`, `zhihu.search.ebooks`, `zhihu.search.paid_stories`, `zhihu.related.articles`, `zhihu.list.user_included_articles`, `zhihu.list.home_posts`
- Competitor monitoring: `zhihu.get.article`, `zhihu.list.column_articles`, `zhihu.get.pin`, `zhihu.get.user`, `zhihu.search.users`, `zhihu.list.user_answers`, `zhihu.list.user_articles`, `zhihu.list.user_pins`, `zhihu.list.user_questions`, `zhihu.list.user_columns`
- Trend research: `zhihu.list.trends`, `zhihu.search.topics`, `zhihu.related.keywords`, `zhihu.get.ai_answer`, `zhihu.list.search_discoveries`, `zhihu.list.home_posts`, `zhihu.list.hot_searches`
- Creator discovery: `zhihu.get.user`, `zhihu.search.users`, `zhihu.search.columns`, `zhihu.list.user_included_articles`
- Product research: `zhihu.search.ebooks`
