# Naver API

> Korea's largest portal: blog search with full posts and the places they mention, post details and comments, visitors' reviews of places on Naver Map, and the searches it suggests.

Canonical page: https://okdata.online/apis/naver/

10 endpoints, $0.0025 to $0.095 per call. Region: Global. No Naver login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Naver blog search](https://okdata.online/apis/naver/posts/search/) | `naver.posts.search` | Post[] | $0.0035 per call · about 10 posts per page |
| [Naver blog post details](https://okdata.online/apis/naver/posts/get/) | `naver.posts.get` | Post | $0.0035 per call |
| [Naver blog post comments](https://okdata.online/apis/naver/posts/comments/list/) | `naver.posts.comments.list` | Comment[] | $0.06 per call · about 20 comments per page |
| [A Naver blog's posts](https://okdata.online/apis/naver/blogs/posts/list/) | `naver.list.blog_posts` | Post[] | $0.095 per call · about 20 posts per page |
| [Naver News by section](https://okdata.online/apis/naver/news/section/list/) | `naver.list.section_news` | NewsArticle[] | $0.022 per call · about 30 results per page |
| [Naver News comments](https://okdata.online/apis/naver/news/comments/list/) | `naver.list.news_comments` | Comment[] | $0.0025 per call · about 50 comments per page |
| [Naver News most read](https://okdata.online/apis/naver/news/trending/) | `naver.trending.news` | NewsArticle[] | $0.045 per call · about 50 results per page |
| [Naver Knowledge iN search](https://okdata.online/apis/naver/questions/search/) | `naver.search.questions` | Post[] | $0.009 per call · about 10 posts per page |
| [Naver search suggestions](https://okdata.online/apis/naver/suggestions/list/) | `naver.list.search_suggestions` | Trend[] | $0.0035 per call · about 10 board entries per page |
| [Naver place reviews](https://okdata.online/apis/naver/places/reviews/list/) | `naver.list.place_reviews` | Review[] | $0.0035 per call · about 50 reviews per page |

## Good for

- Word of mouth: `naver.posts.search`, `naver.posts.get`, `naver.posts.comments.list`, `naver.list.news_comments`, `naver.search.questions`, `naver.list.place_reviews`
- Content research: `naver.posts.search`, `naver.posts.get`, `naver.list.blog_posts`, `naver.list.section_news`, `naver.search.questions`, `naver.list.search_suggestions`
- Creator discovery: `naver.list.blog_posts`
- Trend research: `naver.list.section_news`, `naver.trending.news`, `naver.list.search_suggestions`
- Competitor monitoring: `naver.list.place_reviews`
