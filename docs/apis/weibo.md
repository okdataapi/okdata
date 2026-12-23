# Weibo API

> Posts, accounts and the hot search list.

Canonical page: https://okdata.online/apis/weibo/

26 endpoints, $0.0025 to $0.06 per call. Region: Mainland China. No Weibo login or cookies needed.

| Endpoint | ID | Returns | Price |
|---|---|---|---|
| [Weibo post search](https://okdata.online/apis/weibo/posts/search/) | `weibo.search.posts` | Post[] | $0.0025 per call · about 10 posts per page |
| [Weibo hot search](https://okdata.online/apis/weibo/trends/list/) | `weibo.list.trends` | Trend[] | $0.0025 per call · about 50 board entries per page |
| [Weibo account profile](https://okdata.online/apis/weibo/users/get/) | `weibo.get.user` | Account | $0.0025 per call |
| [Weibo post detail](https://okdata.online/apis/weibo/posts/get/) | `weibo.get.post` | Post | $0.0025 per call |
| [Weibo post comments](https://okdata.online/apis/weibo/posts/comments/list/) | `weibo.list.post_comments` | Comment[] | $0.0025 per call · about 20 comments per page |
| [Weibo comment replies](https://okdata.online/apis/weibo/comments/replies/list/) | `weibo.list.comment_replies` | Comment[] | $0.0025 per call · about 20 comments per page |
| [Weibo account posts](https://okdata.online/apis/weibo/users/posts/list/) | `weibo.list.user_posts` | Post[] | $0.0025 per call · about 20 posts per page |
| [Weibo account search](https://okdata.online/apis/weibo/users/search/) | `weibo.search.users` | Account[] | $0.0025 per call · about 20 accounts per page |
| [Weibo account videos](https://okdata.online/apis/weibo/users/videos/list/) | `weibo.users.videos.list` | Post[] | $0.0025 per call · about 20 videos per page |
| [Weibo video transcript](https://okdata.online/apis/weibo/videos/transcript/get/) | `weibo.videos.transcript.get` | Transcript | $0.06 per call |
| [Weibo topic search](https://okdata.online/apis/weibo/topics/search/) | `weibo.search.topics` | Topic[] | $0.0025 per call · about 20 results per page |
| [Weibo post reposts](https://okdata.online/apis/weibo/posts/reposts/list/) | `weibo.list.post_reposts` | Post[] | $0.0025 per call · about 20 posts per page |
| [Weibo post search by date](https://okdata.online/apis/weibo/posts/timerange/search/) | `weibo.search.post_timerange` | Post[] | $0.0025 per call · about 10 posts per page |
| [Weibo post video and image files](https://okdata.online/apis/weibo/posts/media/get/) | `weibo.get.post_media` | PostMedia | $0.0025 per call |
| [Weibo category boards](https://okdata.online/apis/weibo/hotspots/list/) | `weibo.hotspots.list` | Trend[] | $0.0025 per call · about 50 board entries per page |
| [Weibo AI search answer](https://okdata.online/apis/weibo/ai_answers/get/) | `weibo.ai_answers.get` | Serp | $0.0025 per call |
| [Weibo search inside an account](https://okdata.online/apis/weibo/users/posts/search/) | `weibo.search.user_posts` | Post[] | $0.0025 per call · about 48 posts per page |
| [Weibo hot posts board](https://okdata.online/apis/weibo/posts/trending/) | `weibo.trending.posts` | Post[] | $0.0025 per call · about 20 posts per page |
| [Weibo account articles](https://okdata.online/apis/weibo/users/articles/list/) | `weibo.list.user_articles` | Post[] | $0.0025 per call · about 10 articles per page |
| [A Weibo account's video collections](https://okdata.online/apis/weibo/users/collections/list/) | `weibo.list.user_collections` | ChannelsCollection[] | $0.0025 per call · about 20 results per page |
| [Videos in a Weibo collection](https://okdata.online/apis/weibo/collections/videos/list/) | `weibo.list.collection_videos` | Post[] | $0.0025 per call · about 20 videos per page |
| [Weibo home feed](https://okdata.online/apis/weibo/home/posts/list/) | `weibo.list.home_posts` | Post[] | $0.0025 per call · about 10 posts per page |
| [Weibo's featured videos](https://okdata.online/apis/weibo/videos/featured/list/) | `weibo.list.featured_videos` | Post[] | $0.0025 per call · about 10 posts per page |
| [Weibo searches related to a keyword](https://okdata.online/apis/weibo/keywords/related/) | `weibo.related.keywords` | KeywordRelated[] | $0.0025 per call · about 50 results per page |
| [Weibo picture search](https://okdata.online/apis/weibo/images/search/) | `weibo.search.images` | ImageResult[] | $0.0025 per call · about 20 results per page |
| [A Weibo account's photos](https://okdata.online/apis/weibo/users/photos/list/) | `weibo.list.user_photos` | ImageResult[] | $0.0025 per call · about 20 results per page |

## Good for

- Word of mouth: `weibo.search.posts`, `weibo.list.post_comments`, `weibo.list.comment_replies`, `weibo.list.post_reposts`, `weibo.search.post_timerange`, `weibo.ai_answers.get`, `weibo.search.images`
- Trend research: `weibo.search.posts`, `weibo.list.trends`, `weibo.search.topics`, `weibo.search.post_timerange`, `weibo.hotspots.list`, `weibo.ai_answers.get`, `weibo.trending.posts`, `weibo.list.home_posts`, `weibo.list.featured_videos`, `weibo.related.keywords`
- Competitor monitoring: `weibo.get.user`, `weibo.get.post`, `weibo.list.user_posts`, `weibo.search.users`, `weibo.users.videos.list`, `weibo.list.post_reposts`, `weibo.search.user_posts`, `weibo.list.user_articles`
- Creator discovery: `weibo.get.user`, `weibo.search.users`, `weibo.list.user_collections`, `weibo.list.collection_videos`, `weibo.list.user_photos`
- Content research: `weibo.get.post`, `weibo.list.user_posts`, `weibo.users.videos.list`, `weibo.videos.transcript.get`, `weibo.search.topics`, `weibo.get.post_media`, `weibo.search.user_posts`, `weibo.trending.posts`, `weibo.list.user_articles`, `weibo.list.collection_videos`, `weibo.list.home_posts`, `weibo.list.featured_videos`, `weibo.related.keywords`, `weibo.search.images`
- Transcripts: `weibo.videos.transcript.get`
