# Medium API

> The English-language blogging platform: the latest articles under a tag, of an author or of a publication.

Canonical page: https://okdata.online/apis/medium/

3 endpoints, $0.0035 per call. Region: Global. No Medium login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Medium articles by tag](https://okdata.online/apis/medium/tags/posts/list/) | `medium.tags.posts.list` | Post[] | $0.0035 per call · about 10 posts per page |
| [Medium author articles](https://okdata.online/apis/medium/users/posts/list/) | `medium.users.posts.list` | Post[] | $0.0035 per call · about 10 posts per page |
| [Medium publication articles](https://okdata.online/apis/medium/publications/posts/list/) | `medium.publications.posts.list` | Post[] | $0.0035 per call · about 10 posts per page |

## Good for

- Content research: `medium.tags.posts.list`, `medium.users.posts.list`, `medium.publications.posts.list`
- Trend research: `medium.tags.posts.list`
- Creator discovery: `medium.users.posts.list`
- Competitor monitoring: `medium.publications.posts.list`
