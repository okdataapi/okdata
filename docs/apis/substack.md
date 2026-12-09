# Substack API

> Paid and free newsletters: newsletter search and profiles with subscribers, their latest posts, and post details with likes, comments and restacks.

Canonical page: https://okdata.online/apis/substack/

5 endpoints, $0.003 per call. Region: Global. No Substack login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Substack newsletter search](https://okdata.online/apis/substack/publications/search/) | `substack.publications.search` | Account[] | $0.003 per call · about 10 accounts per page |
| [Substack newsletter profile](https://okdata.online/apis/substack/publications/get/) | `substack.publications.get` | Account | $0.003 per call |
| [Substack newsletter posts](https://okdata.online/apis/substack/publications/posts/list/) | `substack.publications.posts.list` | Post[] | $0.003 per call · about 10 posts per page |
| [Substack post details](https://okdata.online/apis/substack/posts/get/) | `substack.posts.get` | Post | $0.003 per call |
| [Substack post comments](https://okdata.online/apis/substack/posts/comments/list/) | `substack.posts.comments.list` | Comment[] | $0.003 per call · about 20 comments per page |

## Good for

- Creator discovery: `substack.publications.search`, `substack.publications.get`
- Content research: `substack.publications.search`, `substack.publications.posts.list`, `substack.posts.get`
- Competitor monitoring: `substack.publications.get`, `substack.publications.posts.list`
- Word of mouth: `substack.posts.comments.list`
