# Discourse forums API

> Four AI and developer forums run on Discourse (Hugging Face, OpenAI, PyTorch and Cursor): the latest topics, full-text post search and a topic's posts.

Canonical page: https://okdata.online/apis/discourse/

3 endpoints, $0.007 to $0.022 per call. Region: Global. No Discourse forums login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Discourse forum latest topics](https://okdata.online/apis/discourse/topics/list/) | `discourse.list.topics` | Post[] | $0.022 per call · about 30 posts per page |
| [Discourse forum post search](https://okdata.online/apis/discourse/posts/search/) | `discourse.search.posts` | Post[] | $0.022 per call · about 50 posts per page |
| [Discourse forum topic posts](https://okdata.online/apis/discourse/topics/posts/list/) | `discourse.list.topic_posts` | Comment[] | $0.007 per call · about 20 comments per page |

## Good for

- Word of mouth: `discourse.list.topics`, `discourse.search.posts`, `discourse.list.topic_posts`
- Trend research: `discourse.list.topics`
- Competitor monitoring: `discourse.search.posts`
