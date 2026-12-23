# Tumblr API

> The blogging platform: a tag's posts, post search and one blog's posts, each with its kind, notes (likes and reblogs together) and tags.

Canonical page: https://okdata.online/apis/tumblr/

3 endpoints, $0.028 to $0.075 per call. Region: Global. No Tumblr login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Tumblr posts by tag](https://okdata.online/apis/tumblr/tags/posts/list/) | `tumblr.list.tag_posts` | Post[] | $0.028 per call · about 20 posts per page |
| [Tumblr post search](https://okdata.online/apis/tumblr/posts/search/) | `tumblr.search.posts` | Post[] | $0.075 per call · about 20 posts per page |
| [A Tumblr blog's posts](https://okdata.online/apis/tumblr/blogs/posts/list/) | `tumblr.list.blog_posts` | Post[] | $0.028 per call · about 20 posts per page |

## Good for

- Content research: `tumblr.list.tag_posts`, `tumblr.search.posts`, `tumblr.list.blog_posts`
- Trend research: `tumblr.list.tag_posts`
- Word of mouth: `tumblr.search.posts`
- Competitor monitoring: `tumblr.list.blog_posts`
