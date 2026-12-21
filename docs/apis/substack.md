# Substack API

> Paid and free newsletters: post search across all of them, newsletter search and profiles with subscribers, their latest posts, and post details with likes, comments and restacks.

Canonical page: https://okdata.online/apis/substack/

5 endpoints, $0.0035 to $0.005 per call. Region: Global. No Substack login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Substack newsletter search](https://okdata.online/apis/substack/publications/search/) | `substack.publications.search` | Account[] | $0.0035 per call · about 10 accounts per page |
| [Substack newsletter profile](https://okdata.online/apis/substack/publications/get/) | `substack.publications.get` | Account | $0.0035 per call |
| [Substack newsletter posts](https://okdata.online/apis/substack/publications/posts/list/) | `substack.publications.posts.list` | Post[] | $0.0035 per call · about 10 posts per page |
| [Substack post details](https://okdata.online/apis/substack/posts/get/) | `substack.posts.get` | Post | $0.0035 per call |
| [Substack post search](https://okdata.online/apis/substack/posts/search/) | `substack.search.posts` | Post[] | $0.005 per call · about 12 posts per page |

## Good for

- Creator discovery: `substack.publications.search`, `substack.publications.get`
- Content research: `substack.publications.search`, `substack.publications.posts.list`, `substack.posts.get`, `substack.search.posts`
- Competitor monitoring: `substack.publications.get`, `substack.publications.posts.list`, `substack.search.posts`
