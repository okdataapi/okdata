Canonical page: https://okdata.online/answers/bluesky-post-replies-export/

# How do I export all the replies to a Bluesky post?

> Pull every direct reply to a Bluesky post in one call: text, author, likes, reply count and time as JSON, for a spreadsheet, a sentiment script or an AI agent. A real run on a 198-reply post.

**Short answer: **Send the post link to okdata's Bluesky post replies (/v1/bluesky/posts/comments/list). One call at $0.0025 returns the post's direct replies in Bluesky's order, up to about 200, each with text, author handle, likes, reply count and time. To go one level deeper, pass a reply's id to the same endpoint. No Bluesky account or app password is needed.

Bluesky's own app shows replies as a thread you scroll. That is fine for reading, but not for answering questions like "what did people actually ask for?" or "which complaints got the most agreement?". For that you want the replies as rows: text, who wrote it, likes, and when.

[Bluesky post replies](/apis/bluesky/posts/comments/list/) does that in one request. Give it a post link (`https://bsky.app/profile/<handle>/post/<id>`) and it returns the direct replies as JSON, about 200 at most, with no paging. Each reply has an `id`; pass that id back to the same endpoint and you get the replies under it.

```bash
curl -G "https://api.okdata.online/v1/bluesky/posts/comments/list" \
  --data-urlencode "url=https://bsky.app/profile/bsky.app/post/3n22yg6lg2k2f" \
  -H "Authorization: Bearer $OKDATA_API_KEY"
```

## What a real run looks like

On 7 December 2026 we pulled the replies to Bluesky's own post announcing its new notifications screen (11 November 2026, 3,598 likes, 198 replies by the app's count). One call, $0.0025, returned 126 replies. The app's count of 198 also includes replies to replies, which you fetch by passing a reply's id.

| What we measured | Result |
|---|---|
| Direct replies returned | 126 |
| Total likes on those replies | 614 |
| Median likes per reply | 2 |
| Replies with no likes | 36 |
| Replies that started their own thread | 32 |
| Posted on the first two days (11–12 Nov) | 111 of 126 |

The post itself was upbeat. The replies were not: the five most-liked replies (140, 30, 26, 25 and 24 likes) all asked for a way to switch the old layout back, or to bring back the combined "Mentions" tab. The top one alone had more likes than the next four together. That is the kind of signal you only see when replies are sorted by likes instead of read in order.

## Typical uses

- **Product feedback**: sort the replies to your own launch post by likes to find the requests most people agree with.
- **Sentiment and topic tagging**: feed the `text` column to a model; likes give you a free weight for each opinion.
- **Competitor watching**: pull the replies to another company's announcement to see what their users complain about.
- **AI agents**: an agent can call the endpoint with a link the user pastes and summarise the thread, without logging in to Bluesky.

## Limits worth knowing

- One call covers the direct replies, up to about 200. Very large threads stop there; replies to replies need one call per reply.
- Follower counts of repliers are not included. IP location does not exist on Bluesky.
- Only public posts can be read.

Try it on a post you care about: [get a key in the console](/console/). New accounts usually get $0.20 of free credit, enough for many threads like the one above.

## Endpoints used

- [Bluesky post replies](https://okdata.online/apis/bluesky/posts/comments/list/) `bluesky.posts.comments.list`: $0.0025 per call · about 200 comments per page

## More about Bluesky

- [Bluesky API](https://okdata.online/apis/bluesky/)
- [Comments API](https://okdata.online/roles/posts-comments-list/)

## Sources

Where people asked this (read 2026-12-07): 

- https://docs.bsky.app/docs/api/app-bsky-feed-get-post-thread

Updated 2026-12-07
