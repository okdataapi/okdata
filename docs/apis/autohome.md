# Autohome (汽车之家) API

> Chinese car news and video site: article search, articles and videos with views and comments, and an author's posts.

Canonical page: https://okdata.online/apis/autohome/

4 endpoints, $0.028 per call. Region: Mainland China. No Autohome (汽车之家) login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Autohome article search](https://okdata.online/apis/autohome/articles/search/) | `autohome.articles.search` | Post[] | $0.028 per call · about 10 articles per page |
| [Autohome article](https://okdata.online/apis/autohome/articles/get/) | `autohome.articles.get` | Post | $0.028 per call |
| [Autohome video](https://okdata.online/apis/autohome/videos/get/) | `autohome.videos.get` | Post | $0.028 per call |
| [Autohome author's posts](https://okdata.online/apis/autohome/users/posts/list/) | `autohome.users.posts.list` | Post[] | $0.028 per call · about 10 posts per page |

## Good for

- Word of mouth: `autohome.articles.search`
- Competitor monitoring: `autohome.articles.search`, `autohome.users.posts.list`
- Content research: `autohome.articles.search`, `autohome.articles.get`, `autohome.videos.get`
