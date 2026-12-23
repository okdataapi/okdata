# Medium API

> The English-language blogging platform: the latest articles under a tag, of an author or of a publication.

Canonical page: https://okdata.online/apis/medium/

7 endpoints, $0.0035 to $0.06 per call. Region: Global. No Medium login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Medium articles by tag](https://okdata.online/apis/medium/tags/posts/list/) | `medium.tags.posts.list` | Post[] | $0.0035 per call · about 10 posts per page |
| [Medium author articles](https://okdata.online/apis/medium/users/posts/list/) | `medium.users.posts.list` | Post[] | $0.0035 per call · about 10 posts per page |
| [Medium publication articles](https://okdata.online/apis/medium/publications/posts/list/) | `medium.publications.posts.list` | Post[] | $0.0035 per call · about 10 posts per page |
| [Medium publication profile](https://okdata.online/apis/medium/publications/get/) | `medium.get.publication` | Account | $0.012 per call |
| [Medium publication search](https://okdata.online/apis/medium/publications/search/) | `medium.search.publications` | Account[] | $0.06 per call · about 10 accounts per page |
| [Medium story](https://okdata.online/apis/medium/posts/get/) | `medium.get.post` | Post | $0.0035 per call |
| [Medium story search](https://okdata.online/apis/medium/posts/search/) | `medium.search.posts` | Post[] | $0.035 per call · about 10 posts per page |

## Good for

- Content research: `medium.tags.posts.list`, `medium.users.posts.list`, `medium.publications.posts.list`, `medium.get.publication`, `medium.search.publications`, `medium.get.post`, `medium.search.posts`
- Trend research: `medium.tags.posts.list`, `medium.search.posts`
- Creator discovery: `medium.users.posts.list`, `medium.search.publications`
- Competitor monitoring: `medium.publications.posts.list`, `medium.get.publication`
