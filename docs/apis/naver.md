# Naver API

> Korea's largest portal: blog search with full posts and the places they mention, post details and comments.

Canonical page: https://okdata.online/apis/naver/

3 endpoints, $0.0035 to $0.06 per call. Region: Global. No Naver login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Naver blog search](https://okdata.online/apis/naver/posts/search/) | `naver.posts.search` | Post[] | $0.0035 per call · about 10 posts per page |
| [Naver blog post details](https://okdata.online/apis/naver/posts/get/) | `naver.posts.get` | Post | $0.0035 per call |
| [Naver blog post comments](https://okdata.online/apis/naver/posts/comments/list/) | `naver.posts.comments.list` | Comment[] | $0.06 per call · about 20 comments per page |

## Good for

- Word of mouth: `naver.posts.search`, `naver.posts.get`, `naver.posts.comments.list`
- Content research: `naver.posts.search`, `naver.posts.get`
